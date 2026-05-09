import streamlit as st
import time
from datetime import datetime

def get_season(month):
    if 3 <= month <= 5: return "봄"
    elif 6 <= month <= 8: return "여름"
    elif 9 <= month <= 11: return "가을"
    else: return "겨울"

def play():
    if 'start_time' not in st.session_state: st.session_state.start_time = time.time()
    st.markdown("""
    <style>
        .question-card { background-color: #FFFFFF; padding: 30px; border-radius: 20px; border-left: 10px solid #000033; box-shadow: 0px 10px 30px rgba(0,0,0,0.1); margin-bottom: 25px; }
        .question-text { color: #000033; font-size: 1.4rem; font-weight: 800; margin: 0; line-height: 1.4; }
        .sub-text { color: #666666; font-size: 0.95rem; margin-top: 12px; }
        div.stButton > button { background: linear-gradient(135deg, #000033 0%, #000055 100%) !important; color: #D4AF37 !important; border: 2px solid #D4AF37 !important; border-radius: 15px; height: 4.2rem !important; font-size: 1.2rem !important; font-weight: 700 !important; margin-bottom: 10px !important; box-shadow: 0px 5px 15px rgba(0,0,0,0.2); }
        .feedback-box { padding: 20px; border-radius: 15px; margin-top: 20px; text-align: center; font-size: 1.2rem !important; font-weight: 700 !important; border: 2px solid transparent; }
        .feedback-correct { background-color: #E7F3EF; color: #1E4620 !important; border-color: #2E7D32; }
        .feedback-wrong { background-color: #FDEDEC; color: #943126 !important; border-color: #CB4335; }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("### 🌿 현재 계절 인지 확인")
    st.markdown('<div class="question-card"><p class="question-text">"지금은 어떤 계절인가요?"</p><p class="sub-text">창밖의 풍경이나 최근의 날씨를 생각하며 골라주세요.</p></div>', unsafe_allow_html=True)

    current_month = datetime.now().month
    correct_season = get_season(current_month)
    seasons = [{"name": "봄", "icon": "🌸"}, {"name": "여름", "icon": "☀️"}, {"name": "가을", "icon": "🍂"}, {"name": "겨울", "icon": "❄️"}]
    
    for s in seasons:
        if st.button(f"{s['icon']} {s['name']}", key=f"btn_season_{s['name']}", use_container_width=True):
            is_correct = (s['name'] == correct_season)
            if is_correct:
                st.balloons()
                st.markdown(f'<div class="feedback-box feedback-correct">✅ 정답입니다! 지금은 활기찬 {s["name"]}입니다.</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="feedback-box feedback-wrong">❌ 지금은 {correct_season}입니다. 계절의 변화를 느껴보세요.</div>', unsafe_allow_html=True)
            result_data = {"domain": "orientation", "sub_game": "season_check", "score": 1 if is_correct else 0, "latency": round(time.time() - st.session_state.start_time, 2), "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
            if 'start_time' in st.session_state: del st.session_state.start_time
            time.sleep(2.5)
            st.empty() # 잔상 제거
            return result_data
    return None