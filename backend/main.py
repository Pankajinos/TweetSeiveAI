from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
import pandas as pd
import re
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
import io
from fastapi.middleware.cors import CORSMiddleware

# Initialize FastAPI app
app = FastAPI()

# Add CORS middleware to allow the frontend to communicate with the backend
origins = [
    "http://127.0.0.1",
    "http://localhost",
    "http://127.0.0.1:3000",
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins (easy for dev)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Data Preparation (Mock Datasets) ---
# In a real-world scenario, you would load these from CSVs or a database.
# Here, we use a dictionary to simulate different categories.

# Embedded CSV data as a string
df = pd.read_csv("tweet_master_dataset.csv")
datasets = {
    "food": df[df["category"] == "food"]["tweet"],
    "education": df[df["category"] == "education"]["tweet"],
    "travel": df[df["category"] == "travel"]["tweet"],
    "technology": df[df["category"] == "technology"]["tweet"],
    "politics": df[df["category"] == "politics"]["tweet"],
    "entertainment": df[df["category"] == "entertainment"]["tweet"],
    "sports": df[df["category"] == "sports"]["tweet"],
    "business": df[df["category"] == "business"]["tweet"],
    "nature": df[df["category"] == "nature"]["tweet"],
    "health": df[df["category"] == "health"]["tweet"],
}


NUM_CLUSTERS = 6
# A mock of NLTK stopwords since we don't need a heavy library for this simple demo
stop_words = {
    "the",
    "a",
    "an",
    "is",
    "it",
    "to",
    "for",
    "with",
    "in",
    "and",
    "of",
    "on",
}


# --- Analysis Functions (Simplified Logic) ---
def analyze_sentiment(tweet):
    """Performs a simple sentiment analysis based on keywords."""
    positive_keywords = [
        "great",
        "amazing",
        "love",
        "fantastic",
        "superb",
        "inspiring",
        "beautiful",
        "peaceful",
        "stunning",
    ]
    negative_keywords = [
        "disaster",
        "ruin",
        "scandal",
        "criticism",
        "controversy",
        "worried",
        "unhappy",
    ]
    tweet_lower = tweet.lower()
    positive_score = sum(1 for word in positive_keywords if word in tweet_lower)
    negative_score = sum(1 for word in negative_keywords if word in tweet_lower)
    if positive_score > negative_score:
        return "Positive"
    elif negative_score > positive_score:
        return "Negative"
    else:
        return "Neutral"


def bot_detection(tweet):
    """Performs a simplified bot detection based on heuristics."""
    if (
        len(tweet) < 20
        or len(re.findall(r"#", tweet)) > 3
        or len(re.findall(r"http", tweet)) > 1
    ):
        return "High"
    return "Low"


def misinformation_detection(tweet):
    """Performs a basic misinformation check based on keywords."""
    misinformation_keywords = [
        "fake news",
        "unverified claim",
        "hoax",
        "false claim",
        "not true",
    ]
    if any(keyword in tweet.lower() for keyword in misinformation_keywords):
        return "Possible Misinformation"
    return "Low Risk"


def extract_hashtags(text):
    """Extracts and returns all hashtags from a tweet as a list."""
    text = str(text)
    hashtags = re.findall(r"#(\w+)", text)
    return " ".join(hashtags).lower()


# --- API Endpoints ---
class AnalyzeRequest(BaseModel):
    category: str


class ClusterAnalyzeRequest(BaseModel):
    tweets: List[str]


@app.post("/analyze")
def analyze_tweets_endpoint(request: AnalyzeRequest):
    selected_category = request.category
    if selected_category not in datasets:
        raise HTTPException(status_code=404, detail="Category not found")

    tweets_list = datasets[selected_category]
    preprocessed_hashtags = [extract_hashtags(tweet) for tweet in tweets_list]

    if len(preprocessed_hashtags) < NUM_CLUSTERS or all(
        not h for h in preprocessed_hashtags
    ):
        raise HTTPException(
            status_code=400, detail="Not enough hashtag data to create clusters."
        )

    vectorizer = TfidfVectorizer(max_features=1000)
    X = vectorizer.fit_transform(preprocessed_hashtags)
    kmeans = KMeans(n_clusters=NUM_CLUSTERS, random_state=42, n_init="auto")
    kmeans.fit(X)
    cluster_labels = kmeans.labels_

    clusters = [[] for _ in range(NUM_CLUSTERS)]
    for i, tweet in enumerate(tweets_list):
        clusters[cluster_labels[i]].append(tweet)

    cluster_data = []
    print("Formed clusters:", clusters)
    for i, cluster in enumerate(clusters):
        if cluster:
            all_hashtags_in_cluster = []
            for tweet in cluster:
                hashtags = re.findall(r"#(\w+)", str(tweet))
                all_hashtags_in_cluster.extend([h.lower() for h in hashtags])
            hashtag_counts = Counter(all_hashtags_in_cluster)
            top_hashtags = hashtag_counts.most_common(10)

            cluster_data.append(
                {
                    "id": i,
                    "count": len(cluster),
                    "top_hashtags": top_hashtags,
                    "tweets": cluster,
                }
            )
    return {"clusters": cluster_data}


@app.post("/analyze-cluster")
def analyze_cluster_endpoint(request: ClusterAnalyzeRequest):
    cluster_tweets = request.tweets

    sentiment_counts = {"Positive": 0, "Negative": 0, "Neutral": 0}
    bot_risk_counts = {"High": 0, "Low": 0}
    misinformation_counts = {"Possible Misinformation": 0, "Low Risk": 0}

    for tweet in cluster_tweets:
        sentiment = analyze_sentiment(tweet)
        bot_risk = bot_detection(tweet)
        misinformation_risk = misinformation_detection(tweet)

        sentiment_counts[sentiment] += 1
        bot_risk_counts[bot_risk] += 1
        misinformation_counts[misinformation_risk] += 1

    return {
        "sentiment": sentiment_counts,
        "bot_risk": bot_risk_counts,
        "misinformation": misinformation_counts,
        "total_tweets": len(cluster_tweets),
    }
