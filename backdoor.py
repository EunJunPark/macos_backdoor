import os
import sys
import time
import urllib.request

def main():
    print("--- FAKE BACKDOOR INITIATED ---")
    
    # 1. 시스템 정보 수집 흉내
    user = os.getenv("USER")
    print(f"Target Acquired: {user}")
    
    # 2. 외부 C2 연결 시뮬레이션
    try:
        url = "https://httpbin.org/get?status=infected"
        print(f"Connecting to C2: {url}")
        with urllib.request.urlopen(url) as response:
            print("C2 Response Code:", response.getcode())
    except Exception as e:
        print("Network Error:", e)

    # 3. 자식 프로세스 실행 (Native API Trigger)
    # 계산기를 실행하여 실행 여부 증명
    print("Executing payload...")
    os.system("open -a Calculator.app")

if __name__ == "__main__":
    main()
