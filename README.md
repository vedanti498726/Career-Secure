CareerSecure – AI Fake Job & Internship Detection System
About the Project

CareerSecure is a web-based application designed to help students and job seekers identify fake job and internship postings. It uses Machine Learning to predict whether a job is Fake or Genuine and generates a risk score. Gemini AI provides additional analysis and safety recommendations when available.

Features
User Login: Secure user authentication.
Job Analysis: Detects fake and genuine job postings using Machine Learning.
Risk Score: Provides a risk score for analyzed jobs.
Gemini AI Analysis: Provides summaries, warning signs, and safety recommendations.
Job Collection: Fetches remote job listings using the Remotive API.
My Applications: Save and manage job applications.
History: View previous job analysis records.
Link Checker: Check job links.
Settings: Manage profile information and preferences.
Technologies Used
Python
Flask
HTML and CSS
Machine Learning (Scikit-learn)
Joblib
Gemini AI
SQLite Database
Remotive API
Project Structure
text
CareerSecure/
│
├── database/
│   ├── careersecure.db
│   └── db.py
│
├── model/
│   └── fake_job_model.pkl
│
├── static/
│
├── templates/
│   ├── add_application.html
│   ├── applications.html
│   ├── collected_jobs.html
│   ├── dashboard.html
│   ├── history_detail.html
│   ├── history.html
│   ├── index.html
│   ├── link_checker.html
│   ├── link_result.html
│   ├── login.html
│   ├── result.html
│   └── settings.html
│
├── app.py
├── email_service.py
├── gemini_service.py
├── job_collector.py
├── train_model.py
├── requirements.txt
└── .env

Installation and Setup
Clone the repository:
bash
git clone <your-github-repository-url>

Open the project folder:
bash
cd CareerSecure

Create a virtual environment:
bash
python -m venv venv

Activate the environment:

Windows:

bash
venv\Scripts\activate

Install dependencies:
bash
pip install -r requirements.txt

Configure your API keys in the .env file as required by your application.
Run the application:
bash
python app.py

Open your browser and visit:
text
http://127.0.0.1:5000/

How It Works
User logs into CareerSecure.
Enters job title and description.
Machine Learning model predicts Fake or Genuine.
Gemini AI provides additional analysis when available.
Results are displayed and stored in SQLite.
Users can collect remote jobs and manage applications.
Future Scope
Improve fraud detection accuracy.
Add more job portal integrations.
Introduce real-time scam alerts.
Enhance job verification features.
Project Goal

To make online job searching safer by helping students and job seekers identify potentially fraudulent job and internship opportunities.
