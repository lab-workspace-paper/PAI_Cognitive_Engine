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

# --- [4] 화면 라우팅 ---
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

    def load_user_data():
        input_val = st.session_state.user_id_input.strip()
        if input_val:
            data = get_profile(input_val)
            st.session_state.loaded_profile = data if data else {}
            st.toast(f"{input_val} 님의 이전 기록을 확인 중입니다...")
        else:
            st.session_state.loaded_profile = {}

    user_id_input = st.text_input(
        "사용자 성함/ID", 
        key="user_id_input", 
        on_change=load_user_data,
        placeholder="이름 입력 후 엔터를 치면 기존 기록을 가져옵니다."
    )
    
    loaded_data = st.session_state.get("loaded_profile", {})

    with st.form("profile_form"):
        country_opts = ["한국", "일본", "미국", "기타"]
        region_opts = ["서울", "경기", "인천", "광주", "부산", "제주도"]
        gender_opts = ["남성", "여성", "기타"]
        edu_opts = ["중졸 이하", "고졸", "학사", "석/박사"]
        
        # [핵심 수정] 데이터가 없으면 None을 할당하여 Placeholder(흐릿한 예시)가 표출되도록 유도
        c_idx = country_opts.index(loaded_data.get("country")) if loaded_data.get("country") in country_opts else None
        r_idx = region_opts.index(loaded_data.get("region")) if loaded_data.get("region") in region_opts else None
        g_idx = gender_opts.index(loaded_data.get("gender")) if loaded_data.get("gender") in gender_opts else None
        e_idx = edu_opts.index(loaded_data.get("education")) if loaded_data.get("education") in edu_opts else None
        b_year = loaded_data.get("birth_year", None)

        # [핵심 수정] placeholder 속성을 추가하여 입력 전 가이드 제공
        country = st.selectbox("거주 국가", country_opts, index=c_idx, placeholder="예) 한국")
        region = st.selectbox("거주 지역", region_opts, index=r_idx, placeholder="예) 서울")
        gender = st.selectbox("성별", gender_opts, index=g_idx, placeholder="예) 남성 또는 여성")
        birth_year = st.number_input("출생 연도", min_value=1900, max_value=2026, value=int(b_year) if b_year else None, placeholder="예) 1960")
        education = st.selectbox("최종 학력", edu_opts, index=e_idx, placeholder="예) 학사")
        
        # [영구 보존 로직]
        if st.form_submit_button("프로필 저장 및 다음 단계"):
            if not user_id_input:
                st.error("사용자 성함을 먼저 입력해 주세요.")
            elif country is None or region is None or gender is None or birth_year is None or education is None:
                st.warning("모든 인구사회학적 정보를 선택 및 입력해 주세요.")
            else:
                new_profile = {
                    "country": country,
                    "region": region,
                    "gender": gender,
                    "birth_year": birth_year,
                    "education": education
                }
                # 박사님의 서버 구조에 맞춘 영구 보존용 경로 (data/profiles/)
                profile_path = os.path.join("data", "profiles", f"{user_id_input}.json")
                os.makedirs(os.path.dirname(profile_path), exist_ok=True)
                with open(profile_path, "w", encoding="utf-8") as f:
                    json.dump(new_profile, f, ensure_ascii=False)
                
                st.session_state.user_id = user_id_input
                st.session_state.page = "ENVIRONMENT"
                st.rerun()

elif st.session_state.page == "ENVIRONMENT":
    st.header("📍 검사 환경 설정")
    
    st.markdown("""
        <div style='background-color:#000033; padding:20px; border-radius:15px; border:3px solid #D4AF37; margin-bottom:20px; text-align:center;'>
            <p style='color:#FFFFFF; font-size:1.1rem; font-weight:800; margin-bottom:10px;'>
                ⚠️ 이 설정은 <span style='color:#D4AF37;'>지남력(현재 위치 인지) 검사</span>의 정답 기준이 됩니다!
            </p>
            <p style='color:#FFFFFF; font-size:0.95rem; margin:0;'>
                정확한 평가를 위해 현재 계신 장소와 층수를 확실히 선택해 주세요.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    with st.form("env_form"):
        # [휘발성 로직] JSON에 기록하지 않고 세션에만 임시 보존
        env_location = st.selectbox("현재 장소", ["우리집", "병원", "복지관", "공원", "기타"])
        env_floor = st.number_input("현재 층수 (층)", min_value=1, value=1)
        
        if st.form_submit_button("환경 설정 완료 및 검사 시작"):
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