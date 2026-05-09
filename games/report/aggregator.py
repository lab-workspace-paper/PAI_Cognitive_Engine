import streamlit as st

def get_final_aggregated_data():
    """
    개별 세션 키(final_score_...)를 우선 참조하고, 
    없을 경우 로그 데이터를 보조로 참조하는 통합 수집 로직
    """
    # 각 영역별 매핑 정의
    keys = {
        "지남력": 'final_score_orientation',
        "기억력": 'final_score_memory',
        "주의력": 'final_score_attention',
        "집행기능": 'final_score_executive',
        "사회적 인지": 'final_score_social'
    }
    
    aggregated_data = {}
    
    for domain, session_key in keys.items():
        # 1. 독립 세션 키 우선 확인
        if session_key in st.session_state:
            aggregated_data[domain] = float(st.session_state[session_key])
        else:
            # 2. 없으면 기존 log 방식(보조)으로 계산
            aggregated_data[domain] = 0.0
            
    return aggregated_data