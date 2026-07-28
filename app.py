from flask import Flask, render_template, request, session, redirect, url_for
import joblib
import pandas as pd
import sqlite3


app = Flask(__name__)

app.secret_key = "loan_predictor_secret_key"


# Load Trained Model
model = joblib.load("model/loan_model.pkl")



# Create Database

def create_database():

    conn = sqlite3.connect("loan_history.db")

    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        income REAL,
        loan_amount REAL,
        result TEXT

    )
    """)


    conn.commit()

    conn.close()



create_database()



# Login Page
@app.route("/")
def login_page():

    if "user" in session:
        return render_template(
            "index.html",
            username=session["user"]
        )

    return render_template("login.html")





# Login Check
@app.route("/login", methods=["POST"])
def login():

    username = request.form["username"]
    password = request.form["password"]


    if username == "Bhoomika" and password == "2511":

        session["user"] = username

        return render_template(
            "index.html",
            username=username
        )


    else:

        return render_template(
            "login.html",
            error="Invalid Username or Password"
        )





# Loan Prediction
@app.route("/predict", methods=["POST"])
def predict():


    if "user" not in session:

        return redirect(url_for("login_page"))



    gender = request.form["Gender"]
    married = request.form["Married"]
    dependents = request.form["Dependents"]
    education = request.form["Education"]
    self_employed = request.form["Self_Employed"]


    applicant_income = float(request.form["ApplicantIncome"])

    coapplicant_income = float(request.form["CoapplicantIncome"])

    loan_amount = float(request.form["LoanAmount"])

    loan_amount_term = float(request.form["Loan_Amount_Term"])

    credit_history = float(request.form["Credit_History"])


    property_area = request.form["Property_Area"]




    # Encoding


    gender = 1 if gender == "Male" else 0


    married = 1 if married == "Yes" else 0



    if dependents == "3+":

        dependents = 3

    else:

        dependents = int(dependents)



    education = 0 if education == "Graduate" else 1


    self_employed = 1 if self_employed == "Yes" else 0



    if property_area == "Rural":

        property_area = 0


    elif property_area == "Semiurban":

        property_area = 1


    else:

        property_area = 2





    data = pd.DataFrame([[

        gender,
        married,
        dependents,
        education,
        self_employed,
        applicant_income,
        coapplicant_income,
        loan_amount,
        loan_amount_term,
        credit_history,
        property_area


    ]], columns=[


        "Gender",
        "Married",
        "Dependents",
        "Education",
        "Self_Employed",
        "ApplicantIncome",
        "CoapplicantIncome",
        "LoanAmount",
        "Loan_Amount_Term",
        "Credit_History",
        "Property_Area"


    ])





    prediction = model.predict(data)




    if prediction[0] == 1:

        result = "✅ Loan Approved"


    else:

        result = "❌ Loan Rejected"





    # Save Prediction History


    conn = sqlite3.connect("loan_history.db")

    cursor = conn.cursor()



    cursor.execute(
        """
        INSERT INTO predictions
        (username, income, loan_amount, result)

        VALUES (?, ?, ?, ?)

        """,

        (
            session["user"],
            applicant_income,
            loan_amount,
            result
        )

    )


    conn.commit()

    conn.close()





    return render_template(

        "index.html",

        prediction=result,

        username=session["user"]

    )

# Prediction History

@app.route("/history")
def history():

    if "user" not in session:
        return redirect(url_for("login_page"))


    conn = sqlite3.connect("loan_history.db")

    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT * FROM predictions
        WHERE username = ?
        """,
        (session["user"],)
    )


    records = cursor.fetchall()


    conn.close()


    return render_template(
        "history.html",
        records=records,
        username=session["user"]
    )

    # Analytics Dashboard

@app.route("/analytics")
def analytics():

    if "user" not in session:
        return redirect(url_for("login_page"))


    conn = sqlite3.connect("loan_history.db")

    cursor = conn.cursor()


    # Total Predictions

    cursor.execute(
        """
        SELECT COUNT(*) 
        FROM predictions
        WHERE username=?
        """,
        (session["user"],)
    )

    total = cursor.fetchone()[0]



    # Approved Count

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM predictions
        WHERE username=? 
        AND result LIKE '%Approved%'
        """,
        (session["user"],)
    )

    approved = cursor.fetchone()[0]



    # Rejected Count

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM predictions
        WHERE username=? 
        AND result LIKE '%Rejected%'
        """,
        (session["user"],)
    )

    rejected = cursor.fetchone()[0]


    conn.close()


    return render_template(
        "analytics.html",
        total=total,
        approved=approved,
        rejected=rejected,
        username=session["user"]
    )


# Logout

@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect(url_for("login_page"))





if __name__ == "__main__":

    app.run(debug=True)