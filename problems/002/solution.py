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

# 1. -126336
print(math.floor(df.loc[df["profit"] < 0, "profit"].mean()))

#2. 152852810
df2 = df.dropna(subset=["discount_rate"])
print(df2.info())
df2["actual"] = df2["sales"] * (1 - df2["discount_rate"])
print(df2.head())
store_sum = df2.groupby("store_id")["actual"].sum()
print(store_sum)
print(math.ceil(store_sum.max()))

# 3. 201.6
low_temp_5 = df.sort_values(by="temperature", ascending=True).head(5)
print(round(low_temp_5["visitors"].mean(), 1))