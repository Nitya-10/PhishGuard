# 🛡️ PhishGuard – AI-Powered Phishing URL Detection System

PhishGuard is a machine-learning-based cybersecurity application designed to detect phishing URLs and classify them as either **Phishing** or **Benign**.

The application uses TF-IDF feature extraction and a Logistic Regression model to analyze URLs. It provides an interactive Streamlit dashboard for scanning URLs, viewing detection results, checking scan history, and downloading PDF reports.

## 🚀 Features

- 🔍 **URL Scanner** – Analyze website URLs for potential phishing threats.
- 🤖 **Machine Learning Detection** – Uses Logistic Regression for URL classification.
- 📊 **Confidence Score** – Displays the model's prediction confidence.
- 📈 **Interactive Dashboard** – Shows scan statistics and security insights.
- 🗄️ **Scan History** – Stores previously scanned URLs using SQLite.
- 📄 **PDF Report Generation** – Download reports for individual URL scans.
- 🎨 **Cybersecurity-Themed UI** – Dark-themed Streamlit interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Streamlit | Frontend and Dashboard |
| Scikit-learn | Machine Learning |
| TF-IDF | URL Feature Extraction |
| Logistic Regression | URL Classification |
| Pandas | Dataset Processing |
| Joblib | Model Serialization |
| SQLite | Scan History Database |
| ReportLab | PDF Report Generation |

## 🧠 Machine Learning Model

PhishGuard uses a Logistic Regression classifier trained on a labeled URL dataset.

### Workflow

1. Load the URL dataset.
2. Separate URL text and labels.
3. Split the dataset into training and testing sets.
4. Convert URL text into numerical features using TF-IDF.
5. Train the Logistic Regression model.
6. Evaluate model performance.
7. Save the trained model and vectorizer.
8. Use the model to predict new URLs.

**Reported test accuracy: 95.81%**

Note: Accuracy is based on the project's test dataset. It does not guarantee detection of every phishing website.

## 📂 Project Structure

```text
PhishGuard/
│
├── app.py
├── main.py
├── detect.py
├── database.py
├── train_model.py
│
├── phishguard_model.pkl
├── tfidf_vectorizer.pkl
│
├── train.csv
├── test.csv
├── urls.csv
│
└── phishguard.db
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Nitya-10/PhishGuard.git
```

### 2. Navigate to the Project Folder

```bash
cd PhishGuard
```

### 3. Install Dependencies

```bash
pip install streamlit pandas scikit-learn joblib reportlab
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Application Modules

### Dashboard
Displays scan statistics such as total scans, phishing detections, and benign detections.

### URL Scanner
Allows users to enter a URL and receive a machine-learning-based detection result.

### Scan History
Displays previously scanned URLs, their detection results, confidence scores, and timestamps.

### PDF Reports
Generates downloadable PDF reports containing URL scan details.

## 🔐 Disclaimer

PhishGuard is an educational cybersecurity project developed for learning and demonstration purposes.

Machine-learning predictions are estimates and should not be considered a guarantee of website safety. Always verify suspicious websites using trusted security tools.

## 👩‍💻 Author

**Nitya Gupta**

B.Tech Computer Science & Engineering  
Specialization: Cybersecurity

GitHub: [Nitya-10](https://github.com/Nitya-10)

---

⭐ If you find this project useful, consider starring the repository!
