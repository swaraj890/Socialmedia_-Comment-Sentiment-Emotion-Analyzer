# Socialmedia_-Comment-Sentiment-Emotion-Analyzer
web app that fetches YouTube video comments and classifies them into primary sentiments  (Positive, Negative, Neutral) along with secondary emotions  (Joy, Anger, Love, Sadness, etc.)

# 📺 YouTube Comment Sentiment & Emotion Analyzer  

A **Streamlit-powered web app** that fetches YouTube video comments and classifies them into **primary sentiments** (Positive, Negative, Neutral) along with **secondary emotions** (Joy, Anger, Love, Sadness, etc.).  

# DEMO 
https://drive.google.com/file/d/1jYaKWrNo5KEZz8J35bkOqMqej44BJeO_/view?usp=sharing

The app uses a **trained ML model (TF-IDF + Classifier)** with pre-saved artifacts (`sentiment_model.pkl`, `tfidf_vectorizer.pkl`, `label_encoder.pkl`) and supports both **real YouTube comments** and **sample comments** (for offline mode).  

---

## 📌 Motivation  
YouTube is one of the largest social platforms where people freely express their opinions. Analyzing sentiments in comments helps:  
- Content creators understand audience engagement.  
- Businesses monitor brand reputation.  
- Researchers study online discourse and trends.  

---

## ⚙️ Tech Stack  
- **Frontend**: Streamlit (interactive web app)  
- **ML/AI**: Scikit-learn, TF-IDF, Logistic Regression/Classifier  
- **Data Handling**: Pandas, NumPy  
- **YouTube Integration**: `youtube-comment-downloader` (fetch comments)  
- **Model Files**:  
  - `sentiment_model.pkl` – Trained sentiment classifier  
  - `tfidf_vectorizer.pkl` – TF-IDF vectorizer  
  - `label_encoder.pkl` – Label encoder for sentiments  

---

## 📂 Project Structure  

## 📂 Project Structure  
- sentiment_analysis/- 
- │── app.py # Main Streamlit app
- │── app1.py # Alternative app / experiments
- │── test.py # Testing utilities
- │── sentiment_model.pkl # Trained ML sentiment model
- │── tfidf_vectorizer.pkl # TF-IDF vectorizer
- │── label_encoder.pkl # Label encoder for classes
- │── model.pkl # (Optional) extra model


## 🎯 Features  
- ✅ Enter a **YouTube video link** and fetch top comments  
- ✅ Classify each comment into **Positive, Negative, or Neutral**  
- ✅ Map confidence levels into **sub-emotions (Joy, Love, Anger, Hate, Sadness, etc.)**  
- ✅ **Sample comment mode** for testing without YouTube API  
- ✅ View **interactive charts** of sentiment & emotion distribution  
- ✅ Download and explore analyzed comments in table format  
