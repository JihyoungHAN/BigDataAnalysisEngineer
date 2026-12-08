# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/loan.csv")

# 사용자 코딩

import numpy as np 
import statsmodels.formula.api as smf 

print(df.info())
print(df.head())
print(df.isnull().sum())

#1. 
model = smf.logit("default ~ income + debt_ratio + age + credit_score", data=df).fit()
print(round(model.params["credit_score"], 4))

#2. 
odds_ratio = np.exp(model.params["debt_ratio"])
print(round(odds_ratio, 3))

#3. 
pvalue = model.pvalues["age"]
print(round(pvalue, 3))
if pvalue < 0.05:
    print("기각")
else:
    print("채택")

