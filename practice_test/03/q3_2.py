# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/cafe_sales.csv")

# 사용자 코딩

from scipy import stats

print(df.info())
print(df.head())
print(df.isnull().sum())

#1. 
df_filtered = df.drop(columns=["day_id"])
m = df_filtered.corr(method="pearson")
ptab = m["sales"].drop("sales")
print(ptab)
ptab_abs = ptab.abs()
ptab_max = ptab.abs().idxmax()
print(ptab_max)
print(f"{ptab[ptab_max]:.3f}")

#2. 
rst_pear = stats.pearsonr(df["avg_price"], df["sales"], alternative="less")
print(rst_pear)
rst_stat = rst_pear.statistic
rst_pvalue = rst_pear.pvalue
print(f"{rst_stat:.3f}", f"{rst_pvalue:.3f}")
if rst_pvalue < 0.05: 
    print("기각")
else: 
    print("채택")

#3. 
rst_spear = stats.spearmanr(df["promo_count"], df["sales"])
print(rst_spear)
spear_stat = rst_spear.statistic
spear_pvalue = rst_spear.pvalue
print(f"{spear_stat:.3f}", f"{spear_pvalue:.3f}")
if spear_pvalue < 0.05: 
    print("기각")
else: 
    print("채택")