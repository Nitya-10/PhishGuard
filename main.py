import csv
import re

# Welcome message
def welcome():
    print("================================")
    print("       WELCOME TO PHISHGUARD")
    print("================================")


# HTTPS detection
def check_https(url):
    if url.startswith("https://"):
        print("HTTPS detected.")
    else:
        print("Warning: HTTPS not detected.")


# Suspicious keyword detection
def check_keywords(url):

    suspicious_words = [
        "login", "verify", "account",
        "update", "password", "bank"
    ]

    print("\nChecking suspicious keywords...")

    for word in suspicious_words:
        if word in url:
            print("Suspicious keyword found:", word)


# URL length detection
def check_length(url):

    url_length = len(url)

    print("\nURL Length:", url_length)

    if url_length > 75:
        print("Warning: URL is unusually long.")
    else:
        print("URL length looks normal.")

    dot_count = url.count(".")
    print("Number of dots:", dot_count)

    hyphen_count = url.count("-")
    print("Number of hyphens:", hyphen_count)


# IP address detection
def check_ip(url):

    ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'

    ip_found = re.search(ip_pattern, url)

    print("\nChecking IP address...")

    if ip_found:
        print("Warning: IP address detected:", ip_found.group())
    else:
        print("No IP address detected.")


# Main program
welcome()

url = input("\nEnter a website URL: ").strip().lower()

print("\nStarting URL analysis...")

check_https(url)
check_keywords(url)
check_length(url)
check_ip(url)

print("\n================================")
print("       ANALYSIS COMPLETED")
print("================================")


# Extract basic URL features
def extract_features(url):

    features = {}

    features["url_length"] = len(url)
    domain = url.split("//")[-1].split("/")[0]
    features["hostname_length"] = len(domain)
    features["domain_length"] = len(domain)
    features["domain_digit_count"] = sum(char.isdigit() for char in domain)
    features["subdomain_count"] = domain.count(".")
    features["dot_count"] = url.count(".")
    features["hyphen_count"] = url.count("-")
    features["at_count"] = url.count("@")
    features["percent_count"] = url.count("%")
    features["https"] = 1 if url.startswith("https://") else 0
    features["www_count"] = url.lower().count("www")

    features["slash_count"] = url.count("/")
    path = url.split("//")[-1].split("/", 1)
    features["path_length"] = len(path[1]) if len(path) > 1 else 0
    features["question_mark"] = url.count("?")
    features["equal_count"] = url.count("=")
    features["digit_count"] = sum(char.isdigit() for char in url)
    features["digit_ratio"] = features["digit_count"] / len(url) if len(url) > 0 else 0
    keywords = ["login", "verify", "account", "update", "password", "bank"]
    features["suspicious_keyword_count"] = sum(word in url.lower() for word in keywords)

    return features

url = input("Enter a URL to analyse: ")

features = extract_features(url)

print("\nExtracted Features:")
print(features)

print("\n--- Feature Extraction Testing ---")

test_urls = [
    "https://google.com",
    "http://example.com/login",
    "https://192.168.1.1/admin",
    "https://secure-login123.com/verify?user=123"
]

for test_url in test_urls:
    print("\nURL:", test_url)
    print(extract_features(test_url))


def load_dataset():

    with open("urls.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            print(row)
load_dataset()

import pandas as pd

train_data = pd.read_csv("train.csv")

print("\nDataset Preview:")
print(train_data.head())

print("\nDataset Columns:")
print(train_data.columns)

print("\nDataset Shape:")
print(train_data.shape)

print("\nLabel Distribution:")
print(train_data["label"].value_counts())

# Prepare data for machine learning
X = train_data["text"]
y = train_data["label"]

print("\nData prepared for training.")
print("Features (URLs):", len(X))
print("Labels:", len(y))