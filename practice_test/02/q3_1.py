# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/packing_time.csv")

from scipy import stats

print(df.info())
print(df.head())
print(df.isnull().sum())

df["diff"] = df["minutes_after"] - df["minutes_before"]
print(df.head())
print(round(df["diff"].mean(), 2))

shapr = stats.shapiro(df["diff"])
print(shapr)
shapr_pvalue = shapr.pvalue
print(round(shapr_pvalue, 3))
if shapr_pvalue < 0.05:
    print("불만족")
else: 
    print("만족")

rel_result = stats.ttest_rel(df["minutes_after"], df["minutes_before"], alternative="less")
print(rel_result)
rel_pvalue = rel_result.pvalue
rel_stat = rel_result.statistic
print(round(rel_stat, 3))
print(round(rel_pvalue, 3))
if rel_pvalue < 0.05: 
    print("기각")
else: 
    print("채택")