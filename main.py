"""시스템 모니터링 메인 스크립트"""

import psutil
import time
import sys
from datetime import datetime
from colorama import init, Fore, Style
import config

# colorama 초기화
init(autoreset=True)


class SystemMonitor:
    """시스템 리소스 모니터링 클래스"""

    def __init__(self):
        self.thresholds = config.THRESHOLDS
        self.alert_enabled = config.ALERT_ENABLED

    def get_cpu_info(self):
        """CPU 정보 조회"""
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count(logical=False)
        cpu_count_logical = psutil.cpu_count(logical=True)
        cpu_freq = psutil.cpu_freq()

        return {
            'percent': cpu_percent,
            'physical_cores': cpu_count,
            'logical_cores': cpu_count_logical,
            'frequency': cpu_freq.current if cpu_freq else 0
        }

    def get_memory_info(self):
        """메모리 정보 조회"""
        memory = psutil.virtual_memory()

        return {
            'total': memory.total,
            'available': memory.available,
            'used': memory.used,
            'percent': memory.percent
        }

    def get_disk_info(self):
        """디스크 정보 조회"""
        disk = psutil.disk_usage('/')

        return {
            'total': disk.total,
            'used': disk.used,
            'free': disk.free,
            'percent': disk.percent
        }

    def get_top_processes(self, count=5):
        """CPU 사용률 상위 프로세스 조회"""
        processes = []

        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                processes.append(proc.info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

        # CPU 사용률 기준 정렬
        processes.sort(key=lambda x: x['cpu_percent'] or 0, reverse=True)
        return processes[:count]

    def format_bytes(self, bytes_value):
        """바이트를 읽기 쉬운 형식으로 변환"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if bytes_value < 1024.0:
                return f"{bytes_value:.2f} {unit}"
            bytes_value /= 1024.0
        return f"{bytes_value:.2f} PB"

    def check_threshold(self, value, threshold, name):
        """임계값 초과 여부 확인 및 알림"""
        if value > threshold:
            if self.alert_enabled:
                print(f"{Fore.RED}⚠️  경고: {name}이(가) 임계값을 초과했습니다! ({value:.1f}% > {threshold}%){Style.RESET_ALL}")
            return True
        return False

    def display_info(self):
        """시스템 정보 화면 출력"""
        # 화면 초기화 (Windows)
        if sys.platform == 'win32':
            import os
            os.system('cls')
        else:
            print('\033[2J\033[H')

        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.CYAN}시스템 모니터 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")

        # CPU 정보
        cpu_info = self.get_cpu_info()
        cpu_color = Fore.RED if cpu_info['percent'] > self.thresholds['cpu_percent'] else Fore.GREEN
        print(f"{Fore.YELLOW}[CPU 정보]")
        print(f"  사용률: {cpu_color}{cpu_info['percent']:.1f}%{Style.RESET_ALL}")
        print(f"  물리 코어: {cpu_info['physical_cores']}개")
        print(f"  논리 코어: {cpu_info['logical_cores']}개")
        print(f"  주파수: {cpu_info['frequency']:.0f} MHz\n")

        self.check_threshold(cpu_info['percent'], self.thresholds['cpu_percent'], 'CPU 사용률')

        # 메모리 정보
        mem_info = self.get_memory_info()
        mem_color = Fore.RED if mem_info['percent'] > self.thresholds['memory_percent'] else Fore.GREEN
        print(f"{Fore.YELLOW}[메모리 정보]")
        print(f"  사용률: {mem_color}{mem_info['percent']:.1f}%{Style.RESET_ALL}")
        print(f"  전체: {self.format_bytes(mem_info['total'])}")
        print(f"  사용: {self.format_bytes(mem_info['used'])}")
        print(f"  사용 가능: {self.format_bytes(mem_info['available'])}\n")

        self.check_threshold(mem_info['percent'], self.thresholds['memory_percent'], '메모리 사용률')

        # 디스크 정보
        disk_info = self.get_disk_info()
        disk_color = Fore.RED if disk_info['percent'] > self.thresholds['disk_percent'] else Fore.GREEN
        print(f"{Fore.YELLOW}[디스크 정보]")
        print(f"  사용률: {disk_color}{disk_info['percent']:.1f}%{Style.RESET_ALL}")
        print(f"  전체: {self.format_bytes(disk_info['total'])}")
        print(f"  사용: {self.format_bytes(disk_info['used'])}")
        print(f"  여유: {self.format_bytes(disk_info['free'])}\n")

        self.check_threshold(disk_info['percent'], self.thresholds['disk_percent'], '디스크 사용률')

        # 상위 프로세스
        if config.SHOW_PROCESSES:
            print(f"{Fore.YELLOW}[CPU 사용률 상위 프로세스]")
            processes = self.get_top_processes(config.TOP_PROCESS_COUNT)
            print(f"  {'PID':<8} {'프로세스명':<30} {'CPU %':<8} {'메모리 %':<10}")
            print(f"  {'-'*70}")
            for proc in processes:
                cpu = proc['cpu_percent'] or 0
                mem = proc['memory_percent'] or 0
                print(f"  {proc['pid']:<8} {proc['name'][:28]:<30} {cpu:<8.1f} {mem:<10.1f}")

        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.CYAN}모니터링 간격: {config.MONITOR_INTERVAL}초 | 종료: Ctrl+C")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")

    def run(self):
        """모니터링 실행"""
        print(f"{Fore.GREEN}시스템 모니터링을 시작합니다...{Style.RESET_ALL}")
        time.sleep(1)

        try:
            while True:
                self.display_info()
                time.sleep(config.MONITOR_INTERVAL)
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}모니터링을 종료합니다.{Style.RESET_ALL}")
            sys.exit(0)


if __name__ == "__main__":
    monitor = SystemMonitor()
    monitor.run()
