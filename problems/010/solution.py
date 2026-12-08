# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/fertilizer_yield.csv")

# 사용자 코딩

from scipy import stats

# print(df.head())
# print(df.info())
# print(df.isnull().sum())

NEW = "신형 비료"
OLD = "기존 비료"

#1. 7.83 3.86
yield_std = df.groupby("treatment")["yield_kg"].std()
new_yield = yield_std.loc[NEW]
old_yield = yield_std.loc[OLD]
print(round(new_yield, 2), round(old_yield, 2))

#2. 29.758 0.0 불만족
new = df[df.treatment == NEW]["yield_kg"]
old = df[df.treatment == OLD]["yield_kg"]
print(new, old)
levene_res = stats.levene(new, old)
print(levene_res)
lev_stat = levene_res.statistic
lev_pvalue = levene_res.pvalue
print(round(lev_stat, 3), round(lev_pvalue, 3))
if lev_pvalue < 0.05: 
    print("불만족")
else: 
    print("만족")


#3. 2.81 2.358 0.021 기각
print(round(new.mean() - old.mean(), 2))
ttest_res = stats.ttest_ind(new, old, equal_var=False)
print(ttest_res)
ttest_stat = ttest_res.statistic 
ttest_pvalue = ttest_res.pvalue 
print(round(ttest_stat, 3), round(ttest_pvalue, 3))
if ttest_pvalue < 0.05:
    print("기각")
else: 
    print("채택")