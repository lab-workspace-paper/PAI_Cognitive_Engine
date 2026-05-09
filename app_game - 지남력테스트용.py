import streamlit as st
import time
from games.orientation import orient_admin

def run_orientation_test():
    """
    지남력 검증 전용 모듈
    박사님의 즉각적인 로직 검증을 위해 인터페이스를 단순화함
    """
    st.title("지남력(Orientation) 로직 검증 모듈")

    # [1] 테스트 환경 설정 (인증 절차 생략)
    if 'user_id' not in st.session_state:
        st.session_state.user_id = "ADMIN_TEST_USER"
    
    # 환경 설정 초기화
    if 'env_settings' not in st.session_state:
        st.session_state.env_settings = {"location": "병원", "floor": 1}

    # [2] 지남력 관리자 호출
    # orient_admin 내부에서 전체 단계(YEAR_CHECK ~ DAY_CHECK)가 순차적으로 실행됨
    is_completed = orient_admin.start_orientation()

    # [3] 결과 출력 및 초기화
    if is_completed:
        st.success("지남력 평가 완료")
        
        # 결과 로그 시각화
        if 'results_log' in st.session_state and st.session_state.results_log:
            st.subheader("평가 데이터 로그")
            st.table(st.session_state.results_log)
        
        # 즉각적인 재테스트를 위한 초기화 버튼
        if st.button("평가 초기화 및 재시작"):
            for key in ['orient_step', 'results_log', 'quiz_start_time']:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()

if __name__ == "__main__":
    run_orientation_test()