# System Monitor

시스템 리소스를 실시간으로 모니터링하는 Python 자동화 프로젝트입니다.

## 기능

- CPU 사용률 모니터링
- 메모리 사용량 모니터링
- 디스크 사용량 모니터링
- 프로세스 정보 확인
- 임계값 초과 시 알림

## 설치 방법

```bash
# 저장소 클론
git clone https://github.com/zosys0817/system-monitor.git
cd system-monitor

# 가상환경 생성 (선택사항)
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# 의존성 설치
pip install -r requirements.txt
```

## 사용 방법

```bash
python main.py
```

## 설정

`config.py` 파일에서 모니터링 설정을 변경할 수 있습니다:
- 모니터링 간격
- 알림 임계값
- 로그 설정

## 요구사항

- Python 3.7 이상
- Windows/Linux/Mac OS 지원

## 라이선스

MIT License
