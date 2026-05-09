import streamlit as st

def play():
    st.markdown("""
    <style>
        .soc-card { background-color: #000033; padding: 25px; border-radius: 20px; border: 3px solid #D4AF37; text-align: center; margin-bottom: 20px; }
        .q-text { color: white; font-size: 1.5rem !important; font-weight: 900; line-height: 1.4; }
        
        div.stButton > button { 
            background-color: #000033 !important;
            color: #FFFFFF !important;
            border: 2px solid #000033 !important;
            height: 80px !important; 
            font-size: 1.6rem !important; 
            font-weight: 900 !important; 
            margin-bottom: 10px;
            border-radius: 8px !important;
        }
        div.stButton > button p,
        div.stButton > button span {
            color: #FFFFFF !important;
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

    situations = [
        {"q": "버스 안에서 옆 사람이 큰 소리로 통화하며 주위의 눈총을 받고 있습니다. 어떻게 행동해야 할까요?", "a": ["같이 소리 지른다", "조용히 해달라고 부탁한다", "무시하고 잠을 잔다"], "correct": "조용히 해달라고 부탁한다"},
        {"q": "친구가 새로 산 옷을 보여주며 기대에 찬 눈빛으로 묻습니다. '이거 어때?' 가장 적절한 대답은?", "a": ["옷이 별로라고 한다", "잘 어울린다고 칭찬해준다", "가격부터 묻는다"], "correct": "잘 어울린다고 칭찬해준다"},
        {"q": "식당에서 종업원이 실수로 옷에 물을 쏟고 당황해합니다. 가장 성숙한 대처는?", "a": ["화내며 사장님을 부른다", "괜찮다고 다독이며 닦는다", "물값을 깎아달라고 한다"], "correct": "괜찮다고 다독이며 닦는다"},
        {"q": "회의 중 동료의 의견이 틀렸음을 발견했습니다. 어떻게 말하는 것이 좋을까요?", "a": ["그건 틀렸다고 끊는다", "의견을 끝까지 듣고 완곡히 제안한다", "그냥 웃어버린다"], "correct": "의견을 끝까지 듣고 완곡히 제안한다"}
    ]

    if 'sit_idx' not in st.session_state:
        st.session_state.sit_idx = 0
        st.session_state.sit_score = 0

    if st.session_state.sit_idx >= len(situations):
        # [수정] 완료 시 상태 전달
        res = {"sub_game": "situation", "score": st.session_state.sit_score}
        del st.session_state.sit_idx, st.session_state.sit_score
        return res

    curr = situations[st.session_state.sit_idx]
    st.markdown(f'<div class="soc-card"><p class="q-text">{curr["q"]}</p><p style="color:#D4AF37;">문항: {st.session_state.sit_idx + 1} / 4</p></div>', unsafe_allow_html=True)

    for i, opt in enumerate(curr["a"]):
        # [수정] 버튼 클릭 시 해당 문항 ID(2-5부터 2-8까지 순차 부여)와 답변 반환
        if st.button(opt, key=f"sit_{st.session_state.sit_idx}_{i}", use_container_width=True):
            result = {"q_id": f"2-{st.session_state.sit_idx + 5}", "answer": opt}
            if opt == curr["correct"]:
                st.session_state.sit_score += 1
                st.balloons()
            st.session_state.sit_idx += 1
            return result
    return None