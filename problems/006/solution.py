# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/training_scores.csv")

# 사용자 코딩

print(df.head())
print(df.info())
print(df.isnull().sum())

from scipy import stats

# 1) 2.67
df_group_1=df.groupby("method")["score"].mean() # 방식별 score 평균
print(df_group_1)
print(round(df_group_1.iloc[0] - df_group_1.iloc[1], 2)) 

#2) 1.726
df_a = df[df.method == "A"]["score"]
df_b = df[df.method == "B"]["score"]

t_value, p_value= stats.ttest_ind(df_a, df_b, equal_var=True)
print(round(t_value, 3))

# 3) 0.086, 채택
print(round(p_value, 3))
