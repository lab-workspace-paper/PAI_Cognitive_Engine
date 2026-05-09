import streamlit as st
import random

def play():
    st.markdown("""
    <style>
        .app-container { max-width: 500px; margin: 0 auto; }
        .soc-card { 
            background-color: #000033; padding: 20px; border-radius: 20px; 
            border: 3px solid #D4AF37; text-align: center; margin-bottom: 15px; 
        }
        .q-text { color: white; font-size: 1.3rem !important; font-weight: 800; line-height: 1.4; }
        
        div.stButton > button { 
            background-color: #000033 !important;
            height: 65px !important; 
            font-size: 1.4rem !important; 
            font-weight: 800 !important; 
            color: #D4AF37 !important;
            border: 2px solid #D4AF37 !important;
            border-radius: 10px !important;
            margin-bottom: 5px !important;
        }
        div.stButton > button p, div.stButton > button span { color: #D4AF37 !important; }
        div.stButton > button:hover { background-color: #F8F9FA !important; }
        div.stButton > button:hover p, div.stButton > button:hover span { color: #000033 !important; }
    </style>
    """, unsafe_allow_html=True)

    all_questions = [
        [
            {"q": "동료가 내 인사를 못 본 체하고 굳은 표정으로 지나갑니다.", "opts": {"무관심": 1.0, "당황": 0.5, "슬픔": 0.2, "분노": 0.0}},
            {"q": "상대방이 내 말을 자꾸 끊으며 미간을 찌푸리고 한숨을 쉽니다.", "opts": {"불쾌": 1.0, "평온": 0.5, "기쁨": 0.2, "감사": 0.0}},
            {"q": "지하철에서 누군가 내 발을 밟고도 사과 없이 그냥 가버립니다.", "opts": {"분노": 1.0, "지루함": 0.5, "연민": 0.2, "신뢰": 0.0}},
            {"q": "오랜만에 만난 지인이 내 이름을 기억하지 못하고 멍하니 쳐다봅니다.", "opts": {"무안": 1.0, "당황": 0.5, "공포": 0.2, "환희": 0.0}},
            {"q": "회의 중에 누군가 내 의견을 무시하고 다른 사람과 잡담을 합니다.", "opts": {"소외감": 1.0, "안도감": 0.5, "자부심": 0.2, "설레임": 0.0}}
        ],
        [
            {"q": "친구가 선물을 건네며 뺨을 붉히고 눈을 맞추지 못합니다.", "opts": {"수줍음": 1.0, "지루함": 0.5, "공포": 0.2, "혐오": 0.0}},
            {"q": "낯선 사람 앞에서 말을 하려다 목소리가 떨리고 고개를 숙입니다.", "opts": {"긴장": 1.0, "슬픔": 0.5, "짜증": 0.2, "분노": 0.0}},
            {"q": "면접장 문 앞에서 한 지원자가 계속 깊은 숨을 내쉬고 있습니다.", "opts": {"불안": 1.0, "흥분": 0.5, "여유": 0.2, "감동": 0.0}},
            {"q": "칭찬을 듣자 갑자기 고개를 돌리며 어색하게 웃음을 터뜨립니다.", "opts": {"쑥스러움": 1.0, "의심": 0.5, "허탈": 0.2, "증오": 0.0}},
            {"q": "실수를 저지른 직원이 손가락을 만지작거리며 땅만 보고 있습니다.", "opts": {"죄책감": 1.0, "평화": 0.5, "자신감": 0.2, "기쁨": 0.0}}
        ],
        [
            {"q": "발표를 앞둔 팀원이 손을 떨며 입술을 바짝바짝 축이고 있습니다.", "opts": {"긴장": 1.0, "안도": 0.5, "신뢰": 0.2, "기쁨": 0.0}},
            {"q": "처음 본 상담사가 내 이야기를 경청하며 부드럽게 고개를 끄덕입니다.", "opts": {"신뢰": 1.0, "경계": 0.5, "지루함": 0.2, "혐오": 0.0}},
            {"q": "중요한 계약을 앞두고 상대가 계속 시계를 보며 다리를 떱니다.", "opts": {"초조": 1.0, "침착": 0.5, "감동": 0.2, "행복": 0.0}},
            {"q": "오랜 친구가 내 손을 꽉 잡으며 말없이 눈을 바라봅니다.", "opts": {"위로": 1.0, "당황": 0.5, "짜증": 0.2, "분노": 0.0}},
            {"q": "낯선 골목길에서 누군가 나를 따라오는 듯한 발자국 소리가 들립니다.", "opts": {"공포": 1.0, "지루함": 0.5, "환희": 0.2, "감사": 0.0}}
        ],
        [
            {"q": "아이를 잃어버린 부모가 창백한 안색으로 사방을 두리번거립니다.", "opts": {"공포": 1.0, "허탈": 0.5, "짜증": 0.2, "환희": 0.0}},
            {"q": "친구가 소중히 아끼던 물건이 깨진 것을 보고 눈시울을 붉힙니다.", "opts": {"슬픔": 1.0, "호기심": 0.5, "분노": 0.2, "기쁨": 0.0}},
            {"q": "사고 현장을 목격한 행인이 입을 가린 채 몸을 부르르 떨고 있습니다.", "opts": {"충격": 1.0, "만족": 0.5, "안도": 0.2, "평온": 0.0}},
            {"q": "키우던 강아지가 아파서 축 처진 모습을 보는 주인의 표정이 어둡습니다.", "opts": {"걱정": 1.0, "질투": 0.5, "지루함": 0.2, "분노": 0.0}},
            {"q": "합격 통지를 받은 수험생이 자리에 주저앉아 펑펑 울고 있습니다.", "opts": {"감격": 1.0, "절망": 0.5, "공포": 0.2, "혐오": 0.0}}
        ]
    ]

    if 'emo_idx' not in st.session_state:
        st.session_state.emo_idx = 0
        st.session_state.emo_score = 0
        temp_selected = [random.choice(pool) for pool in all_questions]
        for item in temp_selected:
            shuffled = list(item["opts"].keys())
            random.shuffle(shuffled)
            item["shuffled_a"] = shuffled
        st.session_state.selected_q = temp_selected

    if st.session_state.emo_idx >= len(st.session_state.selected_q):
        res = {"domain": "social", "sub_game": "emotion", "score": st.session_state.emo_score}
        for k in ['emo_idx', 'emo_score', 'selected_q']:
            if k in st.session_state: del st.session_state[k]
        st.empty()
        return res

    st.markdown('<div class="app-container">', unsafe_allow_html=True)
    st.markdown('<h3 style="color: white; margin-bottom: 10px;">🎭 사회 인지: 감정 추론 측정</h3>', unsafe_allow_html=True)

    curr = st.session_state.selected_q[st.session_state.emo_idx]
    st.markdown(f'<div class="soc-card"><p class="q-text">"{curr["q"]}"</p><p style="color:#D4AF37; font-weight:700;">문항: {st.session_state.emo_idx + 1} / 4</p></div>', unsafe_allow_html=True)

    cols = st.columns(2)
    for i, opt in enumerate(curr["shuffled_a"]):
        if cols[i % 2].button(opt, key=f"emo_{st.session_state.emo_idx}_{i}", use_container_width=True):
            weight = curr["opts"][opt]
            round_result = {
                "q_id": f"2-{st.session_state.emo_idx + 1}", 
                "answer": opt,
                "score_weight": weight
            }
            if weight == 1.0:
                st.session_state.emo_score += 1
                st.balloons()
            st.session_state.emo_idx += 1
            return round_result
            
    st.markdown('</div>', unsafe_allow_html=True)
    return None