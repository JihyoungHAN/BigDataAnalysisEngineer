# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

orders = pd.read_csv("data/orders.csv")
customers = pd.read_csv("data/customers.csv")

# 사용자 코딩

print(orders.info())
print(orders.head())
print(customers.info())
print(customers.head())

df = pd.merge(orders, customers, on="customer_id")
print(df.info())
print(df.head())
print(df.isnull().sum())

df["order_date"] = pd.to_datetime(df["order_date"])
df["order_month"] = df["order_date"].dt.month
print(df.head())

df_filter = df[df["order_month"] <= 6]
df_filter.info()
grade_sum = df_filter.groupby("grade")["amount"].sum()
print(grade_sum.max())