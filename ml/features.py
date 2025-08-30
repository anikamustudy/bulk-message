import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import StandardScaler

class TextFeaturizer:
    def __init__(self):
        self.vec = TfidfVectorizer(max_features=2000, ngram_range=(1,2))

    def fit(self, texts):
        self.vec.fit(texts)
        return self

    def transform(self, texts):
        return self.vec.transform(texts)

    def fit_transform(self, texts):
        return self.vec.fit_transform(texts)

class ContactFeaturizer:
    """
    Simple numeric features from contact meta:
      engagement, last_interaction_days, (optional other numeric features)
    """
    def __init__(self, cols=None):
        self.cols = cols or ["engagement", "last_interaction_days"]
        self.scaler = StandardScaler()

    def fit(self, df):
        X = df[self.cols].fillna(0.0).to_numpy(dtype=float)
        self.scaler.fit(X)
        return self

    def transform(self, df):
        X = df[self.cols].fillna(0.0).to_numpy(dtype=float)
        return self.scaler.transform(X)
