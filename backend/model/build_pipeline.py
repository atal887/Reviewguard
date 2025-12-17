import sys
import os
import pickle

# --- ADD BACKEND ROOT TO PYTHONPATH ---
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

print("Using BASE_DIR:", BASE_DIR)

# Now import from utils
from utils.review_pipeline import ReviewPipeline

# Load the vectorizers and model (paths relative to model/)
tfidf1 = pickle.load(open(os.path.join(BASE_DIR, "model", "tfidf1_vectorizer.pkl"), "rb"))
tfidf2 = pickle.load(open(os.path.join(BASE_DIR, "model", "tfidf2_vectorizer.pkl"), "rb"))
count = pickle.load(open(os.path.join(BASE_DIR, "model", "count_vectorizer.pkl"), "rb"))
hasher = pickle.load(open(os.path.join(BASE_DIR, "model", "hashing_vectorizer.pkl"), "rb"))
model = pickle.load(open(os.path.join(BASE_DIR, "model", "best_model_final_90.pkl"), "rb"))

pipeline = ReviewPipeline(
    tfidf1=tfidf1,
    tfidf2=tfidf2,
    count=count,
    hasher=hasher,
    model=model
)

# Save new pipeline.pkl
with open(os.path.join(BASE_DIR, "model", "pipeline.pkl"), "wb") as f:
    pickle.dump(pipeline, f)

print("🎉 New pipeline.pkl saved successfully!")
