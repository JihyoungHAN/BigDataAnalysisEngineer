# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/shop_orders.csv")

# 사용자 코딩
# print(df.head())
# print(df.info())
# print(df.isnull().sum())

import math

#1. 3274900
df1 = df.copy()
df1["day_of_week"] = pd.to_datetime(df1["order_date"]).dt.dayofweek
result_df1 = df1[(df1.day_of_week>=5) & (df1.category=='가전')].copy()
print(len(result_df1))
result_df1["revenue"] = result_df1["quantity"] * result_df1["unit_price"]
fifth = result_df1.sort_values(by="revenue", ascending=False).head(5)
print(fifth["revenue"].sum())

#2. 127200
df2 = df.copy()
df2["revenue"] = df2["quantity"] * df2["unit_price"]
result_df2 = df2.groupby("grade")["revenue"].agg(["mean", "count"])
result_df2 = result_df2[(result_df2["count"] >= 50)]
print(result_df2)
print(math.floor(result_df2["mean"].max()))

#3. 14052400
df3 = df[df.category == "식품"].copy()
df3 = df3.sort_values(by="quantity", ascending=False)
print(df3.head())
fifth = df3["quantity"].iloc[4]
print(fifth)
df3["quantity"] = df3["quantity"].clip(upper=fifth)
print(df3.head())
df3["revenue"] = df3["quantity"] * df3["unit_price"]
print(df3["revenue"].sum())


