import streamlit as st
import time
from datetime import datetime

def play():
    # 반응 속도 측정을 위한 시작 시간 기록
    if 'start_time' not in st.session_state:
        st.session_state.start_time = time.time()
    
    # [1] 시각적 가독성 및 피드백 스타일 정의 (표준 규격 준용)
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

        /* 답변 버튼: 세로 배열 및 골드 포인트 디자인 */
        div.stButton > button {
            background: linear-gradient(135deg, #000033 0%, #000055 100%) !important;
            color: #D4AF37 !important;
            border: 2px solid #D4AF37 !important;
            border-radius: 15px;
            height: 4rem !important;
            font-size: 1.2rem !important;
            font-weight: 700 !important;
            margin-bottom: 10px !important;
            box-shadow: 0px 5px 15px rgba(0,0,0,0.2);
        }

        /* 피드백 박스: 수용적 디자인 (네이비 톤 활용)[cite: 3] */
        .feedback-box {
            padding: 20px;
            border-radius: 15px;
            margin-top: 20px;
            text-align: center;
            font-size: 1.2rem !important;
            font-weight: 700 !important;
            border: 2px solid #000033;
            background-color: #F0F2F6;
            color: #000033 !important;
        }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("### 🏠 장소 인지 확인")
    
    # [2] 질문 섹션
    st.markdown(f"""
    <div class="question-card">
        <p class="question-text">"지금 계신 곳은<br>어떤 곳인가요?"</p>
        <p class="sub-text">현재 머물고 계신 장소의 성격을 골라주세요.</p>
    </div>
    """, unsafe_allow_html=True)

    # 선택지 구성[cite: 6]
    places = [
        {"name": "우리 집", "icon": "🏠"},
        {"name": "병원", "icon": "🏥"},
        {"name": "복지관", "icon": "🏢"},
        {"name": "공원", "icon": "🌳"},
        {"name": "기타", "icon": "📍"}
    ]
    
    # [3] 답변 섹션: 세로 배열 출력[cite: 3]
    for p in places:
        if st.button(f"{p['icon']} {p['name']}", key=f"btn_place_{p['name']}", use_container_width=True):
            end_time = time.time()
            latency = round(end_time - st.session_state.start_time, 2)
            
            # 피드백 출력 (수용 및 확인)
            st.markdown(f"""
            <div class="feedback-box">
                📍 {p['name']}에 계시는군요. 확인되었습니다.
            </div>
            """, unsafe_allow_html=True)
            
            # 결과 데이터 구성[cite: 6]
            result_data = {
                "domain": "orientation",
                "sub_game": "place_type_check",
                "score": 1,  # 응답 수행 완료 점수
                "response": p['name'],
                "latency": latency,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            if 'start_time' in st.session_state:
                del st.session_state.start_time
            
            time.sleep(2.0)
            return result_data

    return None