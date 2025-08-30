from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report
from .features import TextFeaturizer

def train_message_classifier(train_df):
    """
    train_df columns: text, label  (labels in {promotional, informational, personal})
    """
    texts = train_df["text"].astype(str).tolist()
    labels = train_df["label"].astype(str).tolist()

    vec = TextFeaturizer().vec  # use raw vectorizer to place in Pipeline
    clf = LinearSVC()

    pipe = Pipeline([
        ("tfidf", vec),
        ("clf", clf)
    ])
    pipe.fit(texts, labels)
    return pipe

def evaluate_classifier(pipe, df):
    y_true = df["label"].astype(str).tolist()
    y_pred = pipe.predict(df["text"].astype(str).tolist())
    return classification_report(y_true, y_pred, zero_division=0)

def predict_class(pipe, message_text, fallback="informational"):
    try:
        return pipe.predict([str(message_text)])[0]
    except Exception:
        return fallback
