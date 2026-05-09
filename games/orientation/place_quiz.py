import streamlit as st
import time
from datetime import datetime

def play():
    if 'start_time' not in st.session_state:
        st.session_state.start_time = time.time()
    
    st.markdown("""
    <style>
        /* 버튼 스타일 수정 */
        div.stButton > button { 
            background: linear-gradient(135deg, #000033 0%, #000055 100%) !important; 
            color: #D4AF37 !important; 
            border: 2px solid #D4AF37 !important; 
            border-radius: 15px; 
            height: auto !important; /* 고정 높이 제거 */
            padding: 15px !important;  /* 패딩 조정 */
            font-size: 1.1rem !important; /* 폰트 크기 미세 조정 */
            font-weight: 700 !important; 
            margin-bottom: 10px !important; 
            width: 100% !important; /* 강제 폭 확보 */
            box-shadow: 0px 5px 15px rgba(0,0,0,0.2); 
        }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("### 🏠 장소 인지 확인")
    st.markdown('<div class="question-card"><p class="question-text">"지금 계신 곳은<br>어떤 곳인가요?"</p><p class="sub-text">현재 머물고 계신 장소의 성격을 골라주세요.</p></div>', unsafe_allow_html=True)

    places = [{"name": "우리 집", "icon": "🏠"}, {"name": "병원", "icon": "🏥"}, {"name": "복지관", "icon": "🏢"}, {"name": "공원", "icon": "🌳"}, {"name": "기타", "icon": "📍"}]
    
    for p in places:
        if st.button(f"{p['icon']} {p['name']}", key=f"btn_place_{p['name']}", use_container_width=True):
            end_time = time.time()
            st.markdown(f'<div class="feedback-box">📍 {p["name"]}에 계시는군요. 확인되었습니다.</div>', unsafe_allow_html=True)
            result_data = {"domain": "orientation", "sub_game": "place_type_check", "score": 1, "response": p['name'], "latency": round(end_time - st.session_state.start_time, 2), "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
            if 'start_time' in st.session_state: del st.session_state.start_time
            time.sleep(2.0)
            st.empty() # 잔상 제거
            return result_data
    return None