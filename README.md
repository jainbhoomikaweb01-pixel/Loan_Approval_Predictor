# 🏦 Loan Approval Predictor

A complete **Machine Learning-based Loan Approval Prediction Web Application** built using **Python, Flask, Scikit-learn, SQLite, HTML, CSS, and Joblib**.

The application predicts whether a loan application is **Approved** or **Rejected** based on applicant details. It also includes **user authentication, prediction history, analytics dashboard, and a responsive user interface**.

---

# 📌 Project Overview

Financial institutions receive thousands of loan applications every day. Evaluating each application manually is time-consuming and prone to human error.

This project uses Machine Learning to automate the loan approval prediction process based on applicant information such as income, education, credit history, property area, and other relevant features.

The project also provides a complete web application with login authentication, prediction history, and analytics.

---

# 🚀 Features

## 🤖 Machine Learning

- Loan Approval Prediction
- Logistic Regression Model
- Decision Tree Model
- Random Forest Model
- Automatic Best Model Selection
- Trained Model Saved using Joblib

---

## 🌐 Flask Web Application

- Flask Backend
- HTML Templates
- CSS Styling
- Responsive User Interface
- Real-time Prediction

---

## 🔐 Authentication

- Secure Login System
- Username & Password Verification
- Session Management
- Unauthorized Access Protection
- Logout Functionality

Default Login Credentials

Username:
```
Bhoomika
```

Password:
```
2511
```

---

## 📊 Dashboard Features

- Loan Approval Prediction
- Prediction Result Display
- Welcome User Message
- Prediction History
- Analytics Dashboard
- Pie Chart Visualization

---

## 💾 Database

SQLite Database is used to store prediction history.

Stored Information:

- Username
- Applicant Income
- Loan Amount
- Prediction Result
- Date & Time (if implemented)

---

## 📈 Analytics

The Analytics Dashboard displays:

- Total Predictions
- Approved Loans
- Rejected Loans
- Pie Chart Visualization

---

# 🛠 Technologies Used

### Programming Language

- Python 3.11

### Machine Learning

- Scikit-learn
- Logistic Regression
- Decision Tree
- Random Forest

### Libraries

- Pandas
- NumPy
- Matplotlib
- Seaborn
- Joblib

### Backend

- Flask

### Frontend

- HTML5
- CSS3

### Database

- SQLite

---

# 📂 Project Structure

```
Loan_Approval_Predictor
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
├── loan_history.db
│
├── dataset
│   └── loan_data.csv
│
├── model
│   └── loan_model.pkl
│
├── templates
│   ├── login.html
│   ├── index.html
│   ├── history.html
│   └── analytics.html
│
├── static
│   └── style.css
│
└── screenshots
```

---

# 📊 Dataset Information

Dataset Size:

- 381 Records
- 13 Features

Target Variable:

- Loan_Status

Features Used:

- Gender
- Married
- Dependents
- Education
- Self Employed
- Applicant Income
- Coapplicant Income
- Loan Amount
- Loan Amount Term
- Credit History
- Property Area

---

# 🤖 Machine Learning Models

The following models were trained and compared:

| Model | Accuracy |
|--------|-----------|
| Logistic Regression | **81.82%** |
| Random Forest | **80.52%** |
| Decision Tree | **72.73%** |

### Best Model

✅ Logistic Regression

Accuracy:

**81.82%**

---

# 📷 Application Screens

- Login Page
- Loan Prediction Page
- Prediction Result
- Prediction History
- Analytics Dashboard

(Add screenshots inside the `screenshots` folder.)

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/jainbhoomikaweb01-pixel/Loan_Approval_Predictor.git

Go to project directory

```bash
cd Loan_Approval_Predictor
```

Install required packages

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

# 🎯 Future Enhancements

- Email Notification
- Admin Dashboard
- Password Encryption
- User Registration
- Cloud Deployment
- PDF Report Generation
- Dark Mode
- Multiple Machine Learning Models
- Model Retraining

---

# 👩‍💻 Author

**Bhoomika Jain**

B.Tech CSE Student

Machine Learning & Python Enthusiast

---

---

# 👨‍💻 Internship Details

**Intern Name:** Bhoomika Jain

**Intern ID:** CT-5083

---

# ⭐ If you found this project useful, don't forget to give it a Star!