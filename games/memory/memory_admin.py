import streamlit as st
import importlib

# [수정 1] ENCODING(단순 암기) 배점 완전 제거. 
# 나머지 영역의 합이 정확히 100점(10+30+30+30)이 되므로 채점 체계의 정합성이 완벽히 유지됩니다.
SCORING_DB = {
    "FIGURE_INTERFERENCE": {"total_q": 3, "weight": 10},
    "NUM_BACKWARD": {"total_q": 1, "weight": 30}, 
    "STORY_RECALL": {"total_q": 2, "weight": 30},
    "DELAYED_RECALL": {"total_q": 3, "weight": 30}
}

def start_memory():
    ui_container = st.empty() 
    with ui_container.container():
        # [수정 2] 파이프라인에서 ENCODING 단계를 삭제하고 도형 간섭부터 시작하도록 조정
        steps = ["FIGURE_INTERFERENCE", "NUM_BACKWARD", "STORY_RECALL", "DELAYED_RECALL"]
        
        if 'mem_step' not in st.session_state:
            st.session_state.mem_step = steps[0]
            st.session_state.results_log = []
            st.session_state.figure_count = 0 
            st.session_state.figure_raw_sum = 0 

        if st.session_state.mem_step == "COMPLETED": 
            return True

        # [수정 3] 삭제된 mem_encoding 매핑 제거
        module_map = {
            "FIGURE_INTERFERENCE": "games.memory.mem_figure",
            "NUM_BACKWARD": "games.memory.mem_num_backward", 
            "STORY_RECALL": "games.memory.mem_story",
            "DELAYED_RECALL": "games.memory.mem_recall"
        }
        
        module = importlib.import_module(module_map[st.session_state.mem_step])
        result = module.play()
        
        if result:
            raw_score = result.get('score', 0)
            if st.session_state.mem_step == "FIGURE_INTERFERENCE":
                st.session_state.figure_raw_sum += raw_score
                st.session_state.figure_count += 1
                if st.session_state.figure_count < 3: 
                    st.rerun()
                else:
                    db = SCORING_DB["FIGURE_INTERFERENCE"]
                    final_score = st.session_state.figure_raw_sum * (db['weight'] / db['total_q'])
                    st.session_state.results_log.append({'단계': 'FIGURE_INTERFERENCE', '원점수': st.session_state.figure_raw_sum, '환산점수': round(final_score, 2)})
                    
                    idx = steps.index(st.session_state.mem_step)
                    if idx + 1 >= len(steps): 
                        st.session_state.final_score_memory = sum(log.get('환산점수', 0) for log in st.session_state.results_log)
                        st.session_state.mem_step = "COMPLETED"
                    else: 
                        st.session_state.mem_step = steps[idx + 1]
                    st.rerun()
            else:
                db = SCORING_DB[st.session_state.mem_step]
                final_score = raw_score * (db['weight'] / db['total_q']) if db['total_q'] > 0 else 0
                st.session_state.results_log.append({'단계': st.session_state.mem_step, '원점수': raw_score, '환산점수': round(final_score, 2)})
                
                idx = steps.index(st.session_state.mem_step)
                if idx + 1 >= len(steps): 
                    st.session_state.final_score_memory = sum(log.get('환산점수', 0) for log in st.session_state.results_log)
                    st.session_state.mem_step = "COMPLETED"
                else: 
                    st.session_state.mem_step = steps[idx + 1]
                st.rerun()
                
    return False