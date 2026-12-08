# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/students.csv")

# 사용자 코딩

print(df.info())
print(df.head())
print(df.isnull().sum())

df_filled = df.copy()
df_filled["math"] = df["math"].fillna(df["math"].mean())
df_filled["english"] = df["english"].fillna(df["english"].mean())

df_filled.info()

df_filled["total_mean"] = (df_filled["math"] + df_filled["english"] + df_filled["science"])/3
df_filled.info()

total_min = df_filled["total_mean"].min()
total_max = df_filled["total_mean"].max()
df_filled["min-max"] = (df_filled["total_mean"] - total_min) / (total_max - total_min)
print(df_filled.head())

count = len(df_filled[(df_filled["min-max"] >= 0.8)])
print(count)