# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/typing_training.csv")

# 사용자 코딩

from scipy import stats

print(df.head())
print(df.info())
print(df.isnull().sum())

#1. 1.8 0.857 만족
df["wpm_diff"] = df["wpm_after"] - df["wpm_before"]
print(df.head())
diff_mean = df["wpm_diff"].mean()
print(round(diff_mean, 2))
shapiro_res = stats.shapiro(df["wpm_diff"])
print(shapiro_res)
shp_pvalue = shapiro_res.pvalue
print(round(shp_pvalue, 3))
if shp_pvalue < 0.05:
    print("불만족")
else: 
    print("만족")

#2. 2.197 0.033
rel_res = stats.ttest_rel(df["wpm_after"], df["wpm_before"])
print(rel_res)
rel_stats = rel_res.statistic 
rel_pvalue = rel_res.pvalue 
print(round(rel_stats, 3), round(rel_pvalue, 3))

#3. 0.016 기각
rel2_res = stats.ttest_rel(df["wpm_after"], df["wpm_before"], alternative="greater")
print(rel2_res)
rel2_pvalue = rel2_res.pvalue
print(round(rel2_pvalue, 3))
if rel2_pvalue < 0.05: 
    print("기각")
else: 
    print("채택")