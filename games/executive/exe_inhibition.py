import streamlit as st
import random
import time

def play():
    color_map = {"빨강": "#FF5252", "파랑": "#448AFF", "노랑": "#FFD700", "초록": "#4CAF50"}
    names = list(color_map.keys())

    def get_new_q():
        word = random.choice(names)
        color_name = random.choice([n for n in names if n != word])
        return word, color_name, color_map[color_name]

    if 'q_word' not in st.session_state:
        st.session_state.q_word, st.session_state.q_color_name, st.session_state.q_color_hex = get_new_q()

    # [1] 중앙 정렬 및 모바일 최적화 스타일 (중괄호 {{ }} 처리 완료)
    st.markdown(f"""
    <style>
        .inh-wrapper {{ max-width: 500px; margin: 0 auto; text-align: center; }}
        .inh-card {{ 
            background-color: #000033; padding: 20px; border-radius: 20px; border: 3px solid #D4AF37; margin-bottom: 15px; 
            display: flex; flex-direction: column; align-items: center; justify-content: center; 
        }}
        
        .stroop-text-dynamic {{ 
            color: {st.session_state.q_color_hex} !important; 
            font-size: 3.5rem !important; 
            font-weight: 900 !important; 
            margin: 10px 0; 
            text-align: center;
            width: 100%;
        }}
        
        /* 버튼 스타일 최적화 (모바일 가시성 확보) */
        div.stButton > button {{
            background-color: #000033 !important;
            color: #FFFFFF !important;
            border: 2px solid #D4AF37 !important;
            border-radius: 10px !important;
            height: 65px !important; 
            margin-bottom: 5px !important;
        }}
        
        div.stButton > button p {{
            color: #FFFFFF !important;
            font-size: 1.6rem !important; 
            font-weight: 900 !important;
        }}
        
        div.stButton > button:hover {{
            background-color: #F8F9FA !important;
            border: 2px solid #000033 !important;
        }}
        div.stButton > button:hover p {{
            color: #000033 !important;
        }}
    </style>
    """, unsafe_allow_html=True)

    # [2] 문제 카드 섹션 (제시어 및 진행 상황 중앙 정렬)
    current_trial = st.session_state.get('inhibition_count', 0) + 1
    
    st.markdown('<div class="inh-wrapper">', unsafe_allow_html=True)
    st.markdown(f"""
        <div class="inh-card">
            <div style="color:white; font-size:1.1rem; text-align:center;">글자의 색상을 선택하세요</div>
            <div class="stroop-text-dynamic">{st.session_state.q_word}</div>
            <div style="color:#D4AF37; font-weight:800; font-size:1.2rem; text-align:center;">공정 진행: {current_trial} / 5</div>
        </div>
    """, unsafe_allow_html=True)

    # [3] 선택지 버튼 레이아웃
    container = st.container()
    with container:
        cols = st.columns(2)
        for i, name in enumerate(names):
            with cols[i % 2]:
                if st.button(name, key=f"btn_{name}", use_container_width=True):
                    is_correct = (name == st.session_state.q_color_name)
                    if is_correct:
                        st.balloons() # 정답 시 풍선 효과 적용
                    else:
                        st.toast(f"오답! 정답은 {st.session_state.q_color_name}", icon="❌")
                    
                    # 세션 데이터 정리
                    del st.session_state.q_word
                    del st.session_state.q_color_name
                    del st.session_state.q_color_hex
                    
                    time.sleep(0.5)
                    st.empty() 
                    return {"is_correct": is_correct}

    st.markdown('</div>', unsafe_allow_html=True)
    return None