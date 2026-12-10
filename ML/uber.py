#Link for Dataset:https://www.kaggle.com/datasets/yasserh/uber-fares-dataset
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Load dataset
data = pd.read_csv("uber.csv")

# Display first five records
print("Dataset:")
print(data.head())

# Remove missing values
data = data.dropna()

# Convert pickup datetime
data['pickup_datetime'] = pd.to_datetime(
    data['pickup_datetime']
)

# Extract date and time features
data['hour'] = data['pickup_datetime'].dt.hour
data['day'] = data['pickup_datetime'].dt.day
data['month'] = data['pickup_datetime'].dt.month

# Calculate distance using latitude and longitude
def calculate_distance(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(
        np.radians, [lat1, lon1, lat2, lon2]
    )

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (np.sin(dlat / 2) ** 2 +
         np.cos(lat1) * np.cos(lat2) *
         np.sin(dlon / 2) ** 2)

    return 6371 * 2 * np.arcsin(np.sqrt(a))

data['distance'] = calculate_distance(
    data['pickup_latitude'],
    data['pickup_longitude'],
    data['dropoff_latitude'],
    data['dropoff_longitude']
)

# Select input and output features
X = data[[
    'distance',
    'passenger_count',
    'hour',
    'day',
    'month'
]]

y = data['fare_amount']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict fares
y_pred = model.predict(X_test)

# Evaluate model
print("\nModel Evaluation:")
print("Mean Squared Error:",
      mean_squared_error(y_test, y_pred))

print("R2 Score:", r2_score(y_test, y_pred))

# Predict fare for a new ride
new_ride = pd.DataFrame([{
    'distance': 10.5,
    'passenger_count': 2,
    'hour': 14,
    'day': 10,
    'month': 12
}])

predicted_fare = model.predict(new_ride)

print("\nNew Ride Details:")
print("Distance: 10.5 km")
print("Passenger Count: 2")
print("Pickup Hour: 2 PM")
print("Predicted Uber Fare: $",
      round(predicted_fare[0], 2))
