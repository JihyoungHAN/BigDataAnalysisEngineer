# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/harvest.csv")

# 사용자 코딩
from scipy import stats
from statsmodels.formula.api import ols
import statsmodels.api as sm

print(df.info())
print(df.head())
print(df.isnull().sum())

#1. 0.654 만족
group_a = df.loc[df["fertilizer"] == 'A', "harvest"]
group_b = df.loc[df["fertilizer"] == "B", "harvest"]
group_c = df.loc[df["fertilizer"] == "C", "harvest"]
group_d = df.loc[df["fertilizer"] == "D", "harvest"]
print(df.loc[df["fertilizer"]=="A"])
print(group_a)
print(group_b)

fh_lev = stats.levene(group_a, group_b, group_c, group_d)
print(fh_lev)
fh_pvalue = fh_lev.pvalue
print(f"{fh_pvalue:.3f}")
if fh_pvalue < 0.05: 
    print("불만족")
else: 
    print("만족")

#2. 3.845 0.011 기각
fh_one = stats.f_oneway(group_a, group_b, group_c, group_d)
print(fh_one)
fh_stat = fh_one.statistic
fh_pvalue = fh_one.pvalue
print(f"{fh_stat:.3f}")
print(f"{fh_pvalue:.3f}")
if fh_pvalue < 0.05: 
    print("기각")
else: 
    print("채택")

#3. 3.318 0.023 기각
model = ols("harvest ~ C(fertilizer) * C(field)", data=df).fit()
anova_table = sm.stats.anova_lm(model, typ=2)
print(anova_table)
rst = anova_table.loc["C(fertilizer):C(field)"]
rst_stat = rst["F"]
rst_pvalue = rst["PR(>F)"]
print(f"{rst_stat:.3f}", f"{rst_pvalue:.3f}")
if rst_pvalue < 0.05: 
    print("기각")
else: 
    print("채택")