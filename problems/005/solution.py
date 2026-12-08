# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/student_scores.csv")

# 사용자 코딩

# print(df.head())
# print(df.info())
# print(df.isnull().sum())

import math

#1. 70
df1 = df.sort_values(by="math", ascending=True).copy() # math 오름차순 정렬
# print(df1.head())
tenth = df1["math"].iloc[9] # 하위 10번째 값 추출
# print(tenth)
df1["math"] = df1["math"].clip(lower=tenth) # 10번째 작은 값 대체
# print(df1.head())
print(math.ceil(df1["math"].mean()))

#2. 74
eng_avg = df.groupby("class")["english"].mean() # 반별 영어 평균
# print(eng_avg)
print(math.floor(eng_avg.sort_values(ascending=False).iloc[1]))

#3. 82.8
df3 = df.copy()
df3["study_hours"] = df["study_hours"].fillna(df["study_hours"].median()) # 결측치를 중앙값 대체
# print(df3.info())
df3 = df3.sort_values(by="study_hours", ascending=False).head(50) # 많은 순 정렬 후 상위 50명 뽑기
print(round(df3["science"].mean(), 1))
