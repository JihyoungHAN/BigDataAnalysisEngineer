# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/training_results.csv")

print(df.info())
print(df.head())
print(df.isnull().sum())

written_med = df["written"].median()
practical_med = df["practical"].median()
df["written"] = df["written"].fillna(written_med)
df["practical"] = df["practical"].fillna(practical_med)

print(df.isnull().sum())

df["mean"] = (df["written"] + df["practical"] + df["interview"])/3
print(df.head())
mean_min = df["mean"].min()
mean_max = df["mean"].max()
df["min-max"] = (df["mean"] - mean_min) / (mean_max - mean_min)
print(df.head())

df_filtered = df[(df["min-max"] >= 0.70) & (df["min-max"] < 0.85)]
print(len(df_filtered))