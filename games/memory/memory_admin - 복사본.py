import streamlit as st
import time
import importlib

# [가중치 설정] 100점 정규화 DB
SCORING_DB = {
    "ENCODING": {"total_q": 1, "weight": 0},
    "FIGURE_INTERFERENCE": {"total_q": 3, "weight": 10},
    "NUM_BACKWARD": {"total_q": 1, "weight": 30},
    "STORY_RECALL": {"total_q": 2, "weight": 30},
    "DELAYED_RECALL": {"total_q": 3, "weight": 30}
}

def start_memory():
    steps = ["ENCODING", "FIGURE_INTERFERENCE", "NUM_BACKWARD", "STORY_RECALL", "DELAYED_RECALL"]
    
    if 'mem_step' not in st.session_state:
        st.session_state.mem_step = steps[0]
        st.session_state.results_log = []
        st.session_state.figure_count = 0 
        st.session_state.figure_raw_sum = 0 # 누적 합산용 변수

    if st.session_state.mem_step == "COMPLETED":
        return True

    module_map = {
        "ENCODING": "games.memory.mem_encoding",
        "FIGURE_INTERFERENCE": "games.memory.mem_figure",
        "NUM_BACKWARD": "games.memory.mem_num_backward",
        "STORY_RECALL": "games.memory.mem_story",
        "DELAYED_RECALL": "games.memory.mem_recall"
    }
    module = importlib.import_module(module_map[st.session_state.mem_step])
    result = module.play()

    if result:
        raw_score = result.get('score', 0)
        
        # [FIGURE 누적 로직]
        if st.session_state.mem_step == "FIGURE_INTERFERENCE":
            st.session_state.figure_raw_sum += raw_score
            st.session_state.figure_count += 1
            
            if st.session_state.figure_count < 3:
                st.rerun()
            else:
                # 3회 종료 시점에만 한 번 기록
                db = SCORING_DB["FIGURE_INTERFERENCE"]
                final_score = st.session_state.figure_raw_sum * (db['weight'] / db['total_q'])
                st.session_state.results_log.append({
                    '단계': 'FIGURE_INTERFERENCE', '원점수': st.session_state.figure_raw_sum, '환산점수': round(final_score, 2)
                })
                del st.session_state.figure_count, st.session_state.figure_raw_sum
                
                # [수정] 마지막 단계라면 점수 저장 및 이동
                idx = steps.index(st.session_state.mem_step)
                if idx + 1 >= len(steps):
                    st.session_state.final_score_memory = sum(log.get('환산점수', 0) for log in st.session_state.results_log)
                    st.session_state.mem_step = "COMPLETED"
                else:
                    st.session_state.mem_step = steps[idx + 1]
                st.rerun()
        
        # [일반 단계 로직]
        else:
            db = SCORING_DB[st.session_state.mem_step]
            final_score = raw_score * (db['weight'] / db['total_q']) if db['total_q'] > 0 else 0
            st.session_state.results_log.append({
                '단계': st.session_state.mem_step, '원점수': raw_score, '환산점수': round(final_score, 2)
            })
            
            idx = steps.index(st.session_state.mem_step)
            if idx + 1 >= len(steps):
                # [수정] 기억력 전용 키(final_score_memory)에 저장
                st.session_state.final_score_memory = sum(log.get('환산점수', 0) for log in st.session_state.results_log)
                st.session_state.mem_step = "COMPLETED"
            else:
                st.session_state.mem_step = steps[idx + 1]
            st.rerun()
            
    return False