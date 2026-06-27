import pandas as pd
from sklearn.linear_model import LinearRegression

# Load the dataset
data = pd.read_csv("house_data.csv")

# Select input and output columns
X = data[["Rooms", "Size"]]
y = data["Price"]

# Create the model
model = LinearRegression()

# Train the model
model.fit(X, y)

print("Model trained successfully!")

# Predict house price
rooms = int(input("Enter number of rooms: "))
size = int(input("Enter house size (sq ft): "))

prediction = model.predict([[rooms, size]])

print("\nEstimated House Price: ₹", round(prediction[0]))