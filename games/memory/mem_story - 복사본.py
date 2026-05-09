import streamlit as st
import time
import random

def play():
    # [1] 가로 선택지 텍스트 거대화 및 볼드 처리 스타일 정의
    st.markdown("""
        <style>
            /* 이야기 본문 카드 */
            .story-card {
                background-color: #000033;
                padding: 25px;
                border-radius: 20px;
                border: 4px solid #D4AF37;
                margin-bottom: 15px;
            }
            .story-text { 
                color: #FFFFFF !important; 
                font-size: 1.4rem !important; 
                font-weight: 800;
                line-height: 1.5; 
            }

            /* 질문 컨테이너 */
            .question-container {
                background-color: #F8F9FA;
                padding: 15px 20px;
                border-radius: 15px;
                border: 2px solid #000033;
                margin-bottom: 12px;
            }
            .question-text { 
                color: #FFFFFF !important; 
                font-weight: 900; 
                font-size: 1.3rem !important;
                margin-bottom: 10px;
                border-bottom: 2px solid #D4AF37;
                padding-bottom: 5px;
            }

            /* [핵심 수정] 가로형 라디오 버튼 텍스트: 볼드 및 크기 대폭 상향 */
            div[data-testid="stRadio"] label p { 
                color: #000033 !important; 
                font-size: 1.4rem !important; /* 기존 1.25에서 상향 */
                font-weight: 900 !important; /* 최상위 볼드 적용 */
                letter-spacing: -0.5px;
            }
            
            /* 가로 항목 간 간격 및 정렬 보정 */
            div[data-testid="stRadio"] > div { 
                gap: 3rem !important; 
                flex-direction: row !important;
                align-items: center !important;
            }

            /* 하단 버튼 및 피드백 박스 스타일 유지 */
            div.stButton > button {
                background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%) !important;
                color: #000033 !important;
                border: 2px solid #000033 !important;
                height: 4rem !important;
                font-size: 1.4rem !important;
                font-weight: 900 !important;
            }

            .feedback-box-ultra {
                padding: 15px;
                border-radius: 15px;
                text-align: center;
                font-size: 1.5rem !important;
                font-weight: 900 !important;
                border: 6px solid !important;
                margin-top: 10px;
            }
            .correct-ultra { background-color: #004D40 !important; color: #FFFFFF !important; border-color: #00E676 !important; }
            .wrong-ultra { background-color: #B71C1C !important; color: #FFFFFF !important; border-color: #FF5252 !important; }
        </style>
    """, unsafe_allow_html=True)

    # [2] 시나리오 데이터베이스
    scenarios = [
        {
            "story": "김철수 박사님은 어제 오후 2시에 서울역에서 부산행 기차를 탔습니다. 가방 안에는 사과 2개와 두꺼운 행정학 책이 들어있었습니다.",
            "q1": {"text": "1. 어디로 가려 했나요?", "options": ["대전", "부산", "광주"], "answer": "부산"},
            "q2": {"text": "2. 가방 안 과일은 무엇인가요?", "options": ["배", "포도", "사과"], "answer": "사과"}
        },
        {
            "story": "정민수 학생은 어제 학교 뒤뜰에서 고양이를 보았습니다. 고양이는 갈색 털을 가졌으며, 민수는 급히 편의점에서 참치 캔을 사다 주었습니다.",
            "q1": {"text": "1. 어디에서 고양이를 보았나요?", "options": ["집 앞", "학교 뒤뜰", "공원"], "answer": "학교 뒤뜰"},
            "q2": {"text": "2. 어떤 음식을 주었나요?", "options": ["멸치", "참치 캔", "우유"], "answer": "참치 캔"}
        }
    ]

    if 'story_step' not in st.session_state:
        st.session_state.current_scenario = random.choice(scenarios)
        st.session_state.story_step = "READING"

    current = st.session_state.current_scenario

    st.markdown("### 📖 상황 기억: 이야기 이해하기")

    if st.session_state.story_step == "READING":
        st.markdown(f'<div class="story-card"><p class="story-text">{current["story"]}</p></div>', unsafe_allow_html=True)
        if st.button("🚀 내용을 모두 이해했습니다", use_container_width=True):
            st.session_state.story_step = "QUIZ"
            st.rerun()

    elif st.session_state.story_step == "QUIZ":
        st.markdown(f"<div class='question-container'><p class='question-text'>{current['q1']['text']}</p>", unsafe_allow_html=True)
        q1 = st.radio("문항1", current['q1']['options'], horizontal=True, label_visibility="collapsed", key="q1_v4")
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown(f"<div class='question-container'><p class='question-text'>{current['q2']['text']}</p>", unsafe_allow_html=True)
        q2 = st.radio("문항2", current['q2']['options'], horizontal=True, label_visibility="collapsed", key="q2_v4")
        st.markdown("</div>", unsafe_allow_html=True)
        
        if st.button("⚖️ 답안 제출하기", use_container_width=True):
            score = 0
            if q1 == current['q1']['answer']: score += 1
            if q2 == current['q2']['answer']: score += 1
            
            if score == 2:
                st.balloons()
                st.markdown('<div class="feedback-box-ultra correct-ultra">🎯 완벽합니다! 모든 정답을 맞히셨습니다.</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="feedback-box-ultra wrong-ultra">✅ 확인 완료 (정답 개수: {score}/2)</div>', unsafe_allow_html=True)
            
            result = {"domain": "memory", "sub_game": "story_recall", "score": score}
            del st.session_state.story_step
            del st.session_state.current_scenario
            time.sleep(3.0)
            return result
            
    return None