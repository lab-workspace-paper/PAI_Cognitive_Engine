import streamlit as st
import streamlit.components.v1 as components
import time
import random

def play():
    # [1] 기존 네이비/골드 CSS 유지 및 입력창 글씨색(가시성) 최적화 추가
    st.markdown("""
    <style>
        .block-container { padding-top: 1rem !important; padding-bottom: 1rem !important; }
        .app-container { max-width: 450px; margin: 0 auto; }
        
        .exec-prompt-card { 
            background-color: #000033; padding: 15px; border-radius: 15px; 
            border: 3px solid #D4AF37; text-align: center; color: #FFFFFF; 
            margin-bottom: 15px; 
        }
        .exec-instruction { font-size: 1.1rem !important; font-weight: 700; color: #FFFFFF !important; margin-bottom: 5px; }
        .exec-target-label { font-size: 5rem !important; font-weight: 900; color: #D4AF37 !important; line-height: 1.1; margin: 20px 0;}
        
        /* [핵심 수정] 입력창 배경은 밝게, 입력되는 글씨는 짙은 네이비로 강제 설정하여 가시성 확보 */
        div[data-baseweb="input"] { 
            background-color: #F0F2F6 !important; border: 3px solid #000033 !important; 
            border-radius: 15px !important; height: 80px !important; 
        }
        input[type="text"] { 
            color: #000033 !important; font-size: 40px !important; 
            font-weight: 900 !important; text-align: center !important; 
            -webkit-text-fill-color: #000033 !important; /* 모바일 강제 색상 묻힘 방지 */
        }

        div.stButton > button { 
            background-color: #000033 !important; color: #D4AF37 !important; 
            border: 2px solid #D4AF37 !important; border-radius: 10px !important; 
            height: 65px !important; font-size: 1.3rem !important;
            margin-bottom: 4px !important; width: 100% !important;
        }
        div.stButton > button:hover { background-color: #000055 !important; border: 3px solid #FFFFFF !important; }
    </style>
    """, unsafe_allow_html=True)

    # [2] 기존 로직(점수, 오류 카운트 등) 완벽 유지 및 신규 페이즈 변수 추가
    if 'trail_target' not in st.session_state:
        st.session_state.trail_target = 1      # 1 ~ 10 라운드 (기존과 동일)
        st.session_state.trail_score = 0       # 획득 점수 (기존과 동일)
        st.session_state.error_count = 0       # 오류 횟수 (기존과 동일)
        st.session_state.rd_phase = "ready"    # 상태 전이: ready -> showing -> input
        st.session_state.rd_seq = ""           # 생성된 숫자열

    # [3] 종료 조건 (기존 로직: 10라운드 종료 또는 3회 오류 시 반환)
    if st.session_state.trail_target > 10 or st.session_state.error_count >= 3:
        res = {"domain": "executive", "sub_game": "trail", "score": max(0, st.session_state.trail_score)}
        for k in ['trail_target', 'trail_score', 'error_count', 'rd_phase', 'rd_seq', 'rd_input']:
            if k in st.session_state: del st.session_state[k]
        st.empty()
        return res

    # [4] 화면 렌더링 시작
    st.markdown('<div class="app-container">', unsafe_allow_html=True)
    st.markdown("### 🛤️ 실행 기능: 역순 숫자 조작") 

    st.markdown(f"""
        <div class="exec-prompt-card">
            <p class="exec-instruction">나타나는 숫자를 기억한 뒤 거꾸로 입력하세요</p>
            <p style="color:#D4AF37; font-weight:800; font-size:1.2rem; margin:0;">진행 상황 : {st.session_state.trail_target} / 10</p>
            <div style="color:#FF5252; font-weight:700;">오류 횟수: {st.session_state.error_count} / 3</div>
        </div>
    """, unsafe_allow_html=True)

    # 단계 1: 준비 및 난수 생성
    if st.session_state.rd_phase == "ready":
        # 1~4라운드는 3자리, 5~8라운드는 4자리, 9~10라운드는 5자리로 난이도 점진 상향
        length = 3 if st.session_state.trail_target <= 4 else 4
        if st.session_state.trail_target >= 9: length = 5
        st.session_state.rd_seq = "".join([str(random.randint(1, 9)) for _ in range(length)])
        
        st.info("아래 버튼을 누르면 숫자가 1초 간격으로 하나씩 나타납니다.")
        if st.button("▶ 시작하기", use_container_width=True):
            st.session_state.rd_phase = "showing"
            st.rerun()

    # 단계 2: 숫자 순차 점멸 (인지 부하 유도)
    elif st.session_state.rd_phase == "showing":
        placeholder = st.empty()
        time.sleep(0.5) # 클릭 직후 잠시 대기
        for digit in st.session_state.rd_seq:
            placeholder.markdown(f'<div style="text-align:center;"><p class="exec-target-label">{digit}</p></div>', unsafe_allow_html=True)
            time.sleep(1.0) # 1초간 노출
            placeholder.empty()
            time.sleep(0.2) # 0.2초간 공백 (확실한 구분)
        
        st.session_state.rd_phase = "input"
        st.rerun()

    # 단계 3: 사용자 입력 및 정답 판별
    elif st.session_state.rd_phase == "input":
        def handle_submit():
            user_val = st.session_state.get("rd_input", "").strip()
            if user_val:
                correct_ans = st.session_state.rd_seq[::-1] # 역순 문자열 변환
                if user_val == correct_ans:
                    st.session_state.trail_score += 1 # 정답 처리 (기존 로직 유지)
                    st.toast("정답입니다!", icon="🎯")
                else:
                    st.session_state.trail_score = max(0, st.session_state.trail_score - 0.5) # 오답 감점 로직 유지
                    st.session_state.error_count += 1
                    st.toast(f"오답! (정답은 {correct_ans} 였습니다)", icon="❌")
                
                # 다음 라운드 준비 및 입력창 초기화
                st.session_state.trail_target += 1
                st.session_state.rd_phase = "ready"
                st.session_state.rd_input = ""
                st.rerun()

        # 자동 비우기가 연동된 텍스트 입력창
        st.text_input(
            "거꾸로 입력", 
            key="rd_input", 
            label_visibility="collapsed",
            on_change=handle_submit, # 엔터 시 제출 연동
            placeholder="숫자를 거꾸로 입력 후 엔터"
        )

        # [핵심 수정] 숫자 키패드 강제 호출 스크립트 적용
        components.html(
            """
            <script>
                function setInputMode() {
                    const inputs = window.parent.document.querySelectorAll('input[data-testid="stTextInput"]');
                    inputs.forEach(input => {
                        input.setAttribute('inputmode', 'decimal');
                        input.setAttribute('type', 'tel'); /* 모바일 숫자 키패드 호출 */
                        input.focus(); /* 자동으로 입력창 활성화 */
                    });
                }
                setInputMode();
                setTimeout(setInputMode, 500);
            </script>
            """,
            height=0, width=0
        )

        # 수동 제출 버튼
        if st.button("제 출 하 기", use_container_width=True):
            handle_submit()

    st.markdown('</div>', unsafe_allow_html=True)
    return None