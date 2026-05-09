import streamlit as st
import time
from datetime import datetime
import random

def play():
    # [1] 실행 기능(Trail Making)과 동일한 모바일 3열 강제 고정 CSS 적용
    st.markdown("""
    <style>
        .app-container { max-width: 450px; margin: 0 auto; }
        
        /* Streamlit 기본 컬럼을 강제 가로 배열 (모바일 스크롤 방지 핵심 기술) */
        div[data-testid="stHorizontalBlock"] {
            display: flex !important;
            flex-direction: row !important;
            flex-wrap: wrap !important;
            justify-content: center !important;
        }
        
        div[data-testid="column"] {
            width: 31% !important;
            flex: 1 1 31% !important;
            min-width: 30% !important;
            max-width: 33% !important;
            padding: 0 3px !important;
        }

        .recall-info {
            background-color: #000033;
            padding: 10px;
            border-radius: 12px;
            border: 3px solid #D4AF37;
            text-align: center;
            margin-bottom: 15px;
        }
        .recall-title { color: #D4AF37 !important; font-size: 1.1rem; font-weight: 900; margin: 0; }
        
        /* 버튼 디자인 규격 최적화 */
        div.stButton > button {
            background-color: #F0F2F6 !important;
            color: #000033 !important;
            border: 2px solid #000033 !important;
            border-radius: 8px;
            height: 55px !important; 
            font-size: 1rem !important;
            font-weight: 800 !important;
            margin-bottom: 5px !important;
            width: 100% !important;
        }
        
        /* 선택된 버튼의 강조 스타일 (네이비/골드) */
        .selected-btn button {
            background: linear-gradient(135deg, #000033 0%, #000066 100%) !important;
            color: #D4AF37 !important;
            border: 2px solid #D4AF37 !important;
        }

        .status-box {
            background-color: #FFFFFF;
            padding: 10px;
            border-radius: 8px;
            border: 2px solid #000033;
            text-align: center;
            color: #000033;
            font-size: 1.1rem;
            font-weight: 900;
            margin: 10px 0;
        }

        .feedback-box-ultra {
            padding: 15px; border-radius: 12px;
            text-align: center; font-size: 1.3rem !important; font-weight: 900 !important;
            border: 4px solid !important; background-color: #000033 !important;
        }
        .correct-ultra { color: #00E676 !important; border-color: #00E676 !important; }
        .wrong-ultra { color: #FF5252 !important; border-color: #FF5252 !important; }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="app-container">', unsafe_allow_html=True)
    st.markdown('<h3 style="margin-bottom:0px; font-size:1.4rem;">🧠 기억력 단계: 다시 기억하기</h3>', unsafe_allow_html=True)
    st.markdown('<div class="recall-info"><p class="recall-title">"방금 전 외웠던 세 단어를 찾아주세요."</p></div>', unsafe_allow_html=True)

    # [2] 고정된 정답 단어
    if 'memory_words' not in st.session_state:
        st.session_state.memory_words = ["자동차", "은행나무", "고양이"] 
    
    correct_words = st.session_state.memory_words
    distractors = ["포도", "연필", "파란색", "책상", "테니스", "기차", "바다", "무궁화", "소나무"]
    
    # [3] 선택지 구성 로직
    if 'recall_options' not in st.session_state:
        all_options = list(set(correct_words + random.sample(distractors, 6)))
        random.shuffle(all_options)
        st.session_state.recall_options = all_options
    
    if 'user_selections' not in st.session_state:
        st.session_state.user_selections = []

    # [4] Streamlit Columns + Flexbox 오버라이딩을 활용한 3x3 그리드
    opts = st.session_state.recall_options
    rows, cols_per_row = 3, 3
    
    for r in range(rows):
        cols = st.columns(cols_per_row)
        for c in range(cols_per_row):
            idx = r * cols_per_row + c
            if idx < len(opts):
                word = opts[idx]
                is_selected = word in st.session_state.user_selections
                
                with cols[c]:
                    if is_selected:
                        # 선택된 상태일 때 클래스 래퍼 씌우기
                        st.markdown('<div class="selected-btn">', unsafe_allow_html=True)
                        if st.button(word, key=f"recall_btn_{idx}", use_container_width=True):
                            st.session_state.user_selections.remove(word)
                            st.rerun()
                        st.markdown('</div>', unsafe_allow_html=True)
                    else:
                        # 미선택 상태
                        if st.button(word, key=f"recall_btn_{idx}", use_container_width=True):
                            if len(st.session_state.user_selections) < 3:
                                st.session_state.user_selections.append(word)
                                st.rerun()

    st.markdown(f'<div class="status-box">선택됨: {len(st.session_state.user_selections)}/3</div>', unsafe_allow_html=True)
    
    # [5] 점수 측정 및 결과 확인 로직 (기존 로직 완벽 보존)
    if len(st.session_state.user_selections) == 3:
        if st.button("✅ 결과 확인", use_container_width=True):
            match_count = len(set(st.session_state.user_selections) & set(correct_words))
            
            if match_count == 3:
                st.balloons()
                st.markdown('<div class="feedback-box-ultra correct-ultra">🎯 완벽합니다!</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="feedback-box-ultra wrong-ultra">✅ 확인 완료 ({match_count}/3 맞힘)</div>', unsafe_allow_html=True)
            
            result_data = {
                "domain": "memory", 
                "sub_game": "delayed_recall", 
                "score": match_count,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            del st.session_state.user_selections, st.session_state.recall_options
            time.sleep(3.0)
            st.empty()
            return result_data
            
    st.markdown('</div>', unsafe_allow_html=True)
    return None