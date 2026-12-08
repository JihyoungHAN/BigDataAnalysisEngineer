# 출력을 원할 경우 print() 함수 활용
# 예시) print(df.head())

# getcwd(), chdir() 등 작업 폴더 설정 불필요
# 파일 경로 상 내부 드라이브 경로(C: 등) 접근 불가

import pandas as pd

train = pd.read_csv("data/train.csv")
test = pd.read_csv("data/test.csv")

# 사용자 코딩

# 답안 제출 참고
# 아래 코드는 예시이며 수험자가 작성한 코드로 변경 필요
# pd.DataFrame({'ID': test['ID'], 'pred': pred}).to_csv('result.csv', index=False)

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score

print(train.info())
print(train.isnull().sum())

#1. 데이터 분리
x = train.drop(columns=["ID", "subscribe"])
y = train["subscribe"]
x_test = test.drop(columns=["ID"])
y_test_id = test["ID"]

x.info()

#2. 결측치 채우기
x_age_med = x["age"].median()
x_job_mod = x["job"].mode()[0]
x_balance_med = x["balance"].median()
x["age"] = x["age"].fillna(x_age_med)
x_test["age"] = x_test["age"].fillna(x_age_med)
x["job"] = x["job"].fillna(x_job_mod)
x_test["job"] = x_test["job"].fillna(x_job_mod)
x["balance"] = x["balance"].fillna(x_balance_med)
x_test["balance"] = x_test["balance"].fillna(x_balance_med)

x.info()
x_test.info()

#3. 원 핫 인코딩
x_len = len(x)
x_all = pd.concat([x, x_test], axis=0, ignore_index=True)
x_all = pd.get_dummies(x_all)
print(x_all.head())
x_encoded = x_all.iloc[:x_len].copy()
x_test_encoded = x_all.iloc[x_len:].copy()

#4. 검증용 데이터
x_train, x_valid, y_train, y_valid = train_test_split(
    x_encoded, y, test_size=0.2, random_state=42
)

#5. 모델 학습 
model_valid = RandomForestClassifier(
    random_state=0
).fit(x_train, y_train)
pred_valid = model_valid.predict(x_valid)
print(f1_score(y_valid, pred_valid, average="macro"))

model = RandomForestClassifier(
    random_state=0
).fit(x_encoded, y)
pred = model.predict(x_test_encoded)

#6. 결과 저장
pd.DataFrame({"ID": y_test_id, "pred": pred}).to_csv("result.csv", index=False)
result = pd.read_csv("result.csv")
print(result.head())

