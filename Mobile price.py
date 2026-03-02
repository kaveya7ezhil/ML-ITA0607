import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

data = {
    "RAM": [4,6,8,12,16,8,4,12],
    "Storage": [64,128,128,256,512,256,64,512],
    "Battery": [4000,4500,5000,6000,7000,5000,4200,6500],
    "Camera": [12,16,48,64,108,48,12,64],
    "Price": [15000,20000,25000,40000,60000,30000,17000,45000]
}

df = pd.DataFrame(data)

X = df.drop("Price", axis=1)
y = df["Price"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Actual Prices:", y_test.values)
print("Predicted Prices:", predictions)
print("Mean Absolute Error:", mean_absolute_error(y_test, predictions))

new_mobile = [[8, 256, 5000, 48]]
predicted_price = model.predict(new_mobile)

print("Predicted Price for New Mobile:", predicted_price[0])