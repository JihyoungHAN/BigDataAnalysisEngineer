# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

wait = pd.read_csv("data/wait_times.csv")
bp = pd.read_csv("data/blood_pressure.csv")

# 사용자 코딩

