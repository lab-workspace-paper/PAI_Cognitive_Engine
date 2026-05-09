import streamlit as st
import time
from logger import record_performance
from games.social_cognition import soc_emotion, soc_situation

# 박사님의 데이터베이스를 그대로 반영한 고밀도 인지 평가 체계
COGNITIVE_SCORING_DB = {
    "2-1": {"무관심": 1.0, "슬픔": 0.7, "당황": 0.3, "분노": 0.0},
    "2-2": {"수줍음": 1.0, "지루함": 0.5, "공포": 0.2, "혐오": 0.0},
    "2-3": {"긴장": 1.0, "신뢰": 0.5, "기쁨": 0.0, "안도": 0.0},
    "2-4": {"공포": 1.0, "허탈": 0.5, "짜증": 0.2, "환희": 0.0},
    "2-5": {"조용히 해달라고 부탁한다": 1.0, "무시하고 잠을 잔다": 0.5, "같이 소리 지른다": 0.0},
    "2-6": {"잘 어울린다고 칭찬해준다": 1.0, "옷이 별로라고 한다": 0.3, "가격부터 묻는다": 0.0},
    "2-7": {"괜찮다고 다독이며 닦는다": 1.0, "화내며 사장님을 부른다": 0.5, "물값을 깎아달라고 한다": 0.0},
    "2-8": {"의견을 끝까지 듣고 완곡히 제안한다": 1.0, "그건 틀렸다고 끊는다": 0.3, "그냥 웃어버린다": 0.0}
}

def start_social():
    # [핵심] 상위 어드민으로 완료 신호 전달
    if st.session_state.get('soc_step') == "COMPLETED":
        return True

    if 'soc_step' not in st.session_state:
        st.session_state.soc_step = "EMOTION"
        st.session_state.results_log = []

    # 1. 게임 실행
    result = None
    if st.session_state.soc_step == "EMOTION":
        result = soc_emotion.play()
    elif st.session_state.soc_step == "SITUATION":
        result = soc_situation.play()

    # 2. 결과 수신 및 로그 적재
    if result and "q_id" in result:
        q_id, answer = result["q_id"], result["answer"]
        score = COGNITIVE_SCORING_DB.get(q_id, {}).get(answer, 0.0)
        
        # [중요] aggregator가 인식할 수 있도록 '환산점수' 키로 저장
        log_data = {
            'q_id': q_id, 
            'answer': answer, 
            '환산점수': score * 100, # 1.0 만점 기준을 100점 만점으로 환산
            'step': st.session_state.soc_step
        }
        record_performance(st.session_state.user_id, st.session_state.soc_step, log_data)
        st.session_state.results_log.append(log_data)
        st.rerun()

    # 3. 단계 제어
    if result and "sub_game" in result:
        if st.session_state.soc_step == "EMOTION":
            st.session_state.soc_step = "SITUATION"
        else:
            # [수정] 사회적 인지 전용 키(final_score_social)에 합산 저장
            total_sum = sum(log.get('환산점수', 0) for log in st.session_state.results_log)
            st.session_state.final_score_social = total_sum / 8.0
            st.session_state.soc_step = "COMPLETED"
        st.rerun()

    return False