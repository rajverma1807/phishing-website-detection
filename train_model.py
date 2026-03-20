import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

data = {
    "url_length":  [20, 80, 50, 100, 40, 25, 95, 60, 35, 110, 22, 88, 45, 70, 30, 120, 55, 42, 98, 18],
    "https":       [ 1,  0,  1,   0,  1,  1,  0,  1,  1,   0,  1,  0,  1,  0,  1,   0,  0,  1,  0,  1],
    "at_symbol":   [ 0,  1,  0,   1,  0,  0,  1,  0,  0,   1,  0,  1,  0,  0,  0,   1,  1,  0,  1,  0],
    "dash":        [ 0,  1,  0,   1,  0,  0,  1,  0,  0,   1,  0,  1,  0,  1,  0,   1,  1,  0,  1,  0],
    "dots":        [ 2,  4,  2,   5,  1,  2,  4,  2,  1,   5,  1,  4,  2,  3,  1,   5,  3,  2,  4,  1],
    "digits":      [ 0,  3,  1,   4,  0,  0,  5,  1,  0,   6,  0,  4,  1,  2,  0,   7,  3,  0,  5,  0],
    "suspicious":  [ 0,  1,  0,   1,  0,  0,  1,  0,  0,   1,  0,  1,  0,  1,  0,   1,  1,  0,  1,  0],
    "long_url":    [ 0,  1,  0,   1,  0,  0,  1,  0,  0,   1,  0,  1,  0,  0,  0,   1,  1,  0,  1,  0],
    "label":       [ 0,  1,  0,   1,  0,  0,  1,  0,  0,   1,  0,  1,  0,  1,  0,   1,  1,  0,  1,  0],
}

df = pd.DataFrame(data)
X = df.drop("label", axis=1)
y = df["label"]

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

joblib.dump(model, "phishing_model.pkl")
print("Model retrained and saved")
