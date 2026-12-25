import joblib

# Load the trained model
model = joblib.load("phishguard_model.pkl")

# Load the TF-IDF vectorizer
vectorizer = joblib.load("tfidf_vectorizer.pkl")

print("\n" + "=" * 40)
print("       PhishGuard URL Scanner")
print("=" * 40)
print("AI-Powered Phishing Detection System")
print("=" * 40)


def predict_url(url):
    url_vector = vectorizer.transform([url])

    prediction = model.predict(url_vector)
    probabilities = model.predict_proba(url_vector)

    confidence = max(probabilities[0]) * 100

    if prediction[0] == 1:
        return f"Phishing URL | Confidence: {confidence:.2f}%"
    else:
        return f"Benign URL | Confidence: {confidence:.2f}%"


while True:
    url = input("\nEnter a URL to scan (or type 'exit' to quit): ")

    if url.lower() == "exit":
        print("PhishGuard closed.")
        break

    result = predict_url(url)

    print("\n" + "-" * 40)
    print("URL Scan Report")
    print("-" * 40)
    print("Scanned URL:", url)
    print("Detection Result:", result)
    print("-" * 40)