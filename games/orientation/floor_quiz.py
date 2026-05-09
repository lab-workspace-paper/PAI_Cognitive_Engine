import streamlit as st
import time
from datetime import datetime

def play():
    if 'start_time' not in st.session_state: st.session_state.start_time = time.time()
    st.markdown("""
    <style>
        .question-card { background-color: #FFFFFF; padding: 30px; border-radius: 20px; border-left: 10px solid #000033; box-shadow: 0px 10px 30px rgba(0,0,0,0.1); margin-bottom: 25px; }
        .question-text { color: #000033; font-size: 1.4rem; font-weight: 800; margin: 0; line-height: 1.4; }
        div.stButton > button { background: linear-gradient(135deg, #000033 0%, #000055 100%) !important; color: #D4AF37 !important; border: 2px solid #D4AF37 !important; border-radius: 15px; height: 4rem !important; font-size: 1.2rem !important; font-weight: 700 !important; margin-bottom: 10px !important; box-shadow: 0px 5px 15px rgba(0,0,0,0.2); }
        .feedback-box { padding: 20px; border-radius: 15px; margin-top: 20px; text-align: center; font-size: 1.2rem !important; font-weight: 700 !important; border: 2px solid #000033; background-color: #F0F2F6; color: #000033 !important; }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("### 🏢 층수 확인")
    st.markdown('<div class="question-card"><p class="question-text">"지금 계신 곳은<br>몇 층인가요?"</p></div>', unsafe_allow_html=True)

    for floor in ["지하", "1층", "2층", "3층", "4층 이상"]:
        if st.button(floor, key=f"btn_floor_{floor}", use_container_width=True):
            st.markdown(f'<div class="feedback-box">🏢 {floor}로 확인되었습니다.</div>', unsafe_allow_html=True)
            result_data = {"domain": "orientation", "sub_game": "floor_check", "score": 1, "response": floor, "latency": round(time.time() - st.session_state.start_time, 2), "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
            if 'start_time' in st.session_state: del st.session_state.start_time
            time.sleep(1.5)
            st.empty() # 잔상 제거
            return result_data
    return None