import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load dataset
df = pd.read_csv("data/loan.csv")
X = df[["income", "loan_amount", "credit_score"]]
y = df["approved"]

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# Save model
with open("models/model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved!")
