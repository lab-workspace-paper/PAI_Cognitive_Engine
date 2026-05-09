import streamlit as st
import time
import random
from datetime import datetime

def play():
    if 'memory_words' not in st.session_state:
        word_pool = [
            ["비행기", "기차", "자전거", "자동차"],
            ["소나무", "은행나무", "무궁화", "장미"],
            ["빨간색", "노란색", "파란색", "보라색"],
            ["축구", "수영", "테니스", "등산"]
        ]
        selected_categories = random.sample(word_pool, 3)
        st.session_state.memory_words = [random.choice(cat) for cat in selected_categories]

    st.markdown("""
    <style>
        .encoding-card { 
            background-color: #FFFFFF; padding: 15px; border-radius: 15px; 
            border-left: 8px solid #000033; box-shadow: 0px 5px 15px rgba(0,0,0,0.1); margin-bottom: 15px; 
        }
        .word-display { 
            background: linear-gradient(135deg, #000033 0%, #000055 100%); 
            color: #D4AF37; padding: 10px 5px; border-radius: 10px; 
            text-align: center; font-size: 1.5rem !important; font-weight: 800; 
            border: 2px solid #D4AF37; box-shadow: 0px 4px 10px rgba(0,0,0,0.2); 
            margin-bottom: 8px !important;
        }
        div.stButton > button { 
            background: linear-gradient(135deg, #D4AF37 0%, #B8860B 100%) !important; 
            color: #000033 !important; 
            border: none !important; 
            border-radius: 12px !important; 
            height: 3.5rem !important; 
            font-size: 1.2rem !important; 
            font-weight: 800 !important; 
            margin-top: 10px !important; 
            width: 100% !important;
            box-shadow: 0px 4px 10px rgba(212, 175, 55, 0.3); 
        }
        .feedback-box-fixed { 
            padding: 15px; border-radius: 12px; margin-top: 15px; 
            text-align: center; font-size: 1.1rem !important; font-weight: 800 !important; 
            background-color: #E7F3EF; color: #1E4620 !important; 
            border: 2px solid #2E7D32; box-shadow: 0px 4px 10px rgba(0,0,0,0.1); 
        }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("### 🧠 기억력 단계: 단어 부호화")
    st.markdown(f"""
    <div class="encoding-card">
        <p style="color: #000033; font-size: 1.2rem; font-weight: 800; margin: 0; line-height: 1.3;">
            "지금부터 보여드리는<br>세 가지 단어를 잘 기억해 주세요."
        </p>
        <p style="color: #666; margin-top: 8px; font-size: 0.85rem;">
            나중에 다시 여쭤볼 것이니, <b>소리 내어 크게 읽으며</b> 머릿속에 저장해 보세요.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    for word in st.session_state.memory_words:
        st.markdown(f'<div class="word-display">{word}</div>', unsafe_allow_html=True)

    if st.button("모두 외웠습니다", use_container_width=True):
        st.markdown("""
        <div class="feedback-box-fixed">
            ✅ 단어가 성공적으로 등록되었습니다.<br>잠시 후 다음 단계로 이동합니다.
        </div>
        """, unsafe_allow_html=True)
        time.sleep(2.5) 
        st.empty() # 잔상 제거
        return {"domain": "memory", "sub_game": "encoding", "status": "completed"}
    return None