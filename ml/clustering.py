import numpy as np
from sklearn.cluster import KMeans
from .features import ContactFeaturizer

def cluster_contacts(contact_meta_df, n_clusters=3):
    """
    Returns labels array aligned with contact_meta_df rows.
    """
    feat = ContactFeaturizer()
    feat.fit(contact_meta_df)
    X = feat.transform(contact_meta_df)
    kmeans = KMeans(n_clusters=n_clusters, n_init=10, random_state=42)
    labels = kmeans.fit_predict(X)
    return labels, kmeans, feat
