import streamlit as st
import time
from datetime import datetime

def play():
    # 반응 속도 측정을 위한 시작 시간 기록
    if 'start_time' not in st.session_state:
        st.session_state.start_time = time.time()
    
    # [1] 시각적 가독성 및 피드백 스타일 정의
    st.markdown("""
    <style>
        /* 질문 카드 및 텍스트 스타일 */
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

        /* 버튼 스타일 */
        div.stButton > button {
            background: linear-gradient(135deg, #000033 0%, #000055 100%) !important;
            color: #D4AF37 !important;
            border: 2px solid #D4AF37 !important;
            border-radius: 15px;
            height: 4.5rem !important;
            font-size: 1.25rem !important;
            font-weight: 700 !important;
            margin-bottom: 12px !important;
            box-shadow: 0px 5px 15px rgba(0,0,0,0.2);
        }

        /* 피드백 메시지 스타일 보정 (박사님 요청 사항) */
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
            background-color: #E7F3EF; /* 연한 녹색 배경 */
            color: #1E4620 !important; /* 짙은 녹색 텍스트 */
            border-color: #2E7D32;
        }
        .feedback-wrong {
            background-color: #FDEDEC; /* 연한 적색 배경 */
            color: #943126 !important; /* 짙은 적색 텍스트 */
            border-color: #CB4335;
        }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("### 📅 현재 시간 인지 확인")
    
    st.markdown(f"""
    <div class="question-card">
        <p class="question-text">"오늘을 기준으로,<br>지금은 몇 년도인가요?"</p>
    </div>
    """, unsafe_allow_html=True)

    current_year = datetime.now().year
    options = [current_year - 1, current_year, current_year + 1]
    
    # 선택지 출력
    for year in options:
        if st.button(f" {year}년 ", key=f"btn_year_{year}", use_container_width=True):
            end_time = time.time()
            latency = round(end_time - st.session_state.start_time, 2)
            is_correct = (year == current_year)
            
            # 결과에 따른 커스텀 피드백 출력 (가독성 강화)
            if is_correct:
                st.balloons()
                st.markdown(f"""
                <div class="feedback-box feedback-correct">
                    ✅ 정확합니다! {year}년 현재를 올바르게 인지하고 계십니다.
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="feedback-box feedback-wrong">
                    ❌ 현재는 {current_year}년입니다. 다시 한번 확인해 보시는 것도 좋겠습니다.
                </div>
                """, unsafe_allow_html=True)
            
            result_data = {
                "domain": "orientation",
                "sub_game": "year_check",
                "score": 1 if is_correct else 0,
                "latency": latency,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            if 'start_time' in st.session_state:
                del st.session_state.start_time
            time.sleep(2.5) # 피드백을 충분히 읽을 시간 부여
            return result_data

    return None