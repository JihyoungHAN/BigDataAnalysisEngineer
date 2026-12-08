# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/store_daily.csv")

# 사용자 코딩

# print(df.head())
# print(df.info())
# print(df.isnull().sum())

import math

#1. -126336
df1 = df[df.profit < 0].copy()
print(math.floor(df1["profit"].mean()))

#2. 152852810
df2 = df.dropna(subset="discount_rate").copy()
df2["real"] = df2["sales"] * (1 - df2["discount_rate"])
print(math.ceil(df2.groupby('store_id')["real"].sum().max()))

#3. 201.6
df3 = df.sort_values(by="temperature", ascending=True).head(5).copy()
print(round(df3["visitors"].mean(), 1)) 