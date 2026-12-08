# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

df = pd.read_csv("data/hotel_bookings.csv")

# 사용자 코딩

# print(df.head())
# print(df.info())
# print(df.isnull().sum())

# 1. 94
df1 = df.copy()
df1["checkin_date"] = pd.to_datetime(df["checkin_date"])
# print(df1.info())
df1["checkin_month"] = df1["checkin_date"].dt.month
month_counts = df1["checkin_month"].value_counts()
print(month_counts.sort_values(ascending=False).iloc[0])

# 2. 265141
df2 = df[df["room_type"].str.contains("오션뷰")].copy()
# print(df2.head())
df2 = df2.sort_values(by="price", ascending=False)
# print(df2.head())
tenth = df2["price"].iloc[9]
# print(tenth)
df2["price"] = df2["price"].clip(upper=tenth)
# print(df2.head())
print(round(df2["price"].mean()))

# 3. 4.09
rs_mean = df["review_score"].mean()
df3 = df.copy()
df3["review_score"] = df3["review_score"].fillna(rs_mean)
# print(df3.info())
df3["checkin_date"] = pd.to_datetime(df3["checkin_date"])
df3["booking_date"] = pd.to_datetime(df3["booking_date"])
df3["lead_time"] = (df3["checkin_date"] - df3["booking_date"]).dt.days
# print(df3.head())
df3_result = df3[df3.lead_time >= 30 ]
print(round(df3_result["review_score"].mean(), 2))