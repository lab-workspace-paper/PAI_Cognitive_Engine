import streamlit as st
import time
from datetime import datetime
import random

def play():
    st.markdown("""
    <style>
        .app-container { max-width: 450px; margin: 0 auto; }
        .recall-info {
            background-color: #000033;
            padding: 20px;
            border-radius: 15px;
            border: 3px solid #D4AF37;
            text-align: center;
            margin-bottom: 20px;
        }
        .recall-title { color: #FFFFFF !important; font-size: 1.3rem; font-weight: 900; margin: 0; line-height: 1.4; }
        .status-box {
            background-color: #F0F2F6;
            padding: 15px;
            border-radius: 10px;
            border: 2px solid #000033;
            text-align: center;
            color: #000033;
            font-size: 1.6rem;
            font-weight: 900;
            margin: 12px 0;
            box-shadow: 2px 2px 5px rgba(0,0,0,0.1);
        }
        div.stButton > button {
            background-color: #000033 !important;
            color: #FFFFFF !important;
            border: 2px solid #D4AF37 !important;
            border-radius: 12px;
            height: 75px !important; 
            font-size: 1.4rem !important;
            font-weight: 800 !important;
            margin-bottom: 8px !important;
            width: 100% !important;
        }
        div.stButton > button p, div.stButton > button span { color: #FFFFFF !important; }
        div.stButton > button:hover { background-color: #000055 !important; border: 3px solid #FFFFFF !important; }
    </style>
    """, unsafe_allow_html=True)

    if 'mem_pairs' not in st.session_state:
        st.session_state.mem_pairs = [("바다", "우산"), ("피아노", "사과"), ("시계", "호수")]
        st.session_state.mem_stage = "learning"
        st.session_state.mem_q_idx = 0
        st.session_state.mem_score = 0
        
        qs = []
        for cue, target in st.session_state.mem_pairs:
            distractors = ["기차", "연필", "포도", "책상", "테니스", "무궁화"]
            opts = [target] + random.sample(distractors, 3)
            random.shuffle(opts)
            qs.append({"cue": cue, "target": target, "options": opts})
        random.shuffle(qs)
        st.session_state.mem_qs = qs

    st.markdown('<div class="app-container">', unsafe_allow_html=True)
    st.markdown('<h3 style="margin-bottom:10px; font-size:1.5rem;">🧠 기억력 단계: 단어 쌍 연관 기억</h3>', unsafe_allow_html=True)

    if st.session_state.mem_stage == "learning":
        st.markdown('<div class="recall-info"><p class="recall-title">다음 단어 쌍을 주의 깊게 기억해 주십시오.</p></div>', unsafe_allow_html=True)
        
        for cue, target in st.session_state.mem_pairs:
            st.markdown(f'<div class="status-box">{cue} - {target}</div>', unsafe_allow_html=True)
            
        if st.button("학습 완료 (평가 시작)", use_container_width=True):
            st.session_state.mem_stage = "testing"
            st.rerun()

    elif st.session_state.mem_stage == "testing":
        if st.session_state.mem_q_idx >= len(st.session_state.mem_qs):
            result_data = {
                "domain": "memory", 
                "sub_game": "delayed_recall", 
                "score": st.session_state.mem_score,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            for k in ['mem_pairs', 'mem_stage', 'mem_q_idx', 'mem_score', 'mem_qs']:
                if k in st.session_state: del st.session_state[k]
            st.empty()
            return result_data

        q = st.session_state.mem_qs[st.session_state.mem_q_idx]
        st.markdown(f"""
            <div class="recall-info">
                <p style="color:#D4AF37; font-size:1.1rem; margin-bottom:5px;">문항: {st.session_state.mem_q_idx + 1} / 3</p>
                <p class="recall-title">"{q['cue']}"와(과) 짝지어졌던 단어는 무엇입니까?</p>
            </div>
        """, unsafe_allow_html=True)

        for i, opt in enumerate(q["options"]):
            if st.button(opt, key=f"mem_btn_{st.session_state.mem_q_idx}_{i}", use_container_width=True):
                if opt == q["target"]:
                    st.session_state.mem_score += 1
                    st.balloons()
                st.session_state.mem_q_idx += 1
                st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)
    return None