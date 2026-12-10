from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib

# Sample training emails
emails = [
    "Urgent verify your bank account immediately",
    "You won a free prize click here now",
    "Your password has expired verify now",
    "Claim your reward immediately",
    "Your account is suspended click here",
    "Confirm your identity to receive money",
    "Update your banking details immediately",
    "Congratulations you have won a lottery",

    "Hello, see you at college tomorrow",
    "The meeting is scheduled for Monday",
    "Please find the class notes attached",
    "Thank you for attending the meeting",
    "Your assignment deadline is Friday",
    "Happy birthday have a wonderful day",
    "The project presentation starts at ten",
    "Please send me the study materials"
]

# 1 = Phishing, 0 = Legitimate
labels = [
    1, 1, 1, 1, 1, 1, 1, 1,
    0, 0, 0, 0, 0, 0, 0, 0
]

# Create Machine Learning pipeline
model = Pipeline([
    ("vectorizer", TfidfVectorizer()),
    ("classifier", LogisticRegression())
])

# Train the model
model.fit(emails, labels)

# Save trained model
joblib.dump(model, "phishing_model.pkl")

print("AI Model trained successfully!")
print("Model saved as phishing_model.pkl")