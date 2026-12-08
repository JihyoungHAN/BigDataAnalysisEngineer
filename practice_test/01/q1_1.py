# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/employees.csv")

# 사용자 코딩
print(df.info())
print(df.head())
print(df.isnull().sum())

q1 = df["salary"].quantile(0.25)
q3 = df["salary"].quantile(0.75)
iqr = q3 - q1
print(q3, q1, iqr)
min_iqr = q1 - 1.5*iqr
max_iqr = q3 + 1.5*iqr
print(min_iqr, max_iqr)

min_total = len(df[df["salary"] < min_iqr])
max_total = len(df[df["salary"] > max_iqr])
print(min_total + max_total)