import streamlit as st
import time
from datetime import datetime

def get_time_period(hour):
    if 6 <= hour < 11: return "아침"
    elif 11 <= hour < 14: return "점심"
    elif 14 <= hour < 18: return "오후"
    elif 18 <= hour < 22: return "저녁"
    else: return "밤"

def play():
    if 'start_time' not in st.session_state: st.session_state.start_time = time.time()
    st.markdown("""
    <style>
        .question-card { background-color: #FFFFFF; padding: 30px; border-radius: 20px; border-left: 10px solid #000033; box-shadow: 0px 10px 30px rgba(0,0,0,0.1); margin-bottom: 25px; }
        .question-text { color: #000033; font-size: 1.4rem; font-weight: 800; margin: 0; line-height: 1.4; }
        .sub-text { color: #666666; font-size: 0.95rem; margin-top: 12px; }
        div.stButton > button { background: linear-gradient(135deg, #000033 0%, #000055 100%) !important; color: #D4AF37 !important; border: 2px solid #D4AF37 !important; border-radius: 15px; height: 4rem !important; font-size: 1.2rem !important; font-weight: 700 !important; margin-bottom: 10px !important; box-shadow: 0px 5px 15px rgba(0,0,0,0.2); }
        .feedback-box { padding: 20px; border-radius: 15px; margin-top: 20px; text-align: center; font-size: 1.2rem !important; font-weight: 700 !important; border: 2px solid transparent; }
        .feedback-correct { background-color: #E7F3EF; color: #1E4620 !important; border-color: #2E7D32; }
        .feedback-wrong { background-color: #FDEDEC; color: #943126 !important; border-color: #CB4335; }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("### 🕒 시간대 인지 확인")
    st.markdown('<div class="question-card"><p class="question-text">"지금은 하루 중 어느 때인가요?"</p><p class="sub-text">현재 느끼시는 하루의 흐름을 골라주세요.</p></div>', unsafe_allow_html=True)

    current_hour = datetime.now().hour
    correct_period = get_time_period(current_hour)
    periods = [{"name": "아침", "icon": "🌅"}, {"name": "점심", "icon": "🍱"}, {"name": "오후", "icon": "☕"}, {"name": "저녁", "icon": "🌆"}, {"name": "밤", "icon": "🌙"}]
    
    for p in periods:
        if st.button(f"{p['icon']} {p['name']}", key=f"btn_time_{p['name']}", use_container_width=True):
            is_correct = (p['name'] == correct_period)
            if is_correct:
                st.balloons()
                st.markdown(f'<div class="feedback-box feedback-correct">✅ 정답입니다! 지금은 편안한 {p["name"]} 시간입니다.</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="feedback-box feedback-wrong">❌ 지금은 {correct_period} 시간대입니다. 시간의 흐름을 짚어보세요.</div>', unsafe_allow_html=True)
            result_data = {"domain": "orientation", "sub_game": "time_period_check", "score": 1 if is_correct else 0, "latency": round(time.time() - st.session_state.start_time, 2), "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
            if 'start_time' in st.session_state: del st.session_state.start_time
            time.sleep(2.5)
            st.empty() # 잔상 제거
            return result_data
    return None