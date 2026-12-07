
# CareerSecure – AI Fake Job & Internship Detection System

## 📌 About the Project

CareerSecure is a web-based application designed to help students and job seekers identify potentially fake job and internship postings.

The system uses Machine Learning to predict whether a job posting is **Fake** or **Genuine** and generates a risk score. Gemini AI provides additional job analysis, warning signs, and safety recommendations when available.

The main purpose of CareerSecure is to help users make safer and more informed decisions before applying for jobs or internships.

---

## ✨ Features

- **User Login and Authentication** – Provides login functionality for users.
- **Fake Job Detection** – Uses a trained Machine Learning model to classify job postings as Fake or Genuine.
- **Risk Score** – Displays a risk score based on the model's fake-job prediction.
- **Gemini AI Job Analysis** – Provides additional job analysis when the Gemini API is available.
- **Warning Signs** – Highlights possible suspicious details in job postings.
- **Safety Recommendations** – Provides suggestions to help users avoid potential job scams.
- **Remote Job Collection** – Retrieves remote job listings using the Remotive API.
- **Job Link Checker** – Checks job links for basic suspicious indicators.
- **Analysis History** – Allows users to view previous job analysis records.
- **My Applications** – Allows users to save and manage job application details.
- **Dashboard** – Provides access to the main system features.
- **Settings** – Displays available user settings and preferences.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main Programming Language |
| Flask | Backend Web Framework |
| HTML | Frontend Page Structure |
| CSS | Website Styling |
| Bootstrap | Responsive UI Components |
| Scikit-learn | Machine Learning |
| SQLite | Database Management |
| Gemini AI | Additional Job Analysis |
| Remotive API | Remote Job Collection |
| Joblib | Machine Learning Model Loading |

---

## 📂 Project Structure

```text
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
```

---

## ⚙️ Installation and Setup

Follow these steps to run CareerSecure on your computer.

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd CareerSecure
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**For Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Required Packages

```bash
pip install -r requirements.txt
```

### 6. Configure the Environment Variables

Create a `.env` file in the main project folder.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace `your_gemini_api_key` with your own API key.

### 7. Run the Application

```bash
python app.py
```

### 8. Open the Application

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## 🔍 How CareerSecure Works

1. The user logs in to the CareerSecure application.
2. The user opens the Analyze Job page.
3. The user enters a job title and job description.
4. The Machine Learning model processes the submitted information.
5. The system displays the Fake or Genuine prediction.
6. A risk score is generated based on the model's prediction.
7. Gemini AI provides additional analysis when available.
8. The user can view warning signs and safety recommendations.
9. The analysis information can be saved for future reference.

---

## 🗄️ Database

CareerSecure uses an SQLite database to store application information.

The database is located in:

```text
database/careersecure.db
```

The system uses database records to manage information such as:

- Job prediction history
- AI analysis results
- Saved job applications
- User settings

---

## 🤖 Machine Learning Model

CareerSecure uses a trained Machine Learning model to classify job and internship descriptions.

**Model File:**

```text
model/fake_job_model.pkl
```

The model predicts whether a job posting is Fake or Genuine and provides a risk score based on the predicted probability of a fake job.

---

## 🔐 API Configuration

Gemini AI analysis requires a valid Gemini API key.

Remote job collection uses the Remotive public API and requires an internet connection.

Some external services may be unavailable due to network problems, API limits, or service errors.

**Important:** Do not upload your actual `.env` file or API key to GitHub. Keep your API key private.

---

## 🎯 Project Objectives

- To help students and job seekers identify potentially fake job postings.
- To use Machine Learning for job fraud screening.
- To provide additional AI-based job analysis.
- To highlight possible warning signs in job descriptions.
- To help users review and manage their job applications.
- To promote awareness about online job and internship scams.

---

## 👩‍💻 Developed Using

**Project Name:** CareerSecure – AI Fake Job & Internship Detection System

**Project Type:** Mini Project

**Course:** Bachelor of Science in Computer Science (B.Sc. CS)

---

## ⚠️ Disclaimer

CareerSecure is an academic project designed to assist with preliminary job-posting screening. Its predictions and AI-generated analysis are not guarantees that a job is fake or genuine. Users should independently verify employers and job opportunities before sharing personal information or making payments.

---
