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
from sklearn.metrics import accuracy_score

print(train.info())
print(train.head())

#1. 데이터 분리 
x = train.drop(columns=["ID", "plan"])
y = train["plan"]
x_test = test.drop(columns=["ID"])
y_test_id = test["ID"]
x.info()

#2. 결측치 채우기
income_med = x["income"].median()
class_mode = x["class_type"].mode()[0]
print(income_med, class_mode)
x["income"] = x["income"].fillna(income_med)
x_test["income"] = x_test["income"].fillna(income_med)
x["class_type"] = x["class_type"].fillna(class_mode)
x_test["class_type"] = x_test["class_type"].fillna(class_mode)
x.info()
x_test.info()

#3. 원-핫 인코딩 
x_len = len(x)
x_all = pd.concat([x, x_test], axis=0, ignore_index=True)
x_all = pd.get_dummies(x_all)
x_encoded = x_all.iloc[:x_len].copy()
x_test_encoded = x_all.iloc[x_len:].copy()

#4. 검증 데이터 분리 
x_train, x_valid, y_train, y_valid = train_test_split(
    x_encoded, y, test_size=0.2, random_state=42, stratify=y
)

#5. 학습 & 검증 
model_valid = RandomForestClassifier(
    random_state=0
).fit(x_train, y_train)
pred_valid = model_valid.predict(x_valid)
acc = accuracy_score(y_valid, pred_valid)
print("valid accuracy: ", acc)

model = RandomForestClassifier(
    random_state=0
).fit(x_encoded, y)
pred = model.predict(x_test_encoded)

#6. 결과 파일 생성
pd.DataFrame({"ID": y_test_id, "pred": pred}).to_csv("result.csv", index=False)
result = pd.read_csv("result.csv")
result.info()