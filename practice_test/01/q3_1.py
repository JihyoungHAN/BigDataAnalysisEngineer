# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/battery.csv")

# 사용자 코딩

from scipy import stats

print(df.info())
print(df.head())
print(df.isnull().sum())

#1. 
df_maker = df.groupby("maker")["hours"].mean()
print(df_maker)
hour_a = df_maker.iloc[0]
hour_b = df_maker.iloc[1]
print(round(hour_a - hour_b, 2))

#2.
df_a = df[df.maker == "A"]
df_b = df[df.maker == "B"]
print(df_a.head())
print(df_b.head())
print(df_a["hours"])
print(df_b["hours"])
lev_rls = stats.levene(df_a["hours"], df_b["hours"])
lev_pvalue = lev_rls.pvalue
print(round(lev_pvalue, 3))
if lev_pvalue < 0.05:
    print("불만족")
else: 
    print("만족")

#3. 
ind_rls = stats.ttest_ind(df_a["hours"], df_b["hours"], equal_var=False)
ind_stat = ind_rls.statistic
ind_pvalue = ind_rls.pvalue
print(round(ind_stat, 3), round(ind_pvalue, 3))
if ind_pvalue < 0.05:
    print("기각")
else: 
    print("채택")