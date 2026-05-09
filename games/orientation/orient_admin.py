import streamlit as st
import time
import importlib
from logger import record_performance

SCORING_DB = {
    "YEAR_CHECK": {"total_q": 1, "weight": 25}, "SEASON_CHECK": {"total_q": 1, "weight": 15},
    "TIME_CHECK": {"total_q": 1, "weight": 15}, "PLACE_CHECK": {"total_q": 1, "weight": 10},
    "FLOOR_CHECK": {"total_q": 1, "weight": 10}, "DAY_CHECK": {"total_q": 1, "weight": 25}
}

def start_orientation():
    ui_container = st.empty() 
    with ui_container.container():
        steps = ["YEAR_CHECK", "SEASON_CHECK", "TIME_CHECK", "PLACE_CHECK", "FLOOR_CHECK", "DAY_CHECK"]
        if 'orient_step' not in st.session_state:
            st.session_state.orient_step = steps[0]
            st.session_state.results_log = []
            st.session_state.quiz_start_time = time.time()

        if st.session_state.orient_step == "COMPLETED": return True

        module_map = {
            "YEAR_CHECK": "games.orientation.year_quiz", "SEASON_CHECK": "games.orientation.season_quiz",
            "TIME_CHECK": "games.orientation.time_quiz", "PLACE_CHECK": "games.orientation.place_quiz",
            "FLOOR_CHECK": "games.orientation.floor_quiz", "DAY_CHECK": "games.orientation.day_quiz"
        }
        current_quiz = importlib.import_module(module_map[st.session_state.orient_step])
        env_info = st.session_state.get('env_settings', {"location": "병원", "floor": 1})
        
        try:
            result = current_quiz.play(env_info=env_info) if st.session_state.orient_step in ["PLACE_CHECK", "FLOOR_CHECK"] else current_quiz.play()
        except TypeError: result = current_quiz.play()
        
        if result:
            raw_score = result.get('score', 0)
            if raw_score == 0 and result.get('is_correct', False): raw_score = 1
            db = SCORING_DB[st.session_state.orient_step]
            final_score = raw_score * (db['weight'] / db['total_q'])
            log_data = {'단계': st.session_state.orient_step, '원점수': raw_score, '환산점수': round(final_score, 2)}
            record_performance(st.session_state.user_id, st.session_state.orient_step, log_data)
            st.session_state.results_log.append(log_data)
            idx = steps.index(st.session_state.orient_step)
            if idx + 1 >= len(steps):
                st.session_state.final_score_orientation = sum(log.get('환산점수', 0) for log in st.session_state.results_log)
                st.session_state.orient_step = "COMPLETED"
            else: st.session_state.orient_step = steps[idx + 1]
            st.rerun()
    return False