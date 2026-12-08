# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score

train = pd.read_csv("data/train.csv")
test = pd.read_csv("data/test.csv")

# 사용자 코딩

print(train.info())
print(train.isnull().sum())
print(train["response"].value_counts())

#1. 데이터 분리
x = train.drop(columns=["ID", "response"])
y = train["response"]
x_test = test.drop(columns=["ID"])
y_test_id = test["ID"]
x.info()

#2. 결측치 채우기
print(x["vehicle_damage"].mode())
x["vehicle_damage"] = x["vehicle_damage"].fillna(x["vehicle_damage"].mode()[0])
x["annual_premium"] = x["annual_premium"].fillna(x["annual_premium"].median())
x_test["vehicle_damage"] = x["vehicle_damage"].fillna(x["vehicle_damage"].mode()[0])
x_test["annual_premium"] = x["annual_premium"].fillna(x["annual_premium"].median())
x.info()

#3. 원 핫 인코딩
train_len = len(x)
x_all = pd.concat([x, x_test], axis=0, ignore_index=True)
x_all = pd.get_dummies(x_all)
print(x_all.head())
x_train_encoded = x_all.iloc[:train_len].copy()
x_test_encoded = x_all.iloc[train_len:].copy()

#4. 검증 데이터 
x_train, x_valid, y_train, y_valid = train_test_split(
    x_train_encoded, y, test_size=0.2, random_state=42
)

#5. 모델 학습
model_valid = RandomForestClassifier(
    random_state = 0
).fit(x_train, y_train)
pred_valid = model_valid.predict_proba(x_valid)[:, 1]
print(roc_auc_score(y_valid, pred_valid))

model = RandomForestClassifier(
    random_state = 0
).fit(x_train_encoded, y)

pred = model.predict_proba(x_test_encoded)[:, 1]
# print(pred)

#6. 결과 파일 생성 
pd.DataFrame({"ID": y_test_id, "pred": pred}).to_csv('result.csv', index=False)
result = pd.read_csv("result.csv")
result.info()
print(result.head())

# 답안 제출 참고
# 아래 코드는 예시이며 수험자가 작성한 코드로 변경 필요
# pd.DataFrame({'ID': test['ID'], 'pred': pred}).to_csv('result.csv', index=False)
