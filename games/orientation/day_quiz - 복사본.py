import streamlit as st
import time
from datetime import datetime

def play():
    # 반응 속도 측정을 위한 시작 시간 기록
    if 'start_time' not in st.session_state:
        st.session_state.start_time = time.time()
    
    # [1] 시각적 가독성 및 피드백 스타일 정의 (표준 규격 준용)[cite: 10]
    st.markdown("""
    <style>
        .question-card {
            background-color: #FFFFFF;
            padding: 30px;
            border-radius: 20px;
            border-left: 10px solid #000033;
            box-shadow: 0px 10px 30px rgba(0,0,0,0.1);
            margin-bottom: 25px;
        }
        .question-text {
            color: #000033;
            font-size: 1.4rem;
            font-weight: 800;
            margin: 0;
            line-height: 1.4;
        }
        .sub-text {
            color: #666666;
            font-size: 0.95rem;
            margin-top: 12px;
        }

        /* 답변 버튼: 세로 배열 최적화[cite: 10] */
        div.stButton > button {
            background: linear-gradient(135deg, #000033 0%, #000055 100%) !important;
            color: #D4AF37 !important;
            border: 2px solid #D4AF37 !important;
            border-radius: 12px;
            height: 3.8rem !important;
            font-size: 1.15rem !important;
            font-weight: 700 !important;
            margin-bottom: 8px !important;
            box-shadow: 0px 4px 12px rgba(0,0,0,0.2);
        }

        /* 피드백 박스: 고대비 디자인[cite: 10] */
        .feedback-box {
            padding: 20px;
            border-radius: 15px;
            margin-top: 20px;
            text-align: center;
            font-size: 1.2rem !important;
            font-weight: 700 !important;
            border: 2px solid transparent;
        }
        .feedback-correct {
            background-color: #E7F3EF;
            color: #1E4620 !important;
            border-color: #2E7D32;
        }
        .feedback-wrong {
            background-color: #FDEDEC;
            color: #943126 !important;
            border-color: #CB4335;
        }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("### 📅 요일 인지 확인")
    
    # [2] 질문 섹션[cite: 10]
    st.markdown(f"""
    <div class="question-card">
        <p class="question-text">"오늘은 무슨 요일인가요?"</p>
        <p class="sub-text">달력의 흐름을 생각하며 오늘에 해당하는 요일을 골라주세요.</p>
    </div>
    """, unsafe_allow_html=True)

    # 실제 현재 요일 파악[cite: 10]
    days_list = ["월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일"]
    current_day_idx = datetime.now().weekday()
    correct_day = days_list[current_day_idx]
    
    # [3] 답변 섹션 및 결과 반환[cite: 10]
    for day_name in days_list:
        if st.button(day_name, key=f"btn_day_{day_name}", use_container_width=True):
            end_time = time.time()
            latency = round(end_time - st.session_state.start_time, 2)
            is_correct = (day_name == correct_day)
            
            # 피드백 시각화[cite: 10]
            if is_correct:
                st.balloons()
                st.markdown(f"""
                <div class="feedback-box feedback-correct">
                    ✅ 정답입니다! 즐거운 {day_name}입니다.
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="feedback-box feedback-wrong">
                    ❌ 오늘은 {correct_day}입니다. 날짜와 요일을 확인해 보세요.
                </div>
                """, unsafe_allow_html=True)
            
            # 결과 데이터 구성[cite: 10]
            result_data = {
                "domain": "orientation",
                "sub_game": "day_check",
                "score": 1 if is_correct else 0,
                "latency": latency,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            # 세션 정리 및 강제 지연 후 반환[cite: 1, 8, 10]
            if 'start_time' in st.session_state:
                del st.session_state.start_time
            
            # 사용자가 피드백을 인지할 수 있는 시간 부여
            time.sleep(2.5) 
            
            # 중요: return이 실행되면 orient_admin이 이를 받고 종료 신호를 app_game에 보냅니다.
            return result_data

    return None