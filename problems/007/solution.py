# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/payment_survey.csv")

# 사용자 코딩

import scipy
# print(df.head())
# print(df.info())
# print(df.isnull().sum())

#1. 34
ap_tab = pd.crosstab(df["age_group"], df["payment"])
print(ap_tab)
o_thirty_easy = ap_tab.loc['30대', '간편결제']
print(o_thirty_easy)

#2. 37.76
entire = len(df)
easy_sum = ap_tab["간편결제"].sum()
thirty_sum = ap_tab.loc["30대"].sum()
e_thirty_easy = round((easy_sum * thirty_sum) / entire, 2)
print(e_thirty_easy)

#3. 15.202 0.019 기각
x2 = scipy.stats.chi2_contingency(ap_tab)
print(x2)
stat = x2.statistic
pvalue = x2.pvalue
print(round(stat, 3), round(pvalue, 3))
if pvalue < 0.05: 
    print("기각")
else: 
    print("채택")