import streamlit as st
import time
from datetime import datetime

def play():
    if 'start_time' not in st.session_state: st.session_state.start_time = time.time()
    st.markdown("""
    <style>
        .question-card { background-color: #FFFFFF; padding: 30px; border-radius: 20px; border-left: 10px solid #000033; box-shadow: 0px 10px 30px rgba(0,0,0,0.1); margin-bottom: 25px; }
        .question-text { color: #000033; font-size: 1.4rem; font-weight: 800; margin: 0; line-height: 1.4; }
        div.stButton > button { background: linear-gradient(135deg, #000033 0%, #000055 100%) !important; color: #D4AF37 !important; border: 2px solid #D4AF37 !important; border-radius: 15px; height: 4.5rem !important; font-size: 1.25rem !important; font-weight: 700 !important; margin-bottom: 12px !important; box-shadow: 0px 5px 15px rgba(0,0,0,0.2); }
        .feedback-box { padding: 20px; border-radius: 15px; margin-top: 20px; text-align: center; font-size: 1.2rem !important; font-weight: 700 !important; border: 2px solid transparent; }
        .feedback-correct { background-color: #E7F3EF; color: #1E4620 !important; border-color: #2E7D32; }
        .feedback-wrong { background-color: #FDEDEC; color: #943126 !important; border-color: #CB4335; }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("### 📅 현재 시간 인지 확인")
    st.markdown('<div class="question-card"><p class="question-text">"오늘을 기준으로,<br>지금은 몇 년도인가요?"</p></div>', unsafe_allow_html=True)

    current_year = datetime.now().year
    for year in [current_year - 1, current_year, current_year + 1]:
        if st.button(f" {year}년 ", key=f"btn_year_{year}", use_container_width=True):
            is_correct = (year == current_year)
            if is_correct:
                st.balloons()
                st.markdown(f'<div class="feedback-box feedback-correct">✅ 정확합니다! {year}년 현재를 올바르게 인지하고 계십니다.</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="feedback-box feedback-wrong">❌ 현재는 {current_year}년입니다. 다시 한번 확인해 보시는 것도 좋겠습니다.</div>', unsafe_allow_html=True)
            result_data = {"domain": "orientation", "sub_game": "year_check", "score": 1 if is_correct else 0, "latency": round(time.time() - st.session_state.start_time, 2), "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
            if 'start_time' in st.session_state: del st.session_state.start_time
            time.sleep(2.5)
            st.empty() # 잔상 제거
            return result_data
    return None