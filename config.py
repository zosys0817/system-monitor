"""시스템 모니터링 설정 파일"""

# 모니터링 간격 (초)
MONITOR_INTERVAL = 5

# 알림 임계값 설정
THRESHOLDS = {
    'cpu_percent': 80.0,      # CPU 사용률 (%)
    'memory_percent': 85.0,   # 메모리 사용률 (%)
    'disk_percent': 90.0,     # 디스크 사용률 (%)
}

# 로그 설정
LOG_ENABLED = True
LOG_FILE = 'system_monitor.log'
LOG_LEVEL = 'INFO'

# 디스플레이 설정
SHOW_PROCESSES = True      # 상위 프로세스 표시 여부
TOP_PROCESS_COUNT = 5      # 표시할 프로세스 개수

# 알림 설정
ALERT_ENABLED = True       # 임계값 초과 시 알림 활성화
ALERT_SOUND = False        # 소리 알림 (Windows만 지원)
