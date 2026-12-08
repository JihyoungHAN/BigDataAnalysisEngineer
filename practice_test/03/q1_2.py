# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/orders.csv")

# 사용자 코딩

print(df.info())
print(df.head())
print(df.isnull().sum())

print(df.duplicated().sum())
df_filtered = df.drop_duplicates()
df_filtered.info()
df_sort = df_filtered.sort_values(by="order_time", ascending=True) # 오름차순, 가장 이른 주문이 가장 위
print(df_sort.head())
df_rst = df_sort.drop_duplicates(subset="member_id", keep="first")
df_rst.info()
rst_mean = df_rst["amount"].mean()
print(f"{rst_mean:.2f}")