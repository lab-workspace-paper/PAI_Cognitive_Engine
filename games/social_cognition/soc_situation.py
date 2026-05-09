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
            color: #FFFFFF !important;
            border: 2px solid #D4AF37 !important;
            height: 70px !important; 
            font-size: 1.2rem !important; 
            font-weight: 800 !important; 
            margin-bottom: 8px !important;
            border-radius: 10px !important;
        }
        div.stButton > button p, div.stButton > button span { color: #FFFFFF !important; }
        div.stButton > button:hover { background-color: #F8F9FA !important; }
        div.stButton > button:hover p, div.stButton > button:hover span { color: #000033 !important; }
    </style>
    """, unsafe_allow_html=True)

    all_situations = [
        # 문항 1: 공공장소 에티켓 및 대처
        [
            {"q": "버스 안에서 옆 사람이 큰 소리로 통화하며 주위의 눈총을 받고 있습니다. 어떻게 할까요?", "opts": {"조용히 해달라고 부탁한다": 1.0, "무시하고 잠을 잔다": 0.5, "같이 소리 지른다": 0.0}},
            {"q": "엘리베이터를 타려는 순간, 안에서 내리는 사람과 마주쳤습니다. 올바른 행동은?", "opts": {"내리는 사람이 다 내린 후 탄다": 1.0, "그냥 옆으로 비킨다": 0.5, "먼저 밀고 들어간다": 0.0}},
            {"q": "도서관에서 옆 자리 사람이 계속해서 과자를 먹으며 소음을 냅니다.", "opts": {"관리자에게 알리거나 완곡히 주의를 준다": 1.0, "책상을 세게 친다": 0.5, "똑같이 소음을 낸다": 0.0}},
            {"q": "길을 걷다 어르신이 무거운 짐을 들고 계단을 오르시는 것을 보았습니다.", "opts": {"도와드릴까요라고 묻고 짐을 들어드린다": 1.0, "멀리서 지켜본다": 0.5, "모른 척 빨리 지나간다": 0.0}},
            {"q": "공연 중 앞 좌석 사람이 스마트폰을 사용해 시야를 방해합니다.", "opts": {"잠시 후에 조심스럽게 사용 자제를 요청한다": 1.0, "공연장을 나간다": 0.5, "뒤에서 발로 찬다": 0.0}}
        ],
        # 문항 2: 대인관계 및 의사소통
        [
            {"q": "친구가 새로 산 옷을 보여주며 기대에 찬 눈빛으로 묻습니다. '이거 어때?'", "opts": {"잘 어울린다고 칭찬해준다": 1.0, "가격부터 묻는다": 0.5, "옷이 별로라고 한다": 0.0}},
            {"q": "오랜만에 만난 지인이 몰라보게 수척해졌을 때, 가장 적절한 인사는?", "opts": {"반갑게 인사하며 안부를 묻는다": 1.0, "어디 아프냐고 묻는다": 0.5, "건강해 보인다고 거짓말한다": 0.0}},
            {"q": "모임 시간에 10분 정도 늦을 것 같습니다. 어떻게 하는 것이 좋을까요?", "opts": {"미리 전화를 해서 상황을 알린다": 1.0, "도착해서 미안하다고 한다": 0.5, "연락 없이 빨리 간다": 0.0}},
            {"q": "대화 중 상대방의 얼굴에 음식물이 묻은 것을 발견했습니다.", "opts": {"조용히 본인 얼굴을 가리키며 알려준다": 1.0, "그냥 모른 척한다": 0.5, "크게 웃으며 말해준다": 0.0}},
            {"q": "친구가 슬픈 일을 겪어 울고 있을 때, 가장 성숙한 태도는?", "opts": {"조용히 곁에 있어주며 들어준다": 1.0, "다른 재미있는 얘기를 한다": 0.5, "울지 말라고 다그친다": 0.0}}
        ],
        # 문항 3: 갈등 관리 및 문제 해결
        [
            {"q": "식당에서 종업원이 실수로 옷에 물을 쏟고 당황해합니다. 가장 성숙한 대처는?", "opts": {"괜찮다고 다독이며 닦는다": 1.0, "사장님을 부른다": 0.5, "물값을 깎아달라고 한다": 0.0}},
            {"q": "마트 계산대에서 뒤에 있는 사람이 급한 사정을 말하며 양보를 부탁합니다.", "opts": {"여유가 있다면 기꺼이 양보한다": 1.0, "무시하고 계산을 계속한다": 0.5, "절대 안 된다고 화낸다": 0.0}},
            {"q": "주차장에서 누군가 내 차를 살짝 긁고 메모를 남겨두었습니다.", "opts": {"연락해 주셔서 감사하다고 하며 처리한다": 1.0, "그냥 없던 일로 한다": 0.5, "전화해서 크게 화를 낸다": 0.0}},
            {"q": "층간 소음 문제로 이웃과 얼굴을 붉히게 되었습니다.", "opts": {"정중히 대화를 시도하거나 관리실에 중재를 요청한다": 1.0, "경찰에 신고한다": 0.5, "똑같이 소음을 낸다": 0.0}},
            {"q": "물건을 샀는데 결제 금액이 잘못된 것을 집에 와서 알았습니다.", "opts": {"영수증을 챙겨 정중히 재계산을 요청한다": 1.0, "그냥 포기한다": 0.5, "가게에 가서 화를 낸다": 0.0}}
        ],
        # 문항 4: 직장 및 협력 상황
        [
            {"q": "회의 중 동료의 의견이 틀렸음을 발견했습니다. 어떻게 말하는 것이 좋을까요?", "opts": {"의견을 끝까지 듣고 완곡히 제안한다": 1.0, "그냥 웃어버린다": 0.5, "그건 틀렸다고 끊는다": 0.0}},
            {"q": "팀 프로젝트 중 한 명의 업무 진행이 늦어지고 있습니다.", "opts": {"도와줄 부분이 있는지 묻는다": 1.0, "내 일만 하고 퇴근한다": 0.5, "왜 늦냐고 비난한다": 0.0}},
            {"q": "상사가 바쁜 와중에 새로운 업무 지시를 내렸습니다.", "opts": {"우선순위를 확인하고 일정을 조율한다": 1.0, "못 한다고 거절한다": 0.5, "그냥 쌓아둔다": 0.0}},
            {"q": "동료가 사생활과 관련된 고민을 털어놓으며 비밀을 지켜달라고 합니다.", "opts": {"끝까지 비밀을 지키고 공감해 준다": 1.0, "귀찮으니 듣지 않는다": 0.5, "다른 사람에게 말한다": 0.0}},
            {"q": "회의 시간에 아이디어가 떠오르지 않아 침묵이 흐르고 있습니다.", "opts": {"서툰 아이디어라도 먼저 제안해 본다": 1.0, "조용히 눈을 피한다": 0.5, "빨리 끝내자고 재촉한다": 0.0}}
        ]
    ]

    if 'sit_idx' not in st.session_state:
        st.session_state.sit_idx = 0
        st.session_state.sit_score = 0
        
        # 각 카테고리에서 1문제씩 무작위 추출 후 선택지(keys) 셔플
        temp_selected = [random.choice(pool) for pool in all_situations]
        for item in temp_selected:
            shuffled = list(item["opts"].keys())
            random.shuffle(shuffled)
            item["shuffled_a"] = shuffled
            
        st.session_state.selected_sit = temp_selected

    # 게임 종료 시 결과 반환
    if st.session_state.sit_idx >= len(st.session_state.selected_sit):
        res = {
            "domain": "social", 
            "sub_game": "situation", 
            "score": st.session_state.sit_score
        }
        for k in ['sit_idx', 'sit_score', 'selected_sit']:
            if k in st.session_state: del st.session_state[k]
        st.empty()
        return res

    st.markdown('<div class="app-container">', unsafe_allow_html=True)
    st.markdown('<h3 style="color: white; margin-bottom: 10px;">🤝 사회 인지: 상황 판단 측정</h3>', unsafe_allow_html=True)

    curr = st.session_state.selected_sit[st.session_state.sit_idx]
    st.markdown(f'<div class="soc-card"><p class="q-text">"{curr["q"]}"</p><p style="color:#D4AF37; font-weight:700;">문항: {st.session_state.sit_idx + 1} / 4</p></div>', unsafe_allow_html=True)

    for i, opt in enumerate(curr["shuffled_a"]):
        if st.button(opt, key=f"sit_{st.session_state.sit_idx}_{i}", use_container_width=True):
            # [핵심 수리] 텍스트가 아닌 해당 선택지의 '가중치(weight)'를 직접 추출
            weight = curr["opts"][opt]
            
            # 어드민에 텍스트 정답 여부가 아닌, 가중치 값(score_weight) 자체를 즉시 송출
            round_result = {
                "q_id": f"2-{st.session_state.sit_idx + 5}", 
                "answer": opt,
                "score_weight": weight
            }
            
            if weight == 1.0:
                st.session_state.sit_score += 1
                st.balloons()
                
            st.session_state.sit_idx += 1
            return round_result
            
    st.markdown('</div>', unsafe_allow_html=True)
    return None