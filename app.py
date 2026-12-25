import streamlit as st
import joblib
from urllib.parse import urlparse

from database import (
    initialize_db,
    save_scan,
    get_scan_history,
    get_stats
)

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from io import BytesIO
from datetime import datetime

def generate_pdf_report(url, result, confidence, scan_time):

    buffer = BytesIO()

    pdf = canvas.Canvas(buffer, pagesize=letter)

    width, height = letter

    pdf.setTitle("PhishGuard Scan Report")

    # Report Heading
    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawString(50, height - 50, "PhishGuard Security Report")

    # Report Details
    pdf.setFont("Helvetica", 12)

    pdf.drawString(50, height - 100, f"Scanned URL: {url}")

    pdf.drawString(50, height - 130, f"Detection Result: {result}")

    pdf.drawString(
        50,
        height - 160,
        f"Confidence Score: {confidence:.2f}%"
    )

    pdf.drawString(
        50,
        height - 190,
        f"Scan Date & Time: {scan_time}"
    )

    # Footer
    pdf.setFont("Helvetica-Oblique", 10)

    pdf.drawString(
        50,
        height - 230,
        "Machine-learning predictions are estimates, not guarantees."
    )

    pdf.save()

    buffer.seek(0)

    return buffer

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PhishGuard",
    page_icon="🛡️",
    layout="wide"
)

initialize_db()

# ==========================================
# 2. LOAD TRAINED ML MODEL
# ==========================================

model = joblib.load("phishguard_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")


# ==========================================
# 3. PREDICTION FUNCTION
# ==========================================

def predict_url(url):

    url_vector = vectorizer.transform([url])

    prediction = model.predict(url_vector)

    probabilities = model.predict_proba(url_vector)

    confidence = max(probabilities[0]) * 100

    if prediction[0] == 1:
        return "Phishing URL", confidence
    else:
        return "Benign URL", confidence


# ==========================================
# 4. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🛡️ PhishGuard")

st.sidebar.caption("AI-Powered Security System")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    ["Dashboard", "URL Scanner", "Scan History", "About"]
)

st.sidebar.markdown("---")

st.sidebar.markdown("🟢 **System Status: Active**")

st.sidebar.caption("Version 1.0")


# ==========================================
# 5. CUSTOM CSS STYLING
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #080D19, #101B2D);
    color: #E2E8F0;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101827, #080D19);
    border-right: 1px solid #243B55;
}

[data-testid="stSidebar"] h1 {
    color: #38BDF8;
    font-size: 27px;
}

h1 {
    color: #38BDF8 !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #E2E8F0 !important;
}

p {
    color: #CBD5E1;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #172A42, #102035);
    border: 1px solid #2563A6;
    padding: 22px;
    border-radius: 14px;
    box-shadow: 0 5px 15px rgba(0,0,0,0.25);
}

div[data-testid="stMetricLabel"] {
    color: #94A3B8;
}

div[data-testid="stMetricValue"] {
    color: #38BDF8;
    font-size: 32px;
    font-weight: bold;
}

.stButton > button {
    background: linear-gradient(90deg, #0284C7, #2563EB);
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 25px;
    font-weight: bold;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #0EA5E9, #3B82F6);
    color: white;
}

div[data-testid="stTextInput"] input {
    background-color: #172338;
    color: white;
    border: 1px solid #2563A6;
    border-radius: 8px;
}

.hero-card {
    background: linear-gradient(120deg, #102B46, #123B61);
    padding: 30px;
    border-radius: 16px;
    border: 1px solid #2563A6;
    margin-bottom: 25px;
}

.hero-card h2 {
    color: #FFFFFF !important;
    font-size: 30px;
}

.hero-card p {
    color: #BAE6FD;
    font-size: 16px;
}

.feature-card {
    background: #142238;
    padding: 22px;
    border-radius: 13px;
    border: 1px solid #263F5C;
    min-height: 155px;
}

.feature-card h3 {
    color: #38BDF8 !important;
    font-size: 19px;
}

.feature-card p {
    color: #CBD5E1;
    font-size: 14px;
}

.status-badge {
    background: #123D35;
    color: #4ADE80;
    padding: 10px 16px;
    border-radius: 9px;
    border: 1px solid #166534;
    display: inline-block;
    font-weight: bold;
}

hr {
    border-color: #263F5C;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 6. DASHBOARD PAGE
# ==========================================

if page == "Dashboard":

    st.title("🛡️ PhishGuard")

    st.markdown("""
    <div class="hero-card">
        <h2>AI-Powered Security Dashboard</h2>

        <p>
        Intelligent phishing URL detection using
        Machine Learning and TF-IDF technology.
        </p>

        <span class="status-badge">
        ● SYSTEM READY
        </span>
    </div>
    """, unsafe_allow_html=True)

    # Dynamic Statistics

    st.subheader("📊 Security Overview")

    total_scans, phishing_count, benign_count = get_stats()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "🌐 Total URLs Scanned",
            total_scans
        )

    with col2:
        st.metric(
            "🚨 Phishing Detected",
            phishing_count
        )

    with col3:
        st.metric(
            "✅ Benign URLs",
            benign_count
        )

    st.markdown("---")

    # Capabilities

    st.subheader("🔐 PhishGuard Capabilities")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3>🔍 URL Analysis</h3>
            <p>
            Analyze submitted URLs using a trained
            Machine Learning classification model.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3>🤖 AI Detection</h3>
            <p>
            Logistic Regression and TF-IDF
            vectorization for URL classification.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <h3>📊 Security Monitoring</h3>
            <p>
            Monitor URL scanning statistics
            and detection results.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="feature-card">
            <h3>📄 Scan Reports</h3>
            <p>
            Maintain scan records and generate
            downloadable security reports.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.caption(
        "PhishGuard | AI-Powered Phishing URL Detection System"
    )


# ==========================================
# 7. URL SCANNER PAGE
# ==========================================

elif page == "URL Scanner":

    st.title("🔍 URL Scanner")

    st.markdown("""
    <div class="hero-card">
        <h2>Website Security Scanner</h2>

        <p>
        Enter a website URL to analyze it using
        PhishGuard's Machine Learning model.
        </p>

        <span class="status-badge">
        ● SCANNER READY
        </span>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("🔎 Analyze a Website")

    url = st.text_input(
        "Website URL",
        placeholder="https://example.com",
        help="Enter a complete URL beginning with http:// or https://"
    )

    if st.button("🔍 Scan URL"):

        if not url.strip():

            st.warning("Please enter a URL.")

        else:

            clean_url = url.strip()

            parsed_url = urlparse(clean_url)

            if (
                parsed_url.scheme not in ["http", "https"]
                or not parsed_url.hostname
            ):

                st.error(
                    "Please enter a valid URL starting with "
                    "http:// or https://"
                )

            else:

                result, confidence = predict_url(clean_url)

                # Save scan result in database

                save_scan(
                    clean_url,
                    result,
                    confidence
                )

                st.markdown("---")

                st.subheader("📋 URL Scan Report")

                st.write("Scanned URL:", clean_url)

                if result == "Phishing URL":

                    st.error(
                        "⚠️ Warning! This URL may be a phishing website."
                    )

                else:

                    st.success(
                        "✅ This URL appears to be benign."
                    )

                st.write("Detection Result:", result)

                st.write(
                    f"Confidence Score: {confidence:.2f}%"
                )

                st.progress(
                    int(round(confidence))
                )

                st.caption(
                    "Machine-learning predictions are estimates, "
                    "not guarantees of website safety."
                )
                
                scan_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                pdf_report = generate_pdf_report(
                clean_url,
                result,
                confidence,
                scan_time
                )

                st.download_button(
                label="📄 Download PDF Report",
                data=pdf_report,
                file_name="PhishGuard_Scan_Report.pdf",
                mime="application/pdf"
                )


# ==========================================
# 8. SCAN HISTORY PAGE
# ==========================================

elif page == "Scan History":

    st.title("📜 Scan History")

    history = get_scan_history()

    if history:

        st.subheader("Previously Scanned URLs")

        history_data = []

        for row in history:

            history_data.append({
                "Scanned URL": row[0],
                "Detection Result": row[1],
                "Confidence (%)": round(row[2], 2),
                "Scan Date & Time": row[3]
            })

        st.dataframe(
            history_data,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No scan history available yet. Scan a URL first."
        )


# ==========================================
# 9. ABOUT PAGE
# ==========================================

elif page == "About":

    st.title("ℹ️ About PhishGuard")

    st.markdown("""
    <div class="hero-card">
        <h2>About PhishGuard</h2>

        <p>
        An AI-powered cybersecurity project designed
        to identify potentially malicious URLs.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("🎯 Project Objective")

    st.write("""
    PhishGuard aims to identify potentially malicious
    URLs using Machine Learning techniques.

    It analyzes submitted URLs and classifies them
    as potentially phishing or benign.
    """)

    st.markdown("---")

    st.subheader("🛠️ Technologies Used")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="feature-card">

            <h3>🐍 Python</h3>
            <p>Core programming language.</p>

            <h3>🤖 Machine Learning</h3>
            <p>Logistic Regression classification model.</p>

            <h3>📊 TF-IDF</h3>
            <p>Converts URLs into numerical representations.</p>

        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="feature-card">

            <h3>🌐 Streamlit</h3>
            <p>Interactive web dashboard.</p>

            <h3>📦 Joblib</h3>
            <p>Loads the saved ML model and vectorizer.</p>

            <h3>🔐 Cybersecurity</h3>
            <p>Focuses on phishing URL detection.</p>

        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("⚙️ Project Information")

    st.write("Project Name: PhishGuard")
    st.write("Category: Cybersecurity")
    st.write("Domain: Phishing URL Detection")
    st.write("Model: Logistic Regression")

    st.info(
        "PhishGuard is an academic project developed "
        "for phishing URL detection."
    )