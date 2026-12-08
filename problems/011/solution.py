# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/app_users.csv")

# 사용자 코딩

from scipy import stats

print(df.head())
# print(df.info())
# print(df.isnull().sum())

#1. 0.172 0.267
not_sta_tab = pd.crosstab(df["notification"], df["status"])
print(not_sta_tab)
on_out = not_sta_tab.loc["ON"]["이탈"]
off_out = not_sta_tab.loc["OFF"]["이탈"]
on_entire = len(df[df.notification == "ON"])
off_entire = len(df[df.notification == "OFF"])
on_out_rate = on_out/on_entire
off_out_rate = off_out/off_entire
print(on_out, off_out, on_entire, off_entire)
print(round(on_out_rate, 3), round(off_out_rate, 3))

#2. 6.606 0.01 기각
chi_res = stats.chi2_contingency(not_sta_tab, correction=False)
print(chi_res)
chi_stats = chi_res.statistic 
chi_pvalue = chi_res.pvalue 
print(round(chi_stats, 3), round(chi_pvalue, 3))
if chi_pvalue < 0.05:
    print("기각")
else: 
    print("채택")

#3. 5.217 0.157 채택
ch_res = df.value_counts("channel")
print(ch_res)
result_df = ch_res.reset_index()
print(result_df)
result_df.columns = ["channel", '관측빈도']
prod_dict = {
    '검색': 0.40, 
    'SNS': 0.30, 
    '추천': 0.20, 
    '기타': 0.10
}
result_df['기대확률'] = result_df['channel'].map(prod_dict)
result_df['기대빈도'] = result_df['관측빈도'].sum() * result_df['기대확률']
print(result_df)
chi2_res = stats.chisquare(result_df["관측빈도"], f_exp=result_df["기대빈도"])
print(chi2_res)
chi2_stats = chi2_res.statistic
chi2_pvalue = chi2_res.pvalue 
print(round(chi2_stats, 3), round(chi2_pvalue, 3))
if chi2_pvalue < 0.05: 
    print("기각")
else: 
    print("채택")
