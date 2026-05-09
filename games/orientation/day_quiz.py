import streamlit as st
import time
from datetime import datetime

def play():
    if 'start_time' not in st.session_state: st.session_state.start_time = time.time()
    st.markdown("""
    <style>
        /* 패딩을 20px -> 12px로, 마진을 15px -> 8px로 축소하여 높이 확보 */
        .question-card { background-color: #FFFFFF; padding: 12px 18px; border-radius: 15px; border-left: 8px solid #000033; box-shadow: 0px 3px 10px rgba(0,0,0,0.1); margin-bottom: 8px; }
        .question-text { color: #000033; font-size: 1.05rem; font-weight: 800; margin: 0; line-height: 1.3; }
        
        /* 모바일 7개 버튼 최적화 스타일 */
        div.stButton > button { 
            background: linear-gradient(135deg, #000033 0%, #000055 100%) !important; 
            color: #D4AF37 !important; 
            border: 2px solid #D4AF37 !important; 
            border-radius: 8px !important; 
            height: 2.8rem !important; /* 높이를 2.8rem으로 축소 */
            padding: 2px !important;  /* 패딩 최소화 */
            font-size: 1rem !important; 
            font-weight: 700 !important; 
            margin-bottom: 4px !important; /* 버튼 간격 최소화 */
            width: 100% !important;
        }
        .feedback-box { padding: 10px; border-radius: 10px; margin-top: 10px; text-align: center; font-size: 1rem !important; font-weight: 700 !important; }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("### 📅 요일 인지 확인")
    st.markdown('<div class="question-card"><p class="question-text">"오늘은 무슨 요일인가요?"</p><p class="sub-text">달력의 흐름을 생각하며 오늘에 해당하는 요일을 골라주세요.</p></div>', unsafe_allow_html=True)

    days_list = ["월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일"]
    correct_day = days_list[datetime.now().weekday()]
    
    for day_name in days_list:
        if st.button(day_name, key=f"btn_day_{day_name}", use_container_width=True):
            is_correct = (day_name == correct_day)
            if is_correct:
                st.balloons()
                st.markdown(f'<div class="feedback-box feedback-correct">✅ 정답입니다! 즐거운 {day_name}입니다.</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="feedback-box feedback-wrong">❌ 오늘은 {correct_day}입니다. 날짜와 요일을 확인해 보세요.</div>', unsafe_allow_html=True)
            result_data = {"domain": "orientation", "sub_game": "day_check", "score": 1 if is_correct else 0, "latency": round(time.time() - st.session_state.start_time, 2), "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
            if 'start_time' in st.session_state: del st.session_state.start_time
            time.sleep(2.5)
            st.empty() # 잔상 제거
            return result_data
    return None