import streamlit as st

def play():
    st.markdown("""
    <style>
        .soc-card { background-color: #000033; padding: 25px; border-radius: 20px; border: 3px solid #D4AF37; text-align: center; margin-bottom: 20px; }
        .q-text { color: white; font-size: 1.6rem !important; font-weight: 900; line-height: 1.4; }
        
        div.stButton > button { 
            background-color: #000033 !important;
            height: 90px !important; 
            font-size: 1.8rem !important; 
            font-weight: 900 !important; 
            color: #D4AF37 !important;
            border: 2px solid #D4AF37 !important;
            border-radius: 8px !important;
        }
        div.stButton > button p,
        div.stButton > button span {
            color: #D4AF37 !important;
        }
        
        div.stButton > button:hover,
        div.stButton > button:active,
        div.stButton > button:focus {
            background-color: #F8F9FA !important;
            border: 2px solid #000033 !important;
            transform: scale(1.02);
        }
        div.stButton > button:hover p,
        div.stButton > button:hover span,
        div.stButton > button:active p,
        div.stButton > button:active span,
        div.stButton > button:focus p,
        div.stButton > button:focus span {
            color: #000033 !important;
        }
    </style>
    """, unsafe_allow_html=True)

    questions = [
        {"q": "동료가 내 인사를 못 본 체하고 굳은 표정으로 지나갑니다. 어떤 감정일까요?", "a": ["분노", "무관심", "당황", "슬픔"], "correct": "무관심"},
        {"q": "친구가 선물을 건네며 뺨을 붉히고 눈을 맞추지 못합니다. 어떤 감정일까요?", "a": ["수줍음", "공포", "혐오", "지루함"], "correct": "수줍음"},
        {"q": "발표를 앞둔 팀원이 손을 떨며 입술을 바짝바짝 축이고 있습니다.", "a": ["기쁨", "긴장", "신뢰", "안도"], "correct": "긴장"},
        {"q": "아이를 잃어버린 부모가 창백한 안색으로 사방을 두리번거립니다.", "a": ["허탈", "짜증", "공포", "환희"], "correct": "공포"}
    ]

    if 'emo_idx' not in st.session_state:
        st.session_state.emo_idx = 0
        st.session_state.emo_score = 0

    if st.session_state.emo_idx >= len(questions):
        # [수정] 마지막에 점수뿐만 아니라, 선택 데이터도 상위로 넘길 수 있도록 구조 유지
        res = {"sub_game": "emotion", "score": st.session_state.emo_score}
        del st.session_state.emo_idx, st.session_state.emo_score
        return res

    curr = questions[st.session_state.emo_idx]
    st.markdown(f'<div class="soc-card"><p class="q-text">{curr["q"]}</p><p style="color:#D4AF37;">문항: {st.session_state.emo_idx + 1} / 4</p></div>', unsafe_allow_html=True)

    cols = st.columns(2)
    for i, opt in enumerate(curr["a"]):
        if cols[i % 2].button(opt, key=f"emo_{st.session_state.emo_idx}_{i}", use_container_width=True):
            # [수정] 버튼 클릭 시 현재 문항 인덱스와 선택지를 반환하여 상위 모듈이 인식하게 함
            result = {"q_id": f"2-{st.session_state.emo_idx + 1}", "answer": opt}
            if opt == curr["correct"]:
                st.session_state.emo_score += 1
                st.balloons()
            st.session_state.emo_idx += 1
            return result # 여기에서 상위 모듈로 즉시 전달
    return None