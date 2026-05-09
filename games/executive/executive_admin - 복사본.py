import streamlit as st
from games.executive import exe_inhibition, exe_trail_making

# [가중치 설정]
EXEC_SCORING_DB = {
    "INHIBITION": {"total_questions": 5, "total_domain_score": 40.0},
    "TRAIL": {"total_questions": 10, "total_domain_score": 60.0}
}

def start_executive():
    if 'exe_step' not in st.session_state:
        st.session_state.exe_step = "INHIBITION"
        st.session_state.results_log = []
        st.session_state.inhibition_count = 0
        st.session_state.inhibition_correct_sum = 0 # 합산용 변수 추가

    # INHIBITION 단계 (5회 누적)
    if st.session_state.exe_step == "INHIBITION":
        if st.session_state.inhibition_count < 5:
            result = exe_inhibition.play()
            if result:
                if result.get('is_correct'):
                    st.session_state.inhibition_correct_sum += 1
                st.session_state.inhibition_count += 1
                st.rerun()
        else:
            # 5회 완료 시 환산 및 로그 적재
            db = EXEC_SCORING_DB["INHIBITION"]
            final_score = (st.session_state.inhibition_correct_sum / db['total_questions']) * db['total_domain_score']
            st.session_state.results_log.append({
                'step': 'INHIBITION', 
                'raw_score': st.session_state.inhibition_correct_sum, 
                '환산점수': round(final_score, 2) # aggregator를 위해 '환산점수' 키 유지
            })
            st.session_state.exe_step = "TRAIL"
            st.rerun()

    # TRAIL 단계
    elif st.session_state.exe_step == "TRAIL":
        result = exe_trail_making.play()
        if result:
            raw_score = result.get('score', 0)
            db = EXEC_SCORING_DB["TRAIL"]
            final_score = (raw_score / db['total_questions']) * db['total_domain_score']
            st.session_state.results_log.append({
                'step': 'TRAIL', 
                'raw_score': raw_score, 
                '환산점수': round(final_score, 2) # aggregator를 위해 '환산점수' 키 유지
            })
            # [수정] 집행기능 전용 키(final_score_executive)에 저장
            st.session_state.final_score_executive = sum(log.get('환산점수', 0) for log in st.session_state.results_log)
            st.session_state.exe_step = "COMPLETED"
            st.rerun()

    return st.session_state.exe_step == "COMPLETED"