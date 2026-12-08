# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/cup_volume.csv")

# 사용자 코딩

from scipy import stats

print(df.head())
print(df.info())
print(df.isnull().sum())

#1. 356.84 5.86
x_mean = df["volume_ml"].mean()
x_dev = df["volume_ml"].std()
print(round(x_mean, 2), round(x_dev, 2))

#2. 0.969 0.268 만족
check = stats.shapiro(df["volume_ml"])
print(check)
c_stat = check.statistic
c_pvalue = check.pvalue 
print(round(c_stat, 3), round(c_pvalue, 3))
if c_pvalue < 0.05: 
    print("불만족")
else:
    print("만족")

#3. 2.104 0.041 기각
one_ttest = stats.ttest_1samp(df["volume_ml"], popmean=355)
print(one_ttest)
one_stat = one_ttest.statistic
one_pvalue = one_ttest.pvalue
print(round(one_stat, 3), round(one_pvalue, 3))
if one_pvalue <= 0.05: 
    print("기각")
else: 
    print("채택")