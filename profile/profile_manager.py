import json
import os

# 데이터 저장 경로: data/logs/{user_id}/ 에 프로필도 함께 저장하여 데이터 결합 용이성 확보
BASE_DIR = "data"

def save_profile(user_id, profile_data):
    """
    사용자별 로그 폴더에 프로필을 개별 저장하여 통합 관리 수행
    """
    # 1. 사용자별 전용 디렉토리 확보
    user_dir = os.path.join(BASE_DIR, "logs", user_id)
    os.makedirs(user_dir, exist_ok=True)
    
    # 2. 프로필 파일 저장 (분석 시 해당 폴더만 로드하면 모든 데이터 수집 가능)
    profile_file = os.path.join(user_dir, "user_profile.json")
    
    with open(profile_file, "w", encoding="utf-8") as f:
        json.dump(profile_data, f, indent=4, ensure_ascii=False)

def get_profile(user_id):
    """
    해당 사용자의 로그 폴더에서 프로필 정보를 로드
    """
    profile_file = os.path.join(BASE_DIR, "logs", user_id, "user_profile.json")
    if not os.path.exists(profile_file):
        return None
        
    with open(profile_file, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return None