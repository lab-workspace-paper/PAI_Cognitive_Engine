import streamlit as st
import sys
import os
import json
import time
from profile.profile_manager import save_profile, get_profile
from games.orientation import orient_admin
from games.memory import memory_admin
from games.attention import attention_admin
from games.executive import executive_admin
from games.social_cognition import social_admin
from games.report import report_view

# 시스템 경로 설정
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# --- [1] 경로 및 이미지 처리 ---
BASE_ANIM_DIR = "Animations"
LOGO_PATH = os.path.join(BASE_ANIM_DIR, "logo-removebg-preview.png")
CHARACTER_PATH = os.path.join(BASE_ANIM_DIR, "assistant_character.png")

# --- [2] UI 기본 설정 ---
st.set_page_config(page_title="PAI 인지 케어 엔진", layout="centered")

st.markdown("""
    <style>
        .block-container { padding-top: 2rem; }
    </style>
""", unsafe_allow_html=True)

# --- [3] 메인 로직 ---
if 'page' not in st.session_state:
    st.session_state.page = "INTRO"

# --- [4] 메인 로직 ---
if st.session_state.page == "INTRO":
    if os.path.exists(LOGO_PATH): st.image(LOGO_PATH, width=50)
    st.title("PAI 인지 케어")
    if os.path.exists(CHARACTER_PATH): st.image(CHARACTER_PATH, width=200)
    st.subheader("반갑습니다! 당신의 인지 건강 가이더 네이비입니다.")
    if st.button("🚀 검사 시작하기"):
        st.session_state.page = "PROFILE"
        st.rerun()

elif st.session_state.page == "PROFILE":
    st.header("사용자 프로필 설정")

    # [수정 포인트] 엔터 키 입력 시 데이터를 즉시 로드하기 위한 콜백 함수
    def load_user_data():
        input_val = st.session_state.user_id_input.strip()
        if input_val:
            # 기존 데이터를 세션에 로드
            data = get_profile(input_val)
            st.session_state.loaded_profile = data if data else {}
            st.toast(f"{input_val} 님의 이전 기록을 확인 중입니다...")
        else:
            st.session_state.loaded_profile = {}

    # [수정 포인트] 텍스트 입력창을 폼 외부로 배치하여 엔터 키 트리거 활성화
    user_id_input = st.text_input(
        "사용자 성함/ID", 
        key="user_id_input", 
        on_change=load_user_data,
        placeholder="이름 입력 후 엔터를 치면 기존 기록을 가져옵니다."
    )
    
    # 로드된 데이터 혹은 빈 데이터 설정
    loaded_data = st.session_state.get("loaded_profile", {})

    # 아래 입력창들은 기존과 동일하게 st.form 유지 (최종 마감을 위해)
    with st.form("profile_form"):
        country_opts = ["한국", "일본", "미국", "기타"]
        region_opts = ["서울", "경기", "인천", "광주", "부산", "제주도"]
        gender_opts = ["남성", "여성", "기타"]
        edu_opts = ["중졸 이하", "고졸", "학사", "석/박사"]
        
        # 로드된 데이터가 있으면 해당 인덱스를, 없으면 기본값(0)을 선택
        c_idx = country_opts.index(loaded_data.get("country")) if loaded_data.get("country") in country_opts else 0
        r_idx = region_opts.index(loaded_data.get("region")) if loaded_data.get("region") in region_opts else 0
        g_idx = gender_opts.index(loaded_data.get("gender")) if loaded_data.get("gender") in gender_opts else 0
        e_idx = edu_opts.index(loaded_data.get("education")) if loaded_data.get("education") in edu_opts else 0
        b_year = loaded_data.get("birth_year", 1980)

        country = st.selectbox("거주 국가", country_opts, index=c_idx)
        region = st.selectbox("거주 지역", region_opts, index=r_idx)
        gender = st.selectbox("성별", gender_opts, index=g_idx)
        birth_year = st.number_input("출생 연도", min_value=1900, max_value=2026, value=int(b_year))
        education = st.selectbox("최종 학력", edu_opts, index=e_idx)
        
        st.markdown("---")
        st.markdown("### 📍 현재 검사 환경 설정")
        st.markdown('<p style="color:#FFFFFF; font-weight:700;">🎙️ 지금 계신 곳을 선택해 주세요!</p>', unsafe_allow_html=True)
        
        env_location = st.selectbox("현재 장소", ["우리집", "병원", "복지관", "공원", "기타"])
        env_floor = st.number_input("현재 층수 (층)", min_value=1, value=1)
        
        if st.form_submit_button("확인 완료"):
            if not user_id_input:
                st.error("사용자 성함을 먼저 입력해 주세요.")
            else:
                new_profile = {
                    "country": country,
                    "region": region,
                    "gender": gender,
                    "birth_year": birth_year,
                    "education": education
                }
                # 영구 데이터 저장 로직 (기존 유지)
                profile_path = os.path.join("data", "logs", user_id_input, "user_profile.json")
                os.makedirs(os.path.dirname(profile_path), exist_ok=True)
                with open(profile_path, "w", encoding="utf-8") as f:
                    json.dump(new_profile, f, ensure_ascii=False)
                
                st.session_state.user_id = user_id_input
                st.session_state.env_settings = {"location": env_location, "floor": env_floor}
                st.session_state.page = "GAME"
                st.rerun()

elif st.session_state.page == "GAME":
    if 'domain_step' not in st.session_state: st.session_state.domain_step = "ORIENTATION"
    
    if st.session_state.domain_step == "ORIENTATION":
        if orient_admin.start_orientation(): st.session_state.domain_step = "MEMORY"; st.rerun() 
    elif st.session_state.domain_step == "MEMORY":
        if memory_admin.start_memory(): st.session_state.domain_step = "ATTENTION"; st.rerun()
    elif st.session_state.domain_step == "ATTENTION":
        if attention_admin.start_attention(): st.session_state.domain_step = "EXECUTIVE"; st.rerun()
    elif st.session_state.domain_step == "EXECUTIVE":
        if executive_admin.start_executive(): st.session_state.domain_step = "SOCIAL"; st.rerun()
    elif st.session_state.domain_step == "SOCIAL":
        if social_admin.start_social():
            st.session_state.page = "REPORT"
            st.session_state.csv_ready = True
            st.rerun()

elif st.session_state.page == "REPORT":
    report_view.show_report()