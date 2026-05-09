import streamlit as st
import time
from games.attention import att_math, att_search

# [가중치 설정] 100점 만점 기준 영역별 배점
ATTENTION_SCORING_DB = {
    "CALCULATION": {"total_questions": 3, "total_domain_score": 70.0},
    "VISUAL_SEARCH": {"total_questions": 3, "total_domain_score": 30.0}
}

def start_attention():
    # [범용 로직] 모듈 간 일관성을 위해 상단 컨테이너로 감싸 잔상을 제어합니다.
    ui_container = st.empty() 
    
    with ui_container.container():
        steps = ["CALCULATION", "VISUAL_SEARCH"]
        
        # 세션 초기화
        if 'att_step' not in st.session_state:
            st.session_state.att_step = steps[0]
            st.session_state.results_log = []

        # [핵심] 상위 어드민으로 완료 신호 전달
        if st.session_state.att_step == "COMPLETED":
            return True

        # 1. 게임 실행 로직
        result = None
        if st.session_state.att_step == "CALCULATION":
            result = att_math.play()
        elif st.session_state.att_step == "VISUAL_SEARCH":
            result = att_search.play()

        # 2. 결과 수신 및 환산 로직
        if result is not None and isinstance(result, dict) and 'score' in result:
            if not any(log.get('step') == st.session_state.att_step for log in st.session_state.results_log):
                raw_score = result['score']
                db_config = ATTENTION_SCORING_DB[st.session_state.att_step]
                
                # 환산 점수 계산
                points_per_item = db_config['total_domain_score'] / db_config['total_questions']
                final_score = raw_score * points_per_item
                
                st.session_state.results_log.append({
                    'step': st.session_state.att_step,
                    '단계': st.session_state.att_step,
                    '원점수': raw_score,
                    '환산점수': round(final_score, 2)
                })
                
                # 3. 단계 이동 및 종료 로직
                idx = steps.index(st.session_state.att_step)
                if idx + 1 < len(steps):
                    st.session_state.att_step = steps[idx + 1]
                    st.rerun()
                else:
                    # 최종 합산 및 상태 전환
                    st.session_state.final_score_attention = sum(log.get('환산점수', 0) for log in st.session_state.results_log)
                    st.session_state.att_step = "COMPLETED"
                    st.rerun()
    
    return False