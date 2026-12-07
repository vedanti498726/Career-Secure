CareerSecure – AI Fake Job & Internship Detection System
📌 About the Project

CareerSecure is a web-based application designed to help students and job seekers identify fake job and internship postings. It uses Machine Learning to predict whether a job is Fake or Genuine and generates a risk score. Gemini AI provides additional analysis and safety recommendations when available.

✨ Features
User Login and Authentication
Fake and Genuine Job Detection
Machine Learning Based Risk Score
Gemini AI Job Analysis
Warning Signs and Safety Recommendations
Remote Job Collection using Remotive API
Save and Manage Job Applications
View Previous Analysis History
Job Link Checker
🛠️ Technologies Used
Technology	Purpose
Python	Main Programming Language
Flask	Backend Framework
HTML	Frontend Structure
CSS	Website Styling
Scikit-learn	Machine Learning
Joblib	Model Loading
Gemini AI	Additional Job Analysis
SQLite	Database
Remotive API	Remote Job Collection
📂 Project Structure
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

⚙️ Installation and Setup
1. Clone the Repository
bash
git clone YOUR_GITHUB_REPOSITORY_URL

2. Open Project Folder
bash
cd CareerSecure

3. Create Virtual Environment
bash
python -m venv venv

4. Activate Virtual Environment

Windows:

bash
venv\Scripts\activate

5. Install Required Libraries
bash
pip install -r requirements.txt

6. Configure Environment Variables

Create a .env file and add the required API keys and configuration values used by your application.

7. Run the Application
bash
python app.py

8. Open in Browser
text
http://127.0.0.1:5000/

🔍 How It Works
User logs into the CareerSecure application.
Enters job title and job description.
Machine Learning predicts Fake or Genuine.
Gemini AI provides additional analysis when available.
Results and risk scores are displayed.
Users can collect remote jobs and manage applications.
Analysis history and application records are stored in SQLite.
🎯 Project Objective

To help students and job seekers identify potentially fraudulent job opportunities and make safer career decisions using Machine Learning and AI.

🚀 Future Scope
Improved fraud detection accuracy.
More job portal integrations.
Real-time scam alerts.
Advanced job verification features.
👨‍💻 Developer

Project Name: CareerSecure

Project Type: AI and Machine Learning Based Web Application

📄 License

This project is developed for educational purposes.
