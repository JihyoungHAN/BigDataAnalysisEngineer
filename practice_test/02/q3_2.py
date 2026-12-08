# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/checkout.csv")

from statsmodels.formula.api import logit
import numpy as np

print(df.info())
print(df.head())
print(df.isnull().sum())

model = logit("purchase ~ visits + coupon + basket_value + membership_months", data=df).fit()
print(round(model.params["basket_value"], 4))
oz_ratio_coupon = np.exp(model.params["coupon"])
print(round(oz_ratio_coupon, 3))
membership_pvalue = model.pvalues["membership_months"]
print(round(membership_pvalue, 3))
if membership_pvalue < 0.05: 
    print("기각")
else:
    print("채택")