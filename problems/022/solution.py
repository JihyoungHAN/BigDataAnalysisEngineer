# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/students.csv")

# 사용자 코딩

from scipy import stats

print(df.info())
print(df.head())
print(df.isnull().sum())

#1. 0.761
df_pearson = df.drop(columns=["student_id"])
pearson_tab = df_pearson.corr(method="pearson")
print(pearson_tab)
score_tab = pearson_tab["score"].drop("score")
print(score_tab)
score_tab_abs = score_tab.abs()
print(score_tab_abs.idxmax())
print(f"{score_tab["study_hours"]:.3f}")

#2. -0.344 0.000 기각
ps_personr = stats.pearsonr(df["phone_hours"], df["score"])
print(ps_personr)
ps_stat = ps_personr.statistic
ps_pvalue = ps_personr.pvalue 
print(f"{ps_stat:.3f}", f"{ps_pvalue:.3f}")
if ps_pvalue < 0.05: 
    print("기각")
else: 
    print("채택")

#3. 0.108 0.075 채택
ss_spear = stats.spearmanr(df["sleep_hours"], df["score"], alternative="greater")
print(ss_spear)
ss_stat = ss_spear.statistic
ss_pvalue = ss_spear.pvalue
print(f"{ss_stat:.3f}", f"{ss_pvalue:.3f}")
if ss_pvalue < 0: 
    print("기각")
else: 
    print("채택")