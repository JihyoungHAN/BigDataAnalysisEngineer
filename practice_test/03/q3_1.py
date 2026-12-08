# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/training_scores.csv")

# 사용자 코딩

from scipy import stats
from statsmodels.formula.api import ols
import statsmodels.api as sm

print(df.info())
print(df.head())
print(df.isnull().sum())

#1. 
group_online = df.loc[df["method"] == "온라인", "score"]
group_offline = df.loc[df["method"] == "오프라인", "score"]
group_mix = df.loc[df["method"] == "혼합", "score"]

lev_rst = stats.levene(group_online, group_offline, group_mix)
print(lev_rst)
lev_pvalue = lev_rst.pvalue
print(f"{lev_pvalue:.3f}")
if lev_pvalue < 0.05:
    print("불만족")
else: 
    print("만족")

#2. 
f_rst = stats.f_oneway(group_online, group_offline, group_mix)
print(f_rst)
f_stat = f_rst.statistic
f_pvalue = f_rst.pvalue
print(f"{f_stat:.3f}", f"{f_pvalue:.3f}")
if f_pvalue < 0.05: 
    print("기각")
else: 
    print("채택")

#3. 
model = ols("score ~ C(method) * C(session)", data=df).fit()
anova_tab = sm.stats.anova_lm(model, typ=2)
print(anova_tab)
rst = anova_tab.loc["C(session)"]
print(rst)
rst_stat = rst["F"]
rst_pvalue = rst["PR(>F)"]
print(f"{rst_stat:.3f}", f"{rst_pvalue:.3f}")
if rst_pvalue < 0.05: 
    print("기각")
else: 
    print("채택")