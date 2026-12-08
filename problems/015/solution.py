# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/apt_rent.csv")

# 사용자 코딩

from statsmodels.formula.api import ols

print(df.info())
print(df.head())
print(df.isnull().sum())

#1. 0.798
corr_metrix = df.corr(method='pearson')
# print(corr_metrix)
corr_rent = corr_metrix['rent'].drop('rent')
print(corr_rent)
corr_rent = corr_rent.abs()
print(corr_rent)
most_big = corr_rent.max()
top = corr_rent.idxmax()
print(top, f"{corr_rent[top]:.3f}")
print(round(most_big, 3))

#2. 0.622 0.811
model = ols("rent ~ area + floor + building_age + dist_subway", data=df).fit()
# print(model.summary())
series_area = model.params["area"]
rsquared = model.rsquared
print(round(series_area, 3), round(rsquared, 3))

#3. 0.027 기각
pvalue_building = model.pvalues["building_age"]
print(round(pvalue_building, 3))
if pvalue_building < 0.05: 
    print("기각")
else: 
    print("채택")