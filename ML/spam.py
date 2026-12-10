#pip install pandas numpy scikit-learn matplotlib seaborn
# Link:https://www.kaggle.com/datasets/balaka18/email-spam-classification-dataset-csv
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import LinearSVC
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# Step 1: Load dataset
data = pd.read_csv("spam.csv", encoding="latin-1")

# Step 2: Select required columns
data = data[['v1', 'v2']]
data.columns = ['label', 'message']

# Step 3: Convert labels into binary values
data['label'] = data['label'].map({
    'ham': 0,
    'spam': 1
})

data = data.dropna()

# Step 4: Separate input and output
X = data['message']
y = data['label']

# Step 5: Convert text into numerical features
vectorizer = TfidfVectorizer(
    stop_words='english',
    max_features=3000
)

X = vectorizer.fit_transform(X)

# Step 6: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Step 7: Create models
models = {
    "KNN": KNeighborsClassifier(n_neighbors=5),
    "SVM": LinearSVC(random_state=42)
}

results = {}

# Step 8: Train and evaluate models
for name, model in models.items():

    print("\n-----------------------------")
    print(name, "CLASSIFIER")
    print("-----------------------------")

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)

    results[name] = [
        accuracy * 100,
        precision * 100,
        recall * 100,
        f1 * 100
    ]

    print("Accuracy:", round(accuracy * 100, 2), "%")
    print("Precision:", round(precision * 100, 2), "%")
    print("Recall:", round(recall * 100, 2), "%")
    print("F1 Score:", round(f1 * 100, 2), "%")

    print("\nClassification Report:")
    print(classification_report(
        y_test,
        y_pred,
        target_names=['Not Spam', 'Spam']
    ))

    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)

    sns.heatmap(
        cm,
        annot=True,
        fmt='d',
        cmap='Blues',
        xticklabels=['Not Spam', 'Spam'],
        yticklabels=['Not Spam', 'Spam']
    )

    plt.title(name + " Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.show()

# Step 9: Compare model performance
comparison = pd.DataFrame(
    results,
    index=['Accuracy', 'Precision', 'Recall', 'F1 Score']
)

print("\nMODEL PERFORMANCE COMPARISON")
print(comparison.round(2))

# Step 10: Test a new email
new_email = [
    "Congratulations! You have won a free prize. Click here now!"
]

email_vector = vectorizer.transform(new_email)

print("\nNEW EMAIL CLASSIFICATION")

for name, model in models.items():

    prediction = model.predict(email_vector)

    if prediction[0] == 1:
        print(name, ": SPAM (Abnormal State)")
    else:
        print(name, ": NOT SPAM (Normal State)")
