import streamlit as st
from games.attention import att_math, att_search
from games.attention import attention_admin  # 어드민 모듈 import

def run_attention_test():
    st.title("주의 집중력 로직 검증 모듈")
    
    # [1] 실행 흐름 관리
    if 'att_step' not in st.session_state:
        st.session_state.att_step = "CALCULATION"
        st.session_state.results_log = []

    # [2] 단계별 게임 실행
    result = None
    if st.session_state.att_step == "CALCULATION":
        result = att_math.play()
    elif st.session_state.att_step == "VISUAL_SEARCH":
        result = att_search.play()

    # [3] 결과가 들어오면 어드민 로직 호출 (이 부분이 핵심!)
    if result is not None and isinstance(result, dict):
        # 어드민 모듈의 환산 로직을 직접 실행하여 점수 계산
        raw_score = result.get('score', 0)
        
        # 어드민 DB 기반 계산
        db_config = attention_admin.ATTENTION_SCORING_DB[st.session_state.att_step]
        points_per_item = db_config['total_domain_score'] / db_config['total_questions']
        final_score = raw_score * points_per_item
        
        # 로그에 환산된 점수 저장
        st.session_state.results_log.append({
            '단계': st.session_state.att_step,
            '원점수': raw_score,
            '환산점수': round(final_score, 2)
        })
        
        # 단계 전환
        if st.session_state.att_step == "CALCULATION":
            st.session_state.att_step = "VISUAL_SEARCH"
            st.rerun()
        else:
            st.session_state.att_step = "COMPLETED"
            st.rerun()

    # [4] 결과 출력 (환산 점수 시각화)
    if st.session_state.att_step == "COMPLETED":
        st.success("모든 평가 완료")
        
        total_score = sum(log['환산점수'] for log in st.session_state.results_log)
        
        # 종합 점수와 상세 기록 출력
        st.metric("최종 종합 환산 점수", f"{total_score}점")
        st.table(st.session_state.results_log)
        
        if st.button("평가 초기화"):
            for key in ['att_step', 'results_log']:
                if key in st.session_state: del st.session_state[key]
            st.rerun()

if __name__ == "__main__":
    run_attention_test()