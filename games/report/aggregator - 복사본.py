import streamlit as st

def get_final_aggregated_data():
    """
    각 어드민 모듈이 st.session_state.results_log에 남긴 데이터를
    영역별로 취합하여 리포트용 딕셔너리로 반환합니다.
    """
    
    # 각 영역별 최종 합산 점수 저장소
    aggregated_data = {
        "지남력": 0.0,
        "기억력": 0.0,
        "주의력": 0.0,
        "집행기능": 0.0,
        "사회적 인지": 0.0
    }

    # [중요] 각 어드민 파일들이 실행 완료 후 세션에 남긴 데이터를 순회
    # 각 어드민은 '환산점수' 필드를 포함한 리스트를 results_log에 저장하고 있습니다.
    
    # 1. 지남력 점수 취합
    if 'results_log' in st.session_state:
        # 주의: 만약 통합 세션을 사용 중이라면 각 어드민이 로그를 덮어쓰지 않도록 
        # 세션 키를 분리했는지 확인이 필요합니다. 
        # 영역별로 키가 분리되어 있다면 아래와 같이 접근합니다.
        
        # 예시: 개별 어드민별로 로그를 남겼을 경우
        # aggregated_data["지남력"] = sum(item.get('환산점수', 0) for item in st.session_state.get('orient_log', []))
        # aggregated_data["주의력"] = sum(item.get('환산점수', 0) for item in st.session_state.get('att_log', []))
        
        # [박사님 현재 구조 맞춤형]
        # 만약 단일 results_log를 공유하신다면, 각 항목의 '영역' 정보를 구분해야 합니다.
        # 현재는 각 어드민이 호출될 때 세션이 유지되므로 다음과 같이 정리하십시오.
        
        # 각 어드민에서 점수 산출 완료 시 st.session_state.domain_score_지남력 = 85.0 과 같이
        # 영역별 합산 결과를 미리 세션에 저장하는 방식이 가장 안전합니다.
        
        aggregated_data["지남력"] = st.session_state.get('final_score_orientation', 0.0)
        aggregated_data["기억력"] = st.session_state.get('final_score_memory', 0.0)
        aggregated_data["주의력"] = st.session_state.get('final_score_attention', 0.0)
        aggregated_data["집행기능"] = st.session_state.get('final_score_executive', 0.0)
        aggregated_data["사회적 인지"] = st.session_state.get('final_score_social', 0.0)

    return aggregated_data