# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/parcels.csv")

print(df.info())
print(df.head())
print(df.isnull().sum())

df_ordered = df.sort_values(by="delivery_cost", ascending=False)
print(df_ordered)
df_12 = df_ordered["delivery_cost"].iloc[11]
print(df_12)
df_ordered["delivery_cost"] = df_ordered["delivery_cost"].clip(upper=df_12)
# print(df_ordered)
delivery_mean = df_ordered["delivery_cost"].mean()
print(round(delivery_mean, 2))