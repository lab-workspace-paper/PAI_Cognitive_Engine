import streamlit as st
import random
import time

def play():
    # [1] 모바일 한 화면 구성을 위한 고밀도 CSS 디자인
    st.markdown("""
    <style>
        /* 상단 기본 여백 제거 및 컨테이너 최적화 */
        .block-container { padding-top: 0.5rem !important; padding-bottom: 0rem !important; }
        .app-container { max-width: 420px; margin: 0 auto; }
        
        /* 헤더 영역 축소 */
        .top-header {
            display: flex; align-items: center; gap: 8px;
            margin-bottom: 10px; text-align: left;
        }
        .title-icon {
            background-color: #007AFF; color: white; padding: 2px 4px;
            border-radius: 4px; font-size: 0.7rem; font-weight: 900;
            line-height: 1.1; display: inline-block; text-align: center;
        }
        .top-title { color: #FFFFFF; font-size: 1.2rem; font-weight: 800; }

        /* 지침 구역 높이 압축 */
        .instruction-highlight {
            background-color: #000033; color: #D4AF37; 
            padding: 8px 15px; border-radius: 10px;
            font-weight: 800; font-size: 0.95rem; text-align: center;
            margin-bottom: 15px; border: 2px solid #D4AF37; 
        }

        /* 중앙 자극 카드 높이 최적화 (200px -> 150px) */
        .flanker-box { 
            background-color: #FFFFFF; border: 3px solid #000033; border-radius: 15px; 
            display: flex; justify-content: center; align-items: center;
            width: 100%; height: 150px; margin-bottom: 15px;
            box-shadow: 0px 3px 10px rgba(0,0,0,0.2);
        }
        .stimulus-text { font-size: 55px !important; letter-spacing: 10px; font-weight: 900; color: #000033; }
        
        /* 하단 반응 버튼 높이 및 폰트 최적화 */
        div.stButton > button { 
            background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%) !important; 
            color: #000033 !important; border: none !important; 
            border-radius: 12px !important; height: 90px !important; 
            box-shadow: 0px 4px 15px rgba(0,0,0,0.4);
        }
        div.stButton > button p, div.stButton > button span {
            font-size: 50px !important; /* 버튼 내 부호 크기 소폭 조정 */
            font-weight: 900 !important;
            line-height: 1.0 !important;
        }
    </style>
    """, unsafe_allow_html=True)

    # [2] 세션 상태 관리 및 기존 점수 로직 유지
    if 'att_status' not in st.session_state:
        st.session_state.att_status = "READY"
        st.session_state.att_current = ""
        st.session_state.att_ans = ""
        st.session_state.att_score = 0
        st.session_state.att_count = 0

    st.markdown('<div class="app-container">', unsafe_allow_html=True)

    # [3] 컴팩트 헤더 및 지침 섹션
    st.markdown("""
        <div class="top-header">
            <div class="title-icon">A B<br>C D</div>
            <div class="top-title">주의력: 플랭커 검사</div>
        </div>
        <div class="instruction-highlight">
            중앙 화살표 방향을 선택하세요 (3회 성공 시 종료)
        </div>
    """, unsafe_allow_html=True)

    # [4] 게임 종료 조건 (기존 3회 성공 로직 유지)
    if st.session_state.att_count >= 3:
        final_score = st.session_state.att_score
        for key in ['att_status', 'att_current', 'att_ans', 'att_score', 'att_count']:
            if key in st.session_state: del st.session_state[key]
        st.empty()
        return {"score": final_score}

    # 대기 상태
    if st.session_state.att_status == "READY":
        with st.container():
            st.markdown('<div class="flanker-box"><span class="stimulus-text">READY</span></div>', unsafe_allow_html=True)
            if st.button("검사 시작", key="flanker_start"):
                st.session_state.att_status = "PLAYING"
                st.rerun()

    # 진행 상태
    elif st.session_state.att_status == "PLAYING":
        if not st.session_state.att_current:
            direction = random.choice(["<", ">"])
            flanker = direction if random.random() < 0.5 else (">" if direction == "<" else "<")
            st.session_state.att_current = f"{flanker}{flanker}{direction}{flanker}{flanker}"
            st.session_state.att_ans = direction

        st.markdown(f'<div class="flanker-box"><span class="stimulus-text">{st.session_state.att_current}</span></div>', unsafe_allow_html=True)
        
        # 수평 버튼 배치 최적화
        col1, col2 = st.columns(2)
        with col1:
            if st.button("<", key="left_btn", use_container_width=True):
                return process_result("<")
        with col2:
            if st.button(">", key="right_btn", use_container_width=True):
                return process_result(">")

    st.markdown('</div>', unsafe_allow_html=True)
    return None

def process_result(user_input):
    # 기존 점수 체계 유지
    if user_input == st.session_state.att_ans:
        st.session_state.att_score += 1
        st.session_state.att_count += 1
        st.balloons()
    else:
        st.toast("중앙 화살표에 집중하십시오!", icon="⚠️")
    
    st.session_state.att_current = ""
    time.sleep(0.4) # 인지 민첩성을 위해 전환 대기 시간 소폭 단축
    st.rerun()