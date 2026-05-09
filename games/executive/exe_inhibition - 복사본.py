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

    st.markdown(f"""
    <style>
        .inh-wrapper {{ max-width: 500px; margin: 0 auto; text-align: center; }}
        .inh-card {{ background-color: #000033; padding: 25px; border-radius: 20px; border: 3px solid #D4AF37; margin-bottom: 20px; }}
        
        .stroop-text-dynamic,
        .stroop-text-dynamic p,
        .stroop-text-dynamic span {{ 
            color: {st.session_state.q_color_hex} !important; 
            font-size: 4.5rem !important; 
            font-weight: 900 !important; 
            margin: 15px 0; 
            display: flex;
            justify-content: center;
            align-items: center;
        }}
        
        /* 하단 2행 2열 선택지 버튼 체적 및 텍스트 규격 상향 조정 */
        div.stButton > button {{
            background-color: #000033 !important;
            color: #FFFFFF !important;
            border: 2px solid #000033 !important;
            border-radius: 12px !important;
            height: 85px !important; /* 물리적 크기 확대 */
            transition: all 0.2s ease !important;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1) !important;
        }}
        
        /* 버튼 내부 텍스트 가시성 극대화 및 극강의 볼드 처리 */
        div.stButton > button p,
        div.stButton > button span {{
            color: #FFFFFF !important;
            font-size: 2.2rem !important; /* 글씨 크기 대폭 상향 */
            font-weight: 900 !important;  /* 확고한 볼드 처리 */
        }}
        
        div.stButton > button:hover,
        div.stButton > button:active,
        div.stButton > button:focus {{
            background-color: #F8F9FA !important;
            border: 2px solid #000033 !important;
            transform: scale(1.02);
        }}
        
        div.stButton > button:hover p,
        div.stButton > button:hover span,
        div.stButton > button:active p,
        div.stButton > button:active span,
        div.stButton > button:focus p,
        div.stButton > button:focus span {{
            color: #000033 !important;
        }}
    </style>
    """, unsafe_allow_html=True)

    current_trial = st.session_state.get('inhibition_count', 0) + 1

    st.markdown('<div class="inh-wrapper">', unsafe_allow_html=True)
    st.markdown(f"""
        <div class="inh-card">
            <div style="color:white; font-size:1.1rem;">글자의 색상을 선택하세요</div>
            <div class="stroop-text-dynamic">{st.session_state.q_word}</div>
            <div style="color:#D4AF37; font-weight:800; font-size:1.2rem;">공정 진행: {current_trial} / 5</div>
        </div>
    """, unsafe_allow_html=True)

    container = st.container()
    with container:
        cols = st.columns(2)
        for i, name in enumerate(names):
            with cols[i % 2]:
                if st.button(name, key=f"btn_{name}", use_container_width=True):
                    is_correct = (name == st.session_state.q_color_name)
                    if is_correct:
                        st.toast("정답!", icon="🎯")
                    else:
                        st.toast(f"오답! 정답은 {st.session_state.q_color_name}", icon="❌")
                    
                    del st.session_state.q_word
                    del st.session_state.q_color_name
                    del st.session_state.q_color_hex
                    
                    time.sleep(0.5)
                    return {"is_correct": is_correct}

    st.markdown('</div>', unsafe_allow_html=True)
    return None