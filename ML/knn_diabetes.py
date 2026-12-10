#pip install pandas numpy scikit-learn matplotlib seaborn
# Step 1: Import required libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    classification_report
)

# Step 2: Load dataset

data = pd.read_csv("diabetes.csv")

print("First five records:")
print(data.head())

# Step 3: Separate features and target

X = data.drop("Outcome", axis=1)
y = data["Outcome"]

# Step 4: Split dataset into training and testing

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Step 5: Feature scaling

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Step 6: Create KNN classifier

knn = KNeighborsClassifier(n_neighbors=5)

# Step 7: Train the model

knn.fit(X_train, y_train)

# Step 8: Predict output

y_pred = knn.predict(X_test)

# Step 9: Calculate confusion matrix

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)

# Step 10: Calculate performance metrics

accuracy = accuracy_score(y_test, y_pred)

error_rate = 1 - accuracy

precision = precision_score(y_test, y_pred)

recall = recall_score(y_test, y_pred)

print("\nModel Performance:")
print("Accuracy:", round(accuracy * 100, 2), "%")
print("Error Rate:", round(error_rate * 100, 2), "%")
print("Precision:", round(precision * 100, 2), "%")
print("Recall:", round(recall * 100, 2), "%")

# Step 11: Classification report

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Step 12: Visualize confusion matrix

sns.heatmap(
    cm,
    annot=True,
    fmt='d',
    cmap='Blues',
    xticklabels=['Non-Diabetic', 'Diabetic'],
    yticklabels=['Non-Diabetic', 'Diabetic']
)

plt.title("KNN Diabetes Classification")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()
