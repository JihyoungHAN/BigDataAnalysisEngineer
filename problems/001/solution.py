# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/delivery_orders.csv")

# 사용자 코딩
# print(df.head())
# print(df.info())
# print(df.isnull().sum())

# 1. 27
print(
    len(df[(df.region=='마포구')&(df.delivery_time>=40.0)])
)

#2. 23400
# print(df['order_amount'].median()) # = 22100.0
df['order_amount'] = df['order_amount'].fillna(df['order_amount'].median())
print(int(df['order_amount'].mean())) 

#3. 41.58
mean = df.groupby('category')['delivery_time'].mean()
print(round(mean.max(), 2))
