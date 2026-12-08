# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/bike_rentals.csv")

# 사용자 코딩

print(df.info())
print(df.head())
print(df.isnull().sum())

ptab = pd.pivot_table(
    df,
    index="station",
    columns="time_slot",
    values="fee",
    aggfunc="sum",
    fill_value=0
)
print(ptab)
difftab = ptab["퇴근"] - ptab["출근"]
print(difftab.max())