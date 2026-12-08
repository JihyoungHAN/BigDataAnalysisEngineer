# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/diet_program.csv")

# 사용자 코딩

import scipy

print(df.head())
print(df.info())
print(df.isnull().sum())

#1. -0.71
df1 = df.copy()
df1["weight_diff"] = df1["weight_after"] - df1["weight_before"]
print(df1.head())
print(round(df1["weight_diff"].mean(), 2))

#2. -1.859 0.068
diff_ttest = scipy.stats.ttest_rel(df1["weight_after"], df1["weight_before"])
print(diff_ttest)
stat = diff_ttest.statistic
pvalue = diff_ttest.pvalue
print(round(stat, 3), round(pvalue, 3))

#3. 0.034 기각
diff_loss_ttest = scipy.stats.ttest_rel(df1["weight_after"], df1["weight_before"], alternative="less")
print(diff_loss_ttest)
print(pvalue/2)
one_stat = diff_loss_ttest.statistic
one_pvalue = diff_loss_ttest.pvalue 
print(round(one_pvalue, 3))
if one_pvalue < 0.05: 
    print("기각")
else: 
    print("채택")