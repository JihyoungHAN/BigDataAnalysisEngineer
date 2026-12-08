# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

purchases = pd.read_csv("data/purchases.csv")
members = pd.read_csv("data/members.csv")

print(purchases.info())
print(purchases.head())
print(members.info())
print(members.head())

df = pd.merge(purchases, members, on="member_id" )
print(df.info())
print(df.head())

df["order_date"] = pd.to_datetime(df["order_date"])
df["order_month"] = df["order_date"].dt.month
df["order_dayofweek"] =df["order_date"].dt.dayofweek
print(df.head())
df_filtered = df[(df["order_month"] >= 7) & (df["order_dayofweek"] >= 5)]
df_filtered.info()
print(df_filtered.head())
df_filtered["amount"] = df_filtered["quantity"] * df_filtered["unit_price"]
print(df_filtered.head())
tier_group = df_filtered.groupby("tier")["amount"].sum()
print(tier_group)
print(tier_group.max())