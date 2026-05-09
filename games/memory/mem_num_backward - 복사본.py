import streamlit as st
import streamlit.components.v1 as components
import time
import random

def play():
    st.markdown("""
    <style>
        .info-card { background-color: #000033; padding: 20px; border-radius: 20px; border: 3px solid #D4AF37; text-align: center; margin-bottom: 20px; }
        .info-text { color: #D4AF37 !important; font-size: 1.3rem; font-weight: 800; margin: 0; }
        .display-box { font-size: 80px !important; font-weight: 900; text-align: center; color: #000033; padding: 30px; background-color: #FFFFFF; border-radius: 25px; border: 5px solid #000033; margin-bottom: 20px; }
        
        div[data-baseweb="input"] { background-color: #000033 !important; border: 3px solid #D4AF37 !important; border-radius: 15px !important; height: 80px !important; margin-bottom: 20px !important; }
        input[type="text"] { color: #FFFFFF !important; font-size: 35px !important; font-weight: 900 !important; text-align: center !important; letter-spacing: 15px !important; }
        input::placeholder { color: #8888AA !important; font-size: 20px !important; letter-spacing: normal !important; }
        
        div.stButton > button { background-color: #FFFFFF !important; color: #000033 !important; border: 3.5px solid #000033 !important; border-radius: 15px; height: 85px !important; font-size: 35px !important; font-weight: 900 !important; margin-bottom: 8px !important; box-shadow: 0px 4px 12px rgba(0,0,0,0.1); width: 100% !important; }
        div.stButton > button p { font-size: 32px !important; font-weight: 900 !important; margin: 0 !important; }
        
        .feedback-ultra { padding: 20px; border-radius: 15px; text-align: center; font-size: 1.4rem !important; font-weight: 900 !important; border: 5px solid !important; }
        .correct { background-color: #004D40; color: #FFFFFF !important; border-color: #00E676; }
        .wrong { background-color: #B71C1C; color: #FFFFFF !important; border-color: #FF5252; }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("### 🔢 작업 기억: 숫자 거꾸로 입력하기")
    
    if 'target_num' not in st.session_state:
        st.session_state.target_num = "".join([str(random.randint(1, 9)) for _ in range(4)])
        st.session_state.num_stage = "SHOW"
        st.session_state.user_input_seq = ""

    if st.session_state.num_stage == "SHOW":
        st.markdown('<div class="info-card"><p class="info-text">"아래 숫자를 기억하신 후,<br>잠시 뒤 거꾸로 입력해 주세요."</p></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="display-box">{st.session_state.target_num}</div>', unsafe_allow_html=True)
        if st.button("🚀 기억했습니다", use_container_width=True):
            st.session_state.num_stage = "INPUT"
            st.rerun()
            
    elif st.session_state.num_stage == "INPUT":
        st.markdown('<div class="info-card"><p class="info-text">방금 보신 숫자를 거꾸로 입력하세요.</p></div>', unsafe_allow_html=True)
        
        # [수정] label_visibility를 'collapsed' 대신 'visible'로 하되 CSS로 숨김 처리하여 접근성 문제 해결
        # PC에서 커서가 안 먹히는 문제를 해결하기 위해 input 타입을 명시적으로 호출합니다.
        user_val = st.text_input("숫자를 입력해 주세요", key="native_num_input", placeholder="이곳을 클릭(터치)하여 입력")
        
        # 숫자패드 강제 호출을 위한 메타데이터 주입
        components.html(
            """
            <script>
                const input = window.parent.document.querySelector('input[type="text"]');
                if (input) {
                    input.setAttribute('inputmode', 'numeric');
                    input.setAttribute('pattern', '[0-9]*');
                }
            </script>
            """,
            height=0, width=0
        )
        
        if st.button("확인 제출", use_container_width=True):
            correct_answer = st.session_state.target_num[::-1]
            is_correct = (user_val.strip() == correct_answer)
            
            if is_correct:
                st.balloons()
                st.markdown('<div class="feedback-ultra correct">정답입니다!</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="feedback-ultra wrong">오답 (정답: {correct_answer})</div>', unsafe_allow_html=True)
            
            result = {"domain": "memory", "sub_game": "num_backward", "score": 1 if is_correct else 0}
            del st.session_state.target_num, st.session_state.num_stage
            if 'user_input_seq' in st.session_state:
                del st.session_state.user_input_seq
            
            time.sleep(2.5)
            st.empty()
            return result