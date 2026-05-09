import streamlit as st
import time
import random

def play():
    st.markdown("""
    <style>
        div[data-testid="stNotification"] { display: none !important; } 
        .math-card {
            background-color: #000033; padding: 20px; border-radius: 20px;
            border: 4px solid #D4AF37; text-align: center; margin-bottom: 10px;
        }
        .math-target { color: #D4AF37 !important; font-size: 3.8rem !important; font-weight: 900; margin: 5px 0; }
        .calc-wrapper { max-width: 350px; margin: 0 auto; }
        
        div.stButton > button {
            background-color: #000033 !important; color: #D4AF37 !important;
            border: 2px solid #D4AF37 !important; height: 65px !important; border-radius: 12px;
        }
        div.stButton > button p { font-size: 1.8rem !important; font-weight: 900 !important; }
        
        .display-box {
            background-color: #FFFFFF; border: 4px solid #000033; border-radius: 15px;
            height: 70px; display: flex; justify-content: center; align-items: center;
            font-size: 2.5rem !important; font-weight: 900; color: #000033; margin-bottom: 15px;
        }
        .feedback-box { padding: 15px; border-radius: 15px; text-align: center; font-size: 1.5rem !important; font-weight: 900; border: 5px solid !important; }
        .correct { background-color: #004D40 !important; color: #FFFFFF !important; border-color: #00E676 !important; }
        .wrong { background-color: #B71C1C !important; color: #FFFFFF !important; border-color: #FF5252 !important; }
    </style>
    """, unsafe_allow_html=True)

    # 상태 초기화
    if 'math_trial' not in st.session_state:
        st.session_state.math_trial = 1
        st.session_state.current_val = random.randint(50, 100)
        st.session_state.math_score = 0
    if 'math_input' not in st.session_state: 
        st.session_state.math_input = ""

    # [수정된 게임 종료 및 점수 반환 로직]
    if st.session_state.math_trial > 3:
        final_score = st.session_state.math_score
        # 상태 안전하게 삭제
        for k in ['math_trial', 'current_val', 'math_score', 'math_input']:
            if k in st.session_state: del st.session_state[k]
        # 오직 점수만 담은 딕셔너리 반환
        return {"score": final_score}

    st.markdown(f"""
        <div class="math-card">
            <p style="color:white; font-size:1.3rem; font-weight:800; margin:0;">연속 뺄셈 측정 ({st.session_state.math_trial}/3)</p>
            <p style="color:#D4AF37; font-size:1.1rem; margin:5px 0;">아래 숫자에서 7을 빼세요</p>
            <p class="math-target">{st.session_state.current_val}</p>
        </div>
    """, unsafe_allow_html=True)
    st.markdown(f'<div class="display-box">{st.session_state.math_input}</div>', unsafe_allow_html=True)

    with st.container():
        st.markdown('<div class="calc-wrapper">', unsafe_allow_html=True)
        keys = [['1', '2', '3'], ['4', '5', '6'], ['7', '8', '9'], ['지움', '0', '확인']]
        for row in keys:
            cols = st.columns(3)
            for i, key in enumerate(row):
                if cols[i].button(key, key=f"k_{key}_{st.session_state.math_trial}", use_container_width=True):
                    if key == '지움': st.session_state.math_input = st.session_state.math_input[:-1]
                    elif key == '확인':
                        ans = st.session_state.current_val - 7
                        if st.session_state.math_input == str(ans):
                            st.session_state.math_score += 1
                            st.balloons()
                            st.markdown('<div class="feedback-box correct">🎯 정답입니다!</div>', unsafe_allow_html=True)
                        else:
                            st.markdown(f'<div class="feedback-box wrong">❌ 오답 (정답: {ans})</div>', unsafe_allow_html=True)
                        st.session_state.current_val, st.session_state.math_trial, st.session_state.math_input = ans, st.session_state.math_trial + 1, ""
                        time.sleep(1.0)
                    else: st.session_state.math_input += key
                    st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    
    # 게임 중일 때는 명시적으로 None 반환
    return None