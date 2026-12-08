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

#1. 94
df1 = df.copy() 
df1["checkin_date"] = pd.to_datetime(df1["checkin_date"])
df1["checkin_month"] = df1["checkin_date"].dt.month
print(df1.value_counts("checkin_month").max())

#2. 265141
df2 = df.copy()
df2= df2[df2["room_type"].str.contains("오션뷰")]
print(len(df2))
replace_df2 = df2.sort_values(by="price", ascending=False)
tenth = replace_df2.iloc[9, 7]
replace_df2["price"] = replace_df2["price"].clip(upper=tenth)
print(round(replace_df2["price"].mean()))

#3. 4.09
df3 = df.copy()
df3["review_score"] = df3["review_score"].fillna(df3["review_score"].mean())
df3["lead_time"] = (pd.to_datetime(df3["checkin_date"]) - pd.to_datetime(df3["booking_date"])).dt.days
print(round(df3[df3.lead_time >=30]["review_score"].mean(), 2))