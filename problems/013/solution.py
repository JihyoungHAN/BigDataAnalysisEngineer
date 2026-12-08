# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score
from sklearn.ensemble import RandomForestClassifier

train = pd.read_csv("data/train.csv")
test = pd.read_csv("data/test.csv")

# 사용자 코딩

print(train.info())
print(train.isnull().sum())
print(train["churn"].value_counts())

# 1. 데이터 분리
x = train.drop(columns=["cust_id", "churn"])
y = train["churn"]
x_test = test.drop(columns=["cust_id"])
y_test_id = test["cust_id"]

#2. 결측치 채우기
x["age"] = x["age"].fillna(x["age"].median())
x_test["age"] = x_test["age"].fillna(x_test["age"].median())

#3. 범주형을 숫자로 변환
## 범주형 = gender, contract, internet, 
train_len = len(x)
print(train_len)
x_all = pd.concat([x, x_test], axis=0, ignore_index=True) 
x_all = pd.get_dummies(x_all)
print(x_all.head())
x_train_encoded = x_all.iloc[:train_len].copy()
x_test_encoded = x_all.iloc[train_len:].copy()

#4. 검증 데이터
x_train, x_valid, y_train, y_valid = train_test_split(
    x_train_encoded, y, test_size=0.2, random_state=42
)
print(x_train.info(), x_valid.info())
print(x_train.head(), y_train.head())

#5. 모델 학습 
model = RandomForestClassifier(
    random_state=0
).fit(x_train, y_train)
pred_valid = model.predict_proba(x_valid)[:, 1]
print(roc_auc_score(y_valid, pred_valid))

#6. 확률 예측 
y_pred = model.predict_proba(x_test_encoded)[:, 1]
# print(y_pred)

#7. 제출파일 생성 
pd.DataFrame({"cust_id": y_test_id, "pred": y_pred}).to_csv("result.csv", index=False)
result = pd.read_csv("result.csv")
print(result.head())
print(result.info())


# 답안 제출 참고
# 아래 코드는 예시이며 수험자가 작성한 코드로 변경 필요
# pd.DataFrame({'cust_id': test['cust_id'], 'pred': pred}).to_csv('result.csv', index=False)
