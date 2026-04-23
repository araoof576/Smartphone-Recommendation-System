import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from textblob import TextBlob

# Load dataset
data_path = "C:\\Users\\wahab\\OneDrive\\Desktop\\Abdul Raoof\\projects\\mobile recommender\\realistic_mobile_dataset_200_rows.xlsx"
data = pd.read_excel(data_path)

# Preprocess
data["OS_Binary"] = data["OS"].apply(lambda x: 1 if x == "iOS" else 0)
features = data[["Price Range", "Performance", "Gaming", "Camera Quality", "Longevity"]]
target = data["OS_Binary"]

# Train model
X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=42)
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

def recommend_mobile(price, os_pref, priority):
    filtered = data[data["Price Range"] <= price]
    if os_pref.lower() == "ios":
        filtered = filtered[filtered["OS"] == "iOS"]
    elif os_pref.lower() == "android":
        filtered = filtered[filtered["OS"] == "Android"]
    if priority in filtered.columns:
        filtered = filtered.sort_values(by=priority, ascending=False)
    recommendations = filtered.head(2)
    return recommendations[["Mobile Name", "Sales Probability"]].to_dict(orient="records")

def analyze_sentiment(text):
    sentiment = TextBlob(text).sentiment.polarity
    if sentiment > 0:
        return "Positive"
    elif sentiment < 0:
        return "Negative"
    else:
        return "Neutral"