import streamlit as st
from games.executive import executive_admin  # 관리자 모듈 호출

def run_executive_test():
    """
    집행기능 테스트: 모든 로직은 executive_admin 모듈로 위임
    """
    st.title("집행기능 로직 검증 모듈")
    
    # [1] 관리자 모듈의 실행 함수 호출
    # 모든 게임 흐름(Inhibition -> Trail) 및 점수 계산은 여기서 처리됨
    is_completed = executive_admin.start_executive()

    # [2] 결과 출력 및 초기화 처리
    if is_completed:
        st.success("모든 평가 완료")
        
        # 관리자 모듈의 로그를 참조하여 최종 리포트 출력
        if 'results_log' in st.session_state:
            total_score = sum(log.get('final_score', 0) for log in st.session_state.results_log)
            st.metric("종합 집행기능 점수", f"{total_score}점")
            st.table(st.session_state.results_log)
        
        if st.button("평가 초기화"):
            for key in ['exe_step', 'results_log', 'inhibition_count', 'inhibition_raw_score']:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()

if __name__ == "__main__":
    run_executive_test()