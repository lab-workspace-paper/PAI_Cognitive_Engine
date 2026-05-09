import streamlit as st
from games.report.report_view import show_report

def run_debug():
    st.title("🛠 인지 리포트 테스트 모듈")
    
    # 1. 점수 강제 주입 (각 영역별 고유 키 매칭)
    if st.button("테스트 점수 삽입 및 리포트 호출"):
        st.session_state.final_score_orientation = 85.0
        st.session_state.final_score_memory = 90.0
        st.session_state.final_score_attention = 75.0
        st.session_state.final_score_executive = 80.0
        st.session_state.final_score_social = 95.0
        
        # 리포트 화면 진입을 위한 상태 플래그
        st.session_state.csv_ready = True
        st.session_state.user_id = "박사님_Test"
        st.rerun()

    # 2. 리포트 진입
    if 'csv_ready' in st.session_state:
        st.divider()
        show_report()

if __name__ == "__main__":
    run_debug()