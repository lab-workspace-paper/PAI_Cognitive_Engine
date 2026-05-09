import streamlit as st
from logger import record_performance
from games.social_cognition import soc_emotion, soc_situation

def start_social():
    ui_container = st.empty() 
    with ui_container.container():
        # 1. 완료 상태 확인
        if st.session_state.get('soc_step') == "COMPLETED": 
            return True
        
        # 2. 초기화 (감정 추론부터 시작)
        if 'soc_step' not in st.session_state:
            st.session_state.soc_step = "EMOTION"
            st.session_state.results_log = [] # 8개 문항의 개별 환산 점수를 기록할 로그

        # 3. 하위 지능형 모듈 실행
        result = soc_emotion.play() if st.session_state.soc_step == "EMOTION" else soc_situation.play()

        # 4. 실시간 가중치 수신 및 동적 채점 처리 (데이터 사일로 제거)
        if result and "score_weight" in result:
            q_id = result.get("q_id", "unknown")
            score_weight = result["score_weight"]
            
            # 하위 모듈이 판별한 가중치(1.0, 0.5, 0.2, 0.0)를 즉시 100점 만점으로 환산
            converted_score = score_weight * 100 
            
            st.session_state.results_log.append({
                'q_id': q_id,
                '환산점수': converted_score
            })
            st.rerun()

        # 5. 단계 전환 및 최종 성과 지표 산출
        if result and "sub_game" in result:
            if st.session_state.soc_step == "EMOTION":
                st.session_state.soc_step = "SITUATION"
                st.rerun()
            else:
                # [최종 산출] 총 8개 문항의 환산 점수 누적 합을 8.0으로 나누어 평균(100점 만점) 도출
                if st.session_state.results_log:
                    total_avg = sum(log.get('환산점수', 0) for log in st.session_state.results_log) / 8.0
                else:
                    total_avg = 0
                
                # [★핵심 연동★] 리포트 시스템(report_view.py)이 수집할 수 있도록 전역 변수에 명시적 할당
                st.session_state.final_score_social = total_avg
                
                # 로거 기록
                record_performance(st.session_state.user_id, "SOCIAL", {"환산점수": total_avg})
                
                st.session_state.soc_step = "COMPLETED"
                return True 
                
    return False