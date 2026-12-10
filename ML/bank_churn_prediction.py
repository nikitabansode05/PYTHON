#Link for Dataset:https://www.kaggle.com/barelydedicated/bank-customer-churn-modeling
# Step 1: Import libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# Step 2: Load dataset

data = pd.read_csv("Churn_Modelling.csv")

print("Dataset:")
print(data.head())

# Step 3: Remove unnecessary columns

data = data.drop([
    'RowNumber',
    'CustomerId',
    'Surname'
], axis=1)

# Step 4: Encode categorical columns

le = LabelEncoder()

data['Gender'] = le.fit_transform(data['Gender'])

data = pd.get_dummies(
    data,
    columns=['Geography'],
    dtype=int
)

# Step 5: Separate input and target

X = data.drop('Exited', axis=1)
y = data['Exited']

# Step 6: Split dataset

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Step 7: Feature scaling

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Step 8: Build Artificial Neural Network

model = Sequential()

# Input and hidden layers

model.add(Dense(
    16,
    input_dim=X_train.shape[1],
    activation='relu'
))

model.add(Dense(8, activation='relu'))

# Output layer

model.add(Dense(1, activation='sigmoid'))

# Step 9: Compile model

model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# Step 10: Train model

history = model.fit(
    X_train,
    y_train,
    epochs=30,
    batch_size=32,
    validation_split=0.2,
    verbose=1
)

# Step 11: Predict customer churn

y_pred_prob = model.predict(X_test)

y_pred = (y_pred_prob > 0.5).astype(int)

# Step 12: Evaluate model

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy * 100, "%")

print("\nClassification Report:")

print(classification_report(
    y_test,
    y_pred,
    target_names=['Not Churned', 'Churned']
))

# Step 13: Confusion Matrix

cm = confusion_matrix(y_test, y_pred)

sns.heatmap(
    cm,
    annot=True,
    fmt='d',
    cmap='Blues',
    xticklabels=['Not Churned', 'Churned'],
    yticklabels=['Not Churned', 'Churned']
)

plt.title("Bank Customer Churn Prediction")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# Step 14: Predict a sample customer

sample = X_test[0].reshape(1, -1)

prediction = model.predict(sample)

print("\nSample Customer Churn Prediction:")

if prediction[0][0] > 0.5:
    print("Customer will leave the bank (CHURNED)")
else:
    print("Customer will stay with the bank (NOT CHURNED)")

print("Churn Probability:",
      round(float(prediction[0][0]) * 100, 2), "%")
