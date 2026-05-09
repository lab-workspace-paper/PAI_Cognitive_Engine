import streamlit as st
import time
import random
from datetime import datetime

def play():
    # [1] 지능형 단어 로테이션 알고리즘 (학습 효과 방지)[cite: 1, 9]
    if 'memory_words' not in st.session_state:
        word_pool = [
            ["비행기", "기차", "자전거", "자동차"],  # 교통수단
            ["소나무", "은행나무", "무궁화", "장미"], # 식물
            ["빨간색", "노란색", "파란색", "보라색"], # 색상
            ["축구", "수영", "테니스", "등산"]      # 활동
        ]
        selected_categories = random.sample(word_pool, 3)
        st.session_state.memory_words = [random.choice(cat) for cat in selected_categories]

    # [2] 시각적 몰입 및 피드백 가시성 강화를 위한 스타일 정의
    st.markdown("""
    <style>
        /* 1. 질문 카드: 박사님의 네이비/골드 톤 유지 및 압축 */
        .encoding-card { 
            background-color: #FFFFFF; padding: 20px; border-radius: 15px; 
            border-left: 8px solid #000033; box-shadow: 0px 5px 15px rgba(0,0,0,0.1); margin-bottom: 15px; 
        }
        
        /* 2. 단어 디스플레이: 세로 높이를 압축하여 버튼 공간 확보 */
        .word-display { 
            background: linear-gradient(135deg, #000033 0%, #000055 100%); 
            color: #D4AF37; padding: 15px 10px; border-radius: 12px; 
            text-align: center; font-size: 1.5rem !important; font-weight: 800; 
            border: 2px solid #D4AF37; margin-bottom: 10px !important;
        }
        
        /* 3. 골드 테마 확인 버튼: 모바일 높이 자동 조절 및 고정 */
        div.stButton > button { 
            background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%) !important; 
            color: #000033 !important; 
            border: none !important; 
            border-radius: 12px !important; 
            height: 3.5rem !important; /* 모바일 맞춤 높이 */
            font-size: 1.2rem !important; 
            font-weight: 800 !important; 
            margin-top: 10px !important; 
            width: 100% !important; 
            box-shadow: 0px 4px 10px rgba(212, 175, 55, 0.3); 
        }
        
        /* 4. 고대비 피드백 박스: 통일된 녹색 테마 */
        .feedback-box-fixed { 
            padding: 15px; border-radius: 12px; margin-top: 15px; 
            text-align: center; font-size: 1.1rem !important; font-weight: 800 !important; 
            background-color: #E7F3EF; color: #1E4620 !important; 
            border: 2px solid #2E7D32; box-shadow: 0px 4px 10px rgba(0,0,0,0.1); 
        }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("### 🧠 기억력 단계: 단어 부호화")
    
    # [3] 질문 및 안내 섹션[cite: 12]
    st.markdown(f"""
    <div class="encoding-card">
        <p style="color: #000033; font-size: 1.4rem; font-weight: 800; margin: 0; line-height: 1.4;">
            "지금부터 보여드리는<br>세 가지 단어를 잘 기억해 주세요."
        </p>
        <p style="color: #666; margin-top: 12px; font-size: 0.95rem;">
            나중에 다시 여쭤볼 것이니, <b>소리 내어 크게 읽으며</b> 머릿속에 저장해 보세요.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # [4] 단어 전시 (수직 적층형)
    for word in st.session_state.memory_words:
        st.markdown(f'<div class="word-display">{word}</div>', unsafe_allow_html=True)

    # [5] 버튼 및 피드백 처리[cite: 3, 12]
    if st.button("모두 외웠습니다", use_container_width=True):
        # 고대비 커스텀 피드백 출력
        st.markdown("""
        <div class="feedback-box-fixed">
            ✅ 단어가 성공적으로 등록되었습니다.<br>잠시 후 다음 단계로 이동합니다.
        </div>
        """, unsafe_allow_html=True)
        
        time.sleep(2.5) # 피드백을 충분히 인지할 시간 부여[cite: 3]
        return {"domain": "memory", "sub_game": "encoding", "status": "completed"}
    
    return None