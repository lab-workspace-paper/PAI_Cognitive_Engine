import streamlit as st
from games.memory import memory_admin

def run_test_module():
    st.title("🧠 기억력 게임 실시간 검증기")
    
    # [1] 기억력 테스트 바로 실행
    # 기억력 모듈 내부 로직(ENCODING -> FIGURE -> ...)이 순차적으로 실행됨
    is_completed = memory_admin.start_memory()

    # [2] 결과 출력
    if is_completed:
        st.success("모든 기억력 평가 완료")
        results = st.session_state.get('results_log', [])
        if results:
            st.table(results)
        
        if st.button("게임 초기화"):
            # 기억력 관련 세션만 깔끔하게 삭제
            for key in ['mem_step', 'results_log', 'figure_count', 'quiz_start_time']:
                if key in st.session_state: del st.session_state[key]
            st.rerun()

if __name__ == "__main__":
    run_test_module()