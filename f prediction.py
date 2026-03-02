from sklearn.linear_model import LinearRegression
import numpy as np

months = np.array([1,2,3,4,5]).reshape(-1,1)
sales = np.array([100,150,200,250,300])

model = LinearRegression()
model.fit(months, sales)

future = np.array([[6]])
print("Predicted Sales:", model.predict(future))