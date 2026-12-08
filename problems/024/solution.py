# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/monthly_sales.csv")
members = pd.read_csv("data/members.csv")

# 사용자 코딩

print(df.info())
print(df.head())
print(df.isnull().sum())

#1. 4520000

df_sorted = df.sort_values(["store", "month"])
# print(df_sorted)
df_sorted["diff"] = df_sorted.groupby("store")["sales"].diff()
# print(df_sorted)

max_diff = df_sorted["diff"].max()
print(max_diff)

#2. 34.356
print(members.info())
print(members.head())
print(members.isnull().sum())

members_under20 = members[members["age"] < 20]
members_20 = members[(members["age"] >= 20) & (members["age"] < 30)]
members_30 = members[(members["age"] >= 30) & (members["age"] < 40)]
members_40 = members[(members["age"] >= 40) & (members["age"] < 50)]
members_up50 = members[(members["age"] >= 50)]

m_under20 = members_under20["monthly_spend"].mean()
m_20 = members_20["monthly_spend"].mean()
m_30 = members_30["monthly_spend"].mean()
m_40 = members_40["monthly_spend"].mean()
m_up50 = members_up50["monthly_spend"].mean()
m_list = [m_under20, m_20, m_30, m_40, m_up50]
print(f"{max(m_list):.3f}")

#3. 30.5
ch_mem = members["channel"].value_counts(normalize=True)
print(ch_mem)
second = ch_mem.iloc[1]
print(f"{second*100:.1f}")