import streamlit as st
import joblib
import numpy as np
import pandas as pd
from urllib.parse import urlparse, parse_qs

# Try to import youtube_comment_downloader with fallback
try:
    from youtube_comment_downloader import YoutubeCommentDownloader
    USE_DOWNLOADER = True
except ImportError:
    st.warning("youtube-comment-downloader not installed. Using sample data mode.")
    USE_DOWNLOADER = False
    SAMPLE_COMMENTS = [
        "This video is amazing! I love it so much! ❤️",
        "Not bad, but could be better",
        "I hate this content, it's terrible 😡",
        "Very informative, thanks for sharing",
        "Meh, it's okay I guess",
        "The best tutorial I've ever seen! 😊"
    ]

# Load model, vectorizer, label encoder
model = joblib.load("sentiment_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")
le_sentiment = joblib.load('label_encoder.pkl')

# Prediction function
def predict_sentiment(text, model, vectorizer, le):
    X = vectorizer.transform([text])
    probs = model.predict_proba(X)[0]
    max_index = np.argmax(probs)
    sentiment = model.classes_[max_index]
    confidence = probs[max_index]
    # Decode numeric sentiment to string if needed
    if isinstance(sentiment, (np.integer, int)):
        sentiment = le.inverse_transform([sentiment])[0]
    return sentiment, confidence

# Sub-emotion mapper
def map_emotion_from_sentiment(sentiment, confidence):
    confidence *= 100
    sentiment = str(sentiment).lower()  # Ensure sentiment is string
    
    if sentiment == 'positive':
        if confidence >= 90:
            return '😇 Sacred'
        elif confidence >= 75:
            return '😊 Joy'
        elif confidence >= 60:
            return '❤️ Love'
        else:
            return '🙂 Happy'
    elif sentiment == 'negative':
        if confidence >= 90:
            return '😡 Anger'
        elif confidence >= 75:
            return '💢 Hate'
        elif confidence >= 60:
            return '😠 Critical'
        else:
            return '😞 Sad'
    else:
        return '😐 Neutral'

# UI Config
st.set_page_config(page_title="YouTube Comment Sentiment Analyzer", layout="wide")
st.title("📺 YouTube Comment Sentiment & Emotion Classifier")
st.markdown("Analyze YouTube comments or any text input for sentiment and emotion.")

# Create tabs for different input methods
tab1, tab2 = st.tabs(["YouTube Comments Analysis", "Text Input Analysis"])

with tab1:
    # YouTube URL input section
    st.subheader("YouTube Video Analysis")
    video_url = st.text_input("🔗 Enter YouTube Video URL", key="youtube_url")
    use_sample = st.checkbox("Use sample data (for testing)", value=not USE_DOWNLOADER, key="use_sample")

    if st.button("Analyze YouTube Comments", key="analyze_yt"):
        comments = []
        
        if use_sample or not USE_DOWNLOADER:
            st.info("Using sample comments for demonstration")
            for text in SAMPLE_COMMENTS:
                sentiment, confidence = predict_sentiment(text, model, vectorizer, le_sentiment)
                sub_emotion = map_emotion_from_sentiment(sentiment, confidence)
                
                comments.append({
                    "Comment": text,
                    "Primary Sentiment": str(sentiment).capitalize(),  # Ensure string
                    "Secondary Emotion": sub_emotion,
                    "Confidence (%)": round(confidence * 100, 2)
                })
        else:
            if video_url.strip() == "":
                st.warning("Please enter a valid YouTube video URL.")
                st.stop()
            
            try:
                downloader = YoutubeCommentDownloader()
                
                # Extract video ID from URL
                parsed = urlparse(video_url)
                if parsed.hostname == 'youtu.be':
                    video_id = parsed.path[1:]
                elif parsed.hostname in ('www.youtube.com', 'youtube.com'):
                    if parsed.path == '/watch':
                        video_id = parse_qs(parsed.query)['v'][0]
                    elif parsed.path.startswith('/embed/'):
                        video_id = parsed.path.split('/')[2]
                    elif parsed.path.startswith('/v/'):
                        video_id = parsed.path.split('/')[2]
                
                st.info(f"Analyzing comments for video ID: {video_id}")
                
                for comment in downloader.get_comments_from_url(video_url):
                    text = comment.get("text", "")
                    if text.strip():  # Only process non-empty comments
                        sentiment, confidence = predict_sentiment(text, model, vectorizer, le_sentiment)
                        sub_emotion = map_emotion_from_sentiment(sentiment, confidence)
                        
                        comments.append({
                            "Comment": text,
                            "Primary Sentiment": str(sentiment).capitalize(),  # Ensure string
                            "Secondary Emotion": sub_emotion,
                            "Confidence (%)": round(confidence * 100, 2)
                        })
                    
                    if len(comments) >= 100:  # Limit to 100 comments for demo
                        break

            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.info("Falling back to sample data")
                for text in SAMPLE_COMMENTS:
                    sentiment, confidence = predict_sentiment(text, model, vectorizer, le_sentiment)
                    sub_emotion = map_emotion_from_sentiment(sentiment, confidence)
                    
                    comments.append({
                        "Comment": text,
                        "Primary Sentiment": str(sentiment).capitalize(),
                        "Secondary Emotion": sub_emotion,
                        "Confidence (%)": round(confidence * 100, 2)
                    })

        if comments:
            df = pd.DataFrame(comments)
            st.success(f"✅ Analyzed {len(df)} comments successfully!")
            
            # Display the DataFrame with both sentiment and emotion
            st.dataframe(df)
            
            # Visualizations
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Primary Sentiment Distribution")
                sentiment_counts = df['Primary Sentiment'].value_counts()
                st.bar_chart(sentiment_counts)
            
            with col2:
                st.subheader("Emotion Distribution")
                emotion_counts = df['Secondary Emotion'].value_counts()
                st.bar_chart(emotion_counts)

with tab2:
    # Text input analysis section
    st.subheader("Text Input Analysis")
    user_text = st.text_area("✍️ Enter your text to analyze", height=150, 
                           placeholder="Type or paste your text here...")
    
    if st.button("Analyze Text", key="analyze_text"):
        if user_text.strip() == "":
            st.warning("Please enter some text to analyze.")
        else:
            sentiment, confidence = predict_sentiment(user_text, model, vectorizer, le_sentiment)
            sub_emotion = map_emotion_from_sentiment(sentiment, confidence)
            
            result = {
                "Text": user_text,
                "Primary Sentiment": str(sentiment).capitalize(),
                "Secondary Emotion": sub_emotion,
                "Confidence (%)": round(confidence * 100, 2)
            }
            
            st.success("✅ Analysis Complete!")
            
            # Display result in a nice box
            st.subheader("Analysis Results")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Primary Sentiment", result["Primary Sentiment"])
            
            with col2:
                st.metric("Secondary Emotion", result["Secondary Emotion"])
            
            with col3:
                st.metric("Confidence", f"{result['Confidence (%)']}%")
            
            # Show the original text
            with st.expander("View Original Text"):
                st.write(user_text)