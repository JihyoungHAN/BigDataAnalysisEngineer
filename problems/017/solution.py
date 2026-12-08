# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/store_sales.csv")

# 사용자 코딩

print(df.info())
print(df.head())
print(df.isnull().sum())

ptab = pd.pivot_table(
    df,
    index="store",
    columns="category", 
    values="amount", 
    aggfunc="sum",
    fill_value=0
)
print(ptab)
ptab_fillterd = ptab["가전"] > ptab["의류"]
print(ptab_fillterd.sum())
