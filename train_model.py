
import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

data = pd.read_csv("dataset.csv")

X = data[["YearsExperience"]]
y = data["Salary"]

model = LinearRegression()
model.fit(X, y)

pickle.dump(model, open("model.pkl","wb"))

print("Model trained and saved as model.pkl")
