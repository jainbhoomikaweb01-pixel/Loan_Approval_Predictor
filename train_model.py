import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
import joblib

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Dataset Load
df = pd.read_csv("dataset/loan_data.csv")

# First 5 Rows
print("\n===== First 5 Rows =====")
print(df.head())

# Dataset Shape
print("\n===== Dataset Shape =====")
print(df.shape)

# Column Names
print("\n===== Column Names =====")
print(df.columns)

# Dataset Information
print("\n===== Dataset Information =====")
print(df.info())

# Statistical Summary
print("\n===== Statistical Summary =====")
print(df.describe())

# Missing Values
print("\n===== Missing Values =====")
print(df.isnull().sum())

# Fill Missing Values

df["Gender"] = df["Gender"].fillna(df["Gender"].mode()[0])

df["Married"] = df["Married"].fillna(df["Married"].mode()[0])

df["Dependents"] = df["Dependents"].fillna(df["Dependents"].mode()[0])

df["Self_Employed"] = df["Self_Employed"].fillna(df["Self_Employed"].mode()[0])

df["LoanAmount"] = df["LoanAmount"].fillna(df["LoanAmount"].median())

df["Loan_Amount_Term"] = df["Loan_Amount_Term"].fillna(df["Loan_Amount_Term"].mode()[0])

df["Credit_History"] = df["Credit_History"].fillna(df["Credit_History"].mode()[0])

df.drop_duplicates(inplace=True)

print("\n===== Missing Values After Cleaning =====")
print(df.isnull().sum())

print("\n===== Duplicate Rows =====")
print(df.duplicated().sum())

print("\n===== Dataset Shape After Cleaning =====")
print(df.shape)

plt.figure(figsize=(6,4))
sns.countplot(x="Loan_Status", data=df)

plt.title("Loan Approval Status")
plt.xlabel("Loan Status")
plt.ylabel("Number of Applicants")

plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x="Gender", data=df)

plt.title("Gender Distribution")
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x="Education", data=df)

plt.title("Education Distribution")
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x="Property_Area", data=df)

plt.title("Property Area")
plt.show()

plt.figure(figsize=(8,5))

sns.histplot(df["ApplicantIncome"], bins=30)

plt.title("Applicant Income Distribution")

plt.show()

plt.figure(figsize=(8,5))

sns.histplot(df["LoanAmount"], bins=30)

plt.title("Loan Amount Distribution")

plt.show()

label_encoder = LabelEncoder()

categorical_columns = [
    "Gender",
    "Married",
    "Dependents",
    "Education",
    "Self_Employed",
    "Property_Area",
    "Loan_Status"
]

# Encode categorical columns
for column in categorical_columns:
    df[column] = label_encoder.fit_transform(df[column])

print("\n===== Encoded Dataset =====")
print(df.head())

# Drop Loan_ID column
if "Loan_ID" in df.columns:
    df.drop("Loan_ID", axis=1, inplace=True)

# Features and Target
X = df.drop("Loan_Status", axis=1)
y = df["Loan_Status"]

print("\n===== Encoded Dataset =====")
print(df.head())

print("\n===== Features Shape =====")
print(X.shape)

print("\n===== Target Shape =====")
print(y.shape)

# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Data Shape")
print(X_train.shape)

print("\nTesting Data Shape")
print(X_test.shape)

# Create Logistic Regression Model
model = LogisticRegression(max_iter=1000)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\n==============================")
print("Model Accuracy")
print("==============================")

print(f"Accuracy : {accuracy*100:.2f}%")

print("\n==============================")
print("Confusion Matrix")
print("==============================")

print(confusion_matrix(y_test, y_pred))

print("\n==============================")
print("Classification Report")
print("==============================")

print(classification_report(y_test, y_pred))

train_accuracy = model.score(X_train, y_train)

print("\nTraining Accuracy")
print(f"{train_accuracy*100:.2f}%")

test_accuracy = model.score(X_test, y_test)

print("\nTesting Accuracy")
print(f"{test_accuracy*100:.2f}%")

dt_model = DecisionTreeClassifier(random_state=42)

dt_model.fit(X_train, y_train)

dt_pred = dt_model.predict(X_test)

dt_accuracy = accuracy_score(y_test, dt_pred)

print("\nDecision Tree Accuracy")
print(f"{dt_accuracy*100:.2f}%")

rf_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X_train, y_train)

rf_pred = rf_model.predict(X_test)

rf_accuracy = accuracy_score(y_test, rf_pred)

print("\nRandom Forest Accuracy")
print(f"{rf_accuracy*100:.2f}%")

print("\n==============================")
print("MODEL COMPARISON")
print("==============================")

print(f"Logistic Regression : {accuracy*100:.2f}%")
print(f"Decision Tree       : {dt_accuracy*100:.2f}%")
print(f"Random Forest       : {rf_accuracy*100:.2f}%")

models = {
    "Logistic Regression": (model, accuracy),
    "Decision Tree": (dt_model, dt_accuracy),
    "Random Forest": (rf_model, rf_accuracy)
}

best_model_name = max(models, key=lambda x: models[x][1])

best_model = models[best_model_name][0]

best_accuracy = models[best_model_name][1]

print("\n==============================")
print("BEST MODEL")
print("==============================")

print("Model :", best_model_name)
print(f"Accuracy : {best_accuracy*100:.2f}%")

import os

os.makedirs("model", exist_ok=True)

joblib.dump(best_model, "model/loan_model.pkl")

print("\nModel Saved Successfully!")

