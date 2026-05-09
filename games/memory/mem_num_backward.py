import streamlit as st
import streamlit.components.v1 as components
import time
import random

def play():
    # [1] 기존 디자인 테마 계승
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
    
    # [2] 초기화 로직 유지
    if 'target_num' not in st.session_state:
        st.session_state.target_num = "".join([str(random.randint(1, 9)) for _ in range(4)])
        st.session_state.num_stage = "SHOW"

    # [3] 결과 처리를 위한 내부 함수 (엔터와 버튼 모두 공유)
    def check_answer():
        # 사용자가 입력한 값을 세션에서 직접 가져옴
        user_val = st.session_state.get("native_num_input", "").strip()
        if user_val:
            correct_answer = st.session_state.target_num[::-1]
            is_correct = (user_val == correct_answer)
            
            # 피드백 노출 및 결과 데이터 세션 저장
            st.session_state.temp_feedback = {
                "is_correct": is_correct,
                "correct_answer": correct_answer
            }
            # 스테이지 종료
            st.session_state.num_stage = "RESULT"

    # --- SHOW 스테이지 ---
    if st.session_state.num_stage == "SHOW":
        st.markdown('<div class="info-card"><p class="info-text">"아래 숫자를 기억하신 후,<br>잠시 뒤 거꾸로 입력해 주세요."</p></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="display-box">{st.session_state.target_num}</div>', unsafe_allow_html=True)
        if st.button("🚀 기억했습니다", use_container_width=True):
            st.session_state.num_stage = "INPUT"
            st.rerun()
            
    # --- INPUT 스테이지 ---
    elif st.session_state.num_stage == "INPUT":
        st.markdown('<div class="info-card"><p class="info-text">방금 보신 숫자를 거꾸로 입력하세요.</p></div>', unsafe_allow_html=True)
        
        # 텍스트 입력창 (on_change를 통해 엔터/완료 키 연동)
        st.text_input(
            "숫자를 입력해 주세요", 
            key="native_num_input", 
            placeholder="이곳을 클릭(터치)하여 입력",
            on_change=check_answer # 엔터를 치면 즉시 정답 확인
        )
        
        # 숫자패드 호출을 위한 스크립트 주입
        components.html(
            """
            <script>
                const input = window.parent.document.querySelector('input[type="text"]');
                if (input) {
                    input.setAttribute('inputmode', 'numeric');
                    input.setAttribute('pattern', '[0-9]*');
                    input.focus(); // 입력 단계 진입 시 자동 포커스
                }
            </script>
            """,
            height=0, width=0
        )
        
        # 확인 버튼 (기존 마우스 클릭 사용자용)
        if st.button("확인 제출", use_container_width=True):
            check_answer()
            st.rerun()

    # --- RESULT 스테이지 (피드백 및 결과 반환) ---
    elif st.session_state.num_stage == "RESULT":
        fb = st.session_state.get("temp_feedback", {})
        if fb.get("is_correct"):
            st.balloons()
            st.markdown('<div class="feedback-ultra correct">정답입니다!</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="feedback-ultra wrong">오답 (정답: {fb.get("correct_answer")})</div>', unsafe_allow_html=True)
        
        # 최종 결과 데이터 구성
        result_to_return = {
            "domain": "memory", 
            "sub_game": "num_backward", 
            "score": 1 if fb.get("is_correct") else 0
        }
        
        # 세션 초기화 (다음 게임을 위해)
        for key in ['target_num', 'num_stage', 'temp_feedback', 'native_num_input']:
            if key in st.session_state:
                del st.session_state[key]
        
        time.sleep(2.5)
        st.empty()
        return result_to_return

    return None