# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/survey.csv")

# 사용자 코딩

print(df.info())
print(df.head())
print(df.isnull().sum())

#1. 중복행 제거
dub_count = df.duplicated().sum()
print(df.duplicated())
print(dub_count)
df_filtered = df.drop_duplicates()
df_filtered.info()

#2. 같은 응답자의 제출 시각이 가장 늦은 응답만 남기기
df_same_res = df_filtered.sort_values(by="submitted_at", ascending=True)
print(df_same_res.head())
df_same_res = df_same_res.drop_duplicates(subset="respondent_id", keep="last")
df_same_res.info()

#3. 
df_app = df_same_res[(df_same_res["channel"] == "앱")]
df_app.info()
df_app_mean = df_app["satisfaction"].mean()
print(f"{df_app_mean:.3f}")