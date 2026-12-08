# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/products.csv")

# 사용자 코딩

from sklearn.preprocessing import StandardScaler

print(df.info())
print(df.head())
print(df.isnull().sum())

def volume(df): 
    w, d, h = df.split("x")
    return int(w) * int(d) * int(h)

df["volume"] = df["size"].apply(volume)
print(df.head())

df["volume_stand"] = StandardScaler().fit_transform(df[["volume"]])
print(df.head())

print(len(df[df["volume_stand"] >= 1.5]))
