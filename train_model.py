import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


# Load the job dataset
data = pd.read_csv("data/jobs.csv")

# Combine job title and description
data["text"] = (
    data["title"].fillna("") + " " +
    data["description"].fillna("")
)

# Input and output
X = data["text"]
y = data["label"]

# Create the machine learning pipeline
model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            lowercase=True,
            stop_words="english"
        )
    ),
    (
        "classifier",
        LogisticRegression()
    )
])

# Train the model
model.fit(X, y)

# Save the trained model
joblib.dump(
    model,
    "model/fake_job_model.pkl"
)

print("================================")
print("ML MODEL TRAINED SUCCESSFULLY")
print("================================")
print("Model saved to:")
print("model/fake_job_model.pkl")
