import os
import pandas as pd
import xgboost as xgb
from sklearn.preprocessing import LabelEncoder

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "base_security_data.csv")
MODEL_PATH = os.path.join(BASE_DIR, "model_xgb.json")

df = pd.read_csv(DATA_PATH)

X = df.drop("label", axis=1)
y = LabelEncoder().fit_transform(df["label"])

model = xgb.XGBClassifier(
    objective="multi:softprob",   #  MUST be softprob
    num_class=4,
    n_estimators=300,
    max_depth=6,
    learning_rate=0.1,
    eval_metric="mlogloss"
)

model.fit(X, y)
model.save_model(MODEL_PATH)

print(" Model trained with multi:softprob")

