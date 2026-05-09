import json
import os
import datetime

# 데이터 저장 경로: data/logs/{user_id}/ 에 도메인별로 저장
BASE_LOG_DIR = "data"

def record_performance(user_id, domain, metrics):
    """
    각 게임 모듈(Admin)이 수행 직후 호출하여 데이터를 기록하는 표준 허브
    
    Args:
        user_id (str): 사용자의 고유 ID (st.session_state.user_id 참조)
        domain (str): 단계명 (예: 'YEAR_CHECK', 'ORIENTATION_FINAL' 등)
        metrics (dict): 수집할 상세 지표 (예: {'is_correct': True, 'response_time': 5.5, 'total_score': 85})
    """
    # 1. 로그 디렉토리 확인 및 생성 (data/logs/{user_id}/)
    log_dir = os.path.join(BASE_LOG_DIR, "logs", str(user_id))
    os.makedirs(log_dir, exist_ok=True)
    
    # 2. 로그 파일 경로 (단계별로 파일 분리 저장 - 관리의 용이성)
    # domain 변수는 각 Admin 모듈에서 보낸 단계명임
    log_file = os.path.join(log_dir, f"{domain}_log.json")
    
    # 3. 저장할 데이터 구조화 (타임스탬프와 지표 통합)
    entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "metrics": metrics
    }
    
    # 4. JSON 파일 읽기 및 데이터 업데이트
    logs = []
    if os.path.exists(log_file):
        try:
            with open(log_file, "r", encoding="utf-8") as f:
                logs = json.load(f)
        except (json.JSONDecodeError, IOError):
            logs = []
    
    # 5. 데이터 추가 및 저장
    logs.append(entry)
    
    try:
        with open(log_file, "w", encoding="utf-8") as f:
            json.dump(logs, f, indent=4, ensure_ascii=False)
    except IOError as e:
        # 파일 저장 실패 시 로그 기록 (시스템 안정성)
        print(f"로그 저장 실패: {e}")