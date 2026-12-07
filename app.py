from flask import Flask, render_template, request, session, redirect, url_for
import joblib
import sqlite3
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

from job_collector import collect_jobs, get_job_text

from database.db import (
    create_table,
    save_prediction,
    save_application,
    get_settings,
    update_settings
)
from gemini_service import get_gemini_summary, analyze_job_link_with_gemini

app = Flask(__name__)

app.secret_key = "careersecure-secret-key"

model = joblib.load("model/fake_job_model.pkl")

create_table()

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]
        email = request.form["email"]

        # Simple login for mini-project
        if username and password and email:

            session["username"] = username
            session["email"] = email

            return redirect(url_for("home"))

        return "Please enter username, password and email."

    return render_template("login.html")

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))

@app.route("/")
def home():

    if "email" not in session:
        return redirect(url_for("login"))

    return render_template("index.html")
    

@app.route("/predict", methods=["POST"])
def predict():

    if "email" not in session:
        return redirect(url_for("login"))

    title = request.form["title"]
    description = request.form["description"]

    image = request.files.get("job_image")

    # Combine title and description
    text = title + " " + description

    # ML prediction
    prediction = model.predict([text])[0]

    # Probability
    probabilities = model.predict_proba([text])[0]

    fake_probability = probabilities[1]

    risk_score = int(fake_probability * 100)

    if prediction == 1:
        result = "Fake Job"
    else:
        result = "Genuine Job"

    
    # Gemini AI analysis
    ai_analysis = get_gemini_summary(
        title,
        description,
        result,
        risk_score,
        image
    )

    # Save prediction and Gemini analysis to database
    
    save_prediction(
        session["username"],
        title,
        description,
        result,
        risk_score,
        ai_analysis
    )

    return render_template(
        "result.html",
        title=title,
        description=description,
        result=result,
        risk_score=risk_score,
        ai_analysis=ai_analysis
    )


@app.route("/dashboard")
def dashboard():

    if "email" not in session:
        return redirect(url_for("login"))

    
    conn = sqlite3.connect("database/careersecure.db")
    cursor = conn.cursor()

    username = session["username"]

    cursor.execute(
        "SELECT COUNT(*) FROM predictions WHERE username = ?",
        (username,)
    )
    total_jobs = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM predictions
        WHERE username = ? AND prediction = 'Fake Job'
    """, (username,))
    fake_jobs = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM predictions
        WHERE username = ? AND prediction = 'Genuine Job'
    """, (username,))
    genuine_jobs = cursor.fetchone()[0]

    cursor.execute("""
        SELECT AVG(risk_score)
        FROM predictions
        WHERE username = ?
    """, (username,))
    average_risk = cursor.fetchone()[0]

    if average_risk is None:
        average_risk = 0
    else:
        average_risk = round(average_risk, 1)

    cursor.execute("""
        SELECT *
        FROM predictions
        WHERE username = ?
        ORDER BY id DESC
        LIMIT 5
    """, (username,))
    recent_predictions = cursor.fetchall()

    conn.close()



    return render_template(
        "dashboard.html",
        total_jobs=total_jobs,
        fake_jobs=fake_jobs,
        genuine_jobs=genuine_jobs,
        average_risk=average_risk,
        recent_predictions=recent_predictions
    )



@app.route("/history")
def history():
    if "email" not in session:
        return redirect(url_for("login"))

    conn = sqlite3.connect("database/careersecure.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM predictions
        WHERE username = ?
        ORDER BY id DESC
    """, (session["username"],))

    predictions = cursor.fetchall()
    conn.close()

    return render_template(
        "history.html",
        predictions=predictions
    )


@app.route("/applications")
def applications():
    if "email" not in session:
        return redirect(url_for("login"))

    conn = sqlite3.connect("database/careersecure.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, job_title, company, job_url, status, applied_date, created_at
        FROM applications
        WHERE username = ?
        ORDER BY id DESC
    """, (session["username"],))

    applications = cursor.fetchall()

    conn.close()

    return render_template(
        "applications.html",
        applications=applications
    )

@app.route("/settings", methods=["GET", "POST"])
def settings():

    if "email" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        email_notifications = 1 if request.form.get("email_notifications") else 0
        gemini_analysis = 1 if request.form.get("gemini_analysis") else 0

        update_settings(
            session["username"],
            email_notifications,
            gemini_analysis
        )

        return redirect(url_for("settings"))

    email_notifications, gemini_analysis = get_settings(
        session["username"]
    )

    return render_template(
        "settings.html",
        email_notifications=email_notifications,
        gemini_analysis=gemini_analysis
    )
    
@app.route("/add-application", methods=["GET", "POST"])
def add_application():
    if "email" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        job_title = request.form["job_title"]
        company = request.form.get("company", "")
        job_url = request.form.get("job_url", "")
        status = request.form["status"]
        applied_date = request.form.get("applied_date", "")

        save_application(
            session["username"],
            job_title,
            company,
            job_url,
            status,
            applied_date
        )

        return redirect(url_for("applications"))

    return render_template("add_application.html")

@app.route("/delete-application/<int:application_id>", methods=["POST"])
def delete_application(application_id):
    conn = sqlite3.connect("database/careersecure.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM applications WHERE id = ?",
        (application_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("applications"))


@app.route("/history/<int:job_id>")
def history_detail(job_id):
    if "email" not in session:
        return redirect(url_for("login"))

    conn = sqlite3.connect("database/careersecure.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM predictions
        WHERE id = ? AND username = ?
    """, (job_id, session["username"]))

    job = cursor.fetchone()
    conn.close()

    if job is None:
        return "Job analysis not found or you do not have permission to view it.", 404

    return render_template(
        "history_detail.html",
        job=job
    )


@app.route("/link-checker", methods=["GET", "POST"])
def link_checker():

    if "email" not in session:
        return redirect(url_for("login"))

    # Open Link Checker page
    if request.method == "GET":
        return render_template("link_checker.html")

    # Get URL entered by user
    job_url = request.form.get("job_url", "").strip()

    if not job_url:
        return "Please enter a job/application URL."

    # Add HTTPS if user forgot it
    if not job_url.startswith(("http://", "https://")):
        job_url = "https://" + job_url

    warnings = []
    page_title = "Not available"
    final_url = job_url
    website_status = "Unknown"

    try:

        # Try to open the website
        response = requests.get(
            job_url,
            timeout=10,
            headers={
                "User-Agent": "Mozilla/5.0"
            },
            allow_redirects=True
        )

        final_url = response.url

        # Website status
        if response.status_code == 200:
            website_status = "Website reachable"
        else:
            website_status = f"Website returned HTTP {response.status_code}"

            warnings.append(
                f"The website returned HTTP status code {response.status_code}."
            )

        # Read webpage
        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Get page title
        if soup.title and soup.title.string:
            page_title = soup.title.string.strip()

        # Check HTTPS
        if not final_url.lower().startswith("https://"):
            warnings.append(
                "The website is not using HTTPS."
            )

        # Check suspicious URL words
        suspicious_words = [
            "free-money",
            "urgent",
            "verify-account",
            "payment",
            "fee",
            "register-now",
            "prize",
            "reward",
            "claim-now"
        ]

        url_lower = final_url.lower()

        for word in suspicious_words:

            if word in url_lower:

                warnings.append(
                    f"Suspicious keyword found in URL: {word}"
                )

        # Check if URL uses an IP address
        hostname = urlparse(final_url).hostname

        if hostname:

            parts = hostname.split(".")

            if len(parts) == 4 and all(
                part.isdigit() for part in parts
            ):

                warnings.append(
                    "The website uses an IP address instead of a normal domain name."
                )

    except requests.exceptions.Timeout:

        website_status = "Connection timed out"

        warnings.append(
            "The website did not respond within the allowed time."
        )

    except requests.exceptions.RequestException as e:

        website_status = "Website could not be reached"

        warnings.append(
            "CareerSecure could not connect to this website."
        )

    except Exception as e:

        website_status = "Analysis error"

        warnings.append(
            "An error occurred while analyzing the website."
        )

    # Determine assessment
    if len(warnings) == 0:

        link_result = "Likely Safe"

    elif len(warnings) == 1:

        link_result = "Suspicious"

    else:

        link_result = "High Risk"

        # Extract webpage text
    page_text = ""

    if "response" in locals() and response.status_code == 200:

        page_text = soup.get_text(
            separator=" ",
            strip=True
        )


    # Gemini AI analysis
    gemini_analysis = analyze_job_link_with_gemini(
        job_url,
        page_title,
        page_text,
        website_status
    )


    return render_template(
        "link_result.html",
        job_url=job_url,
        final_url=final_url,
        page_title=page_title,
        website_status=website_status,
        link_result=link_result,
        warnings=warnings,
        gemini_analysis=gemini_analysis
    )

    return render_template("link_checker.html")


@app.route("/collect-jobs")
def collect_jobs_page():

    if "email" not in session:
        return redirect(url_for("login"))

    jobs = collect_jobs(5)

    collected_jobs = []

    for job in jobs:
        title, description = get_job_text(job)

        collected_jobs.append({
            "title": title,
            "description": description,
            "company": job.get("company_name", ""),
            "url": job.get("url", "")
        })

    return render_template(
        "collected_jobs.html",
        jobs=collected_jobs
    )

@app.route("/analyze-collected-job", methods=["POST"])
def analyze_collected_job():

    if "email" not in session:
        return redirect(url_for("login"))

    title = request.form["title"]
    description = request.form["description"]

    # Combine title and description
    text = title + " " + description

    # ML prediction
    prediction = model.predict([text])[0]

    # Probability
    probabilities = model.predict_proba([text])[0]

    fake_probability = probabilities[1]

    risk_score = int(fake_probability * 100)

    if prediction == 1:
        result = "Fake Job"
    else:
        result = "Genuine Job"

    # Gemini AI analysis
    ai_analysis = get_gemini_summary(
        title,
        description,
        result,
        risk_score
    )

    # Save to history
    save_prediction(
        session["username"],
        title,
        description,
        result,
        risk_score,
        ai_analysis
    )

    return render_template(
        "result.html",
        title=title,
        description=description,
        result=result,
        risk_score=risk_score,
        ai_analysis=ai_analysis
    )



if __name__ == "__main__":
    app.run(debug=True)
