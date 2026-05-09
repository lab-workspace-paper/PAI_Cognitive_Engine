import streamlit as st
import time
import random

def play():
    st.markdown("""
        <style>
            .story-card { background-color: #000033; padding: 25px; border-radius: 20px; border: 4px solid #D4AF37; margin-bottom: 15px; }
            .story-text { color: #FFFFFF !important; font-size: 1.4rem !important; font-weight: 800; line-height: 1.5; }
            .question-container { background-color: #F8F9FA; padding: 15px 20px; border-radius: 15px; border: 2px solid #000033; margin-bottom: 12px; }
            .question-text { color: #000033 !important; font-weight: 900; font-size: 1.3rem !important; margin-bottom: 10px; border-bottom: 2px solid #D4AF37; padding-bottom: 5px; }
            
            /* 수정된 부분: 선택지 텍스트를 화이트로 강제 */
            div[data-testid="stRadio"] label p { 
                color: #FFFFFF !important; 
                font-size: 1.4rem !important; 
                font-weight: 900 !important; 
            }
            
            div.stButton > button { background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%) !important; color: #000033 !important; height: 4rem !important; font-size: 1.4rem !important; font-weight: 900 !important; }
            .feedback-box-ultra { padding: 15px; border-radius: 15px; text-align: center; font-size: 1.5rem !important; font-weight: 900 !important; border: 6px solid !important; }
            .correct-ultra { background-color: #004D40 !important; color: #FFFFFF !important; border-color: #00E676 !important; }
            .wrong-ultra { background-color: #B71C1C !important; color: #FFFFFF !important; border-color: #FF5252 !important; }
        </style>
    """, unsafe_allow_html=True)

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
        },
        {
            "story": "이영희 서기관은 오늘 오전 10시 정부청사 회의실에서 디지털 전환 보고서를 발표했습니다. 책상 위에는 따뜻한 아메리카노와 파란색 볼펜이 놓여 있었습니다.",
            "q1": {"text": "1. 무엇을 발표했나요?", "options": ["예산 보고서", "디지털 전환 보고서", "인사 지침"], "answer": "디지털 전환 보고서"},
            "q2": {"text": "2. 책상 위에 있던 볼펜의 색깔은?", "options": ["검정색", "빨간색", "파란색"], "answer": "파란색"}
        },
        {
            "story": "박지훈 팀장은 지난주 토요일 남산 도서관에서 역사 책을 빌렸습니다. 돌아오는 길에 베이커리에서 갓 구운 식빵을 샀으며, 날씨는 매우 화창했습니다.",
            "q1": {"text": "1. 어디에서 책을 빌렸나요?", "options": ["남산 도서관", "시청 도서관", "학교 도서관"], "answer": "남산 도서관"},
            "q2": {"text": "2. 빵집에서 무엇을 샀나요?", "options": ["단팥빵", "식빵", "크루아상"], "answer": "식빵"}
        },
        {
            "story": "최미경 사무관은 어제 저녁 동네 공원에서 조깅을 하다가 지갑을 주웠습니다. 지갑 안에는 현금 3만원과 은색 열쇠가 들어있어 곧바로 인근 파출소에 맡겼습니다.",
            "q1": {"text": "1. 어디에서 조깅을 했나요?", "options": ["한강 둔치", "동네 공원", "학교 운동장"], "answer": "동네 공원"},
            "q2": {"text": "2. 지갑 안에 있던 열쇠의 색깔은?", "options": ["금색", "은색", "검정색"], "answer": "은색"}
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
        st.markdown(f"<div class='question-container'><p class='question-text' style='color:#000033 !important;'>{current['q1']['text']}</p>", unsafe_allow_html=True)
        q1 = st.radio("문항1", current['q1']['options'], horizontal=True, label_visibility="collapsed", key="q1_v4")
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown(f"<div class='question-container'><p class='question-text' style='color:#000033 !important;'>{current['q2']['text']}</p>", unsafe_allow_html=True)
        q2 = st.radio("문항2", current['q2']['options'], horizontal=True, label_visibility="collapsed", key="q2_v4")
        st.markdown("</div>", unsafe_allow_html=True)
        
        if st.button("⚖️ 답안 제출하기", use_container_width=True):
            score = (1 if q1 == current['q1']['answer'] else 0) + (1 if q2 == current['q2']['answer'] else 0)
            if score == 2:
                st.balloons()
                st.markdown('<div class="feedback-box-ultra correct-ultra">🎯 완벽합니다!</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="feedback-box-ultra wrong-ultra">✅ 확인 완료 ({score}/2)</div>', unsafe_allow_html=True)
            result = {"domain": "memory", "sub_game": "story_recall", "score": score}
            del st.session_state.story_step, st.session_state.current_scenario
            time.sleep(3.0)
            st.empty() # 잔상 제거
            return result
    return None