# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/employees.csv")

# 사용자 코딩

print(df.info())
print(df.head())
print(df.isnull().sum())

dict_percent = { 
    "S" : 20,
    "A" : 10, 
    "B" : 5, 
    "C" : 0
}

df["percent"] = df["eval_grade"].map(dict_percent)
print(df.head())
df["base"] = df["base_salary"] * df["percent"] / 100
print(df.head()) 

def calc(row):
    bonus = row["base"] 
    if (row["overtime_hours"] >= 20) & (row["eval_grade"] != "C"): 
        bonus = bonus + 50
    return bonus

df["bonus"] = df.apply(calc, axis=1)
print(df.head())

def year_calc(df):
    code, year, num = df.split("-")
    return int(year)

df["year"] = df["emp_code"].apply(year_calc)
print(df.head())
df.info()
df_filtered = df[(df["year"] >= 2020)]
df_filtered.info()
print(f"{df_filtered["bonus"].mean():.2f}")