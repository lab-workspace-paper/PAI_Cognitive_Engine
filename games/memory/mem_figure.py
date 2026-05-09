import streamlit as st
import random
import time

def play():
    # [1] 사진의 디자인을 완벽히 재현한 통합 CSS
    st.markdown("""
    <style>
        .app-container { max-width: 450px; margin: 0 auto; }
        
        /* 상단 타이틀 구역: 좌측 정렬 및 아이콘 배치 */
        .top-header {
            display: flex;
            align-items: center;
            gap: 12px;
            margin-bottom: 20px;
            text-align: left;
        }
        
        .title-icon {
            background-color: #007AFF;
            color: white;
            padding: 4px 6px;
            border-radius: 4px;
            font-size: 0.75rem;
            font-weight: 900;
            line-height: 1.1;
            display: inline-block;
            text-align: center;
            font-family: sans-serif;
        }

        .top-title {
            color: #FFFFFF;
            font-size: 1.5rem;
            font-weight: 800;
            letter-spacing: -0.5px;
        }

        /* 지침 문구 섹션: 네이비 배경 + 금색 테두리 + 금색 볼드 텍스트 */
        .instruction-highlight {
            background-color: #000033;
            color: #D4AF37; 
            padding: 15px 20px;
            border-radius: 12px;
            font-weight: 900; 
            font-size: 1.1rem;
            text-align: center;
            margin-bottom: 25px;
            border: 2px solid #D4AF37; 
            box-shadow: 0px 4px 10px rgba(0,0,0,0.3);
        }

        /* 중앙 자극 카드 */
        .cpt-box { 
            background-color: #FFFFFF; border: 4px solid #000033; border-radius: 18px; 
            display: flex; flex-direction: column; justify-content: center; align-items: center;
            width: 100%; height: 200px; box-shadow: 0px 4px 15px rgba(0,0,0,0.2);
            margin-bottom: 20px;
        }
        .stimulus-text { font-size: 90px !important; line-height: 1.0 !important; font-weight: 900; color: #000033; }
        
        /* 하단 반응 버튼 */
        div.stButton > button { 
            background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%) !important; 
            color: #000033 !important; 
            border: none !important; 
            border-radius: 15px !important; 
            height: 90px !important; 
            font-size: 35px !important; 
            font-weight: 900 !important;
            width: 100% !important;
            box-shadow: 0px 4px 20px rgba(0,0,0,0.4);
        }
    </style>
    """, unsafe_allow_html=True)

    # [2] 행정 맥락 자극 설정 및 세션 초기화
    TARGET_STIMULUS = "허가"
    NON_TARGETS = ["반려", "대기", "검토", "조정", "이송"]
    
    if 'cpt_status' not in st.session_state:
        st.session_state.cpt_status = "READY"
        st.session_state.cpt_current = ""

    st.markdown('<div class="app-container">', unsafe_allow_html=True)

    # [3] 상단 헤더 및 지침 섹션 (사진 레이아웃 반영)
    st.markdown("""
        <div class="top-header">
            <div class="title-icon">1 2<br>3 4</div>
            <div class="top-title">작업기억: 지속수행 검사</div>
        </div>
        <div class="instruction-highlight">
            "허가" 라는 글씨가 나오면 즉시 클릭하세요<br>
            <span style="font-size: 0.95rem; color: #D4AF37; opacity: 0.8; font-weight: 700;">3회 실행됩니다.</span>
        </div>
    """, unsafe_allow_html=True)

    # [4] 게임 루프 (준비 및 실행)
    if st.session_state.cpt_status == "READY":
        with st.container():
            st.markdown('<div class="cpt-box"><span class="stimulus-text">준비</span></div>', unsafe_allow_html=True)
            if st.button("검사 시작", key="start_btn"):
                st.session_state.cpt_status = "PLAYING"
                st.rerun()

    elif st.session_state.cpt_status == "PLAYING":
        if not st.session_state.cpt_current:
            st.session_state.cpt_current = TARGET_STIMULUS if random.random() < 0.3 else random.choice(NON_TARGETS)

        with st.container():
            st.markdown(f'<div class="cpt-box"><span class="stimulus-text">{st.session_state.cpt_current}</span></div>', unsafe_allow_html=True)
            
            if st.button("판 단 (Click)", key="response_btn"):
                result = process_answer(st.session_state.cpt_current, TARGET_STIMULUS)
                st.markdown('</div>', unsafe_allow_html=True)
                return result

        time.sleep(0.7) 
        st.session_state.cpt_current = "" 
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)
    return None

def process_answer(current, target):
    # 기존 변수 체계(score, is_correct) 완벽 계승
    is_correct = (current == target)
    
    if is_correct:
        st.balloons()
        time.sleep(0.5)
    
    result = {"score": 1 if is_correct else 0}
    
    # 상태 초기화 및 세션 정리
    if 'cpt_status' in st.session_state: del st.session_state.cpt_status
    if 'cpt_current' in st.session_state: del st.session_state.cpt_current
    
    return result