import streamlit as st
import streamlit.components.v1 as components
import time
import random

def play():
    # [1] 디자인 및 가시성 최적화 CSS
    st.markdown("""
    <style>
        .app-container { max-width: 450px; margin: 0 auto; }
        .math-card { 
            background-color: #000033; padding: 20px; border-radius: 20px; 
            border: 4px solid #D4AF37; text-align: center; margin-bottom: 15px; 
        }
        .math-target { color: #D4AF37 !important; font-size: 4.5rem !important; font-weight: 900; line-height: 1.1; }
        .math-instruction { color: #FFFFFF; font-size: 1.2rem; font-weight: 700; margin-top: 10px; }
        
        /* [핵심 수정] 입력창 배경을 네이비로, 글자를 흰색으로 확실히 변경하여 가시성 확보 */
        div[data-baseweb="input"] { 
            background-color: #000033 !important; border: 3px solid #D4AF37 !important; 
            border-radius: 15px !important; height: 80px !important; 
        }
        input[type="text"] { 
            color: #FFFFFF !important; font-size: 40px !important; 
            font-weight: 900 !important; text-align: center !important; 
            -webkit-text-fill-color: #FFFFFF !important; /* 모바일 색상 묻힘 완벽 방지 */
        }

        div.stButton > button { 
            background: linear-gradient(135deg, #000033 0%, #000055 100%) !important; 
            color: #D4AF37 !important; border: 2px solid #D4AF37 !important; 
            border-radius: 12px !important; height: 80px !important; 
            font-size: 1.5rem !important; font-weight: 900 !important; width: 100% !important;
        }
    </style>
    """, unsafe_allow_html=True)

    # [2] 초기화 로직
    if 'math_trial' not in st.session_state:
        st.session_state.math_trial = 1
        st.session_state.current_val = random.randint(20, 99)
        st.session_state.math_score = 0

    # [3] 게임 종료 처리
    if st.session_state.math_trial > 3:
        final_score = st.session_state.math_score
        for k in ['math_trial', 'current_val', 'math_score', 'math_user_input']:
            if k in st.session_state: del st.session_state[k]
        st.empty()
        return {"domain": "attention", "sub_game": "math_subtraction", "score": final_score}

    # [4] 정답 확인 및 상태 전이 함수
    def handle_submit():
        user_input = st.session_state.get("math_user_input", "").strip()
        if user_input:
            ans = st.session_state.current_val - 7
            if user_input == str(ans):
                st.session_state.math_score += 1
                st.balloons()
            
            st.session_state.current_val = random.randint(20, 99)
            st.session_state.math_trial += 1
            st.session_state.math_user_input = ""
            # [핵심 수정] 여기서 st.rerun()을 삭제하여 화면 상단 노란색 영어 경고창 발생 원인을 제거했습니다.

    st.markdown('<div class="app-container">', unsafe_allow_html=True)
    st.markdown("### 🧮 주의력: 뺄셈 능력 측정")

    # [5] 문제 카드
    st.markdown(f"""
        <div class="math-card">
            <p style="color:white; font-size:1.1rem; opacity:0.8;">문항 ({st.session_state.math_trial}/3)</p>
            <p class="math-target">{st.session_state.current_val}</p>
            <p class="math-instruction">위 숫자에서 7을 뺀 숫자를 입력하세요</p>
        </div>
    """, unsafe_allow_html=True)

    # [6] 입력창 (자동 비우기 및 엔터 연동)
    st.text_input(
        "숫자 입력", 
        key="math_user_input", 
        label_visibility="collapsed",
        on_change=handle_submit,
        placeholder="정답 입력 후 엔터"
    )
    
    # [7] 숫자 키패드 강제 호출 스크립트 보강
    components.html(
        """
        <script>
            function setInputMode() {
                const inputs = window.parent.document.querySelectorAll('input[data-testid="stTextInput"]');
                inputs.forEach(input => {
                    input.setAttribute('inputmode', 'decimal');
                    input.setAttribute('type', 'tel');  // 일부 브라우저에서 숫자 패드를 더 확실히 불러옵니다.
                });
            }
            // 즉시 실행 및 약간의 지연 후 재실행으로 확실히 적용
            setInputMode();
            setTimeout(setInputMode, 500);
        </script>
        """,
        height=0, width=0
    )

    # [8] 수동 제출 버튼
    if st.button("제 출", use_container_width=True):
        handle_submit()
        st.rerun() # [핵심 수정] 수동 제출 버튼을 눌렀을 때만 강제로 화면을 갱신하도록 분리했습니다.

    st.markdown('</div>', unsafe_allow_html=True)
    return None