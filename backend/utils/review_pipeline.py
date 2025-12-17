class ReviewPipeline:
    def __init__(self, tfidf1, tfidf2, count, hasher, model):
        self.tfidf1 = tfidf1
        self.tfidf2 = tfidf2
        self.count = count
        self.hasher = hasher
        self.model = model

    def transform(self, texts):
        X1 = self.tfidf1.transform(texts)
        X2 = self.tfidf2.transform(texts)
        X3 = self.count.transform(texts)
        X4 = self.hasher.transform(texts)

        from scipy.sparse import hstack
        return hstack([X1, X2, X3, X4])

    def predict(self, texts):
        X = self.transform(texts)
        return self.model.predict(X)

    def predict_proba(self, texts):
        X = self.transform(texts)
        return self.model.predict_proba(X)
