import pickle
import os
from utils.review_pipeline import ReviewPipeline

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
pipeline_path = os.path.join(BASE_DIR, "model", "pipeline.pkl")

with open(pipeline_path, "rb") as f:
    pipeline = pickle.load(f)


def predict_fake_reviews(reviews):
    preds = pipeline.predict(reviews)

    results = []
    for review, p in zip(reviews, preds):
        results.append({
            "review": review,
            "prediction": "fake" if p == "CG" else "genuine"
        })

    return results
