import numpy as np
from sklearn.cluster import KMeans
import joblib

coords = np.random.rand(100, 2) * 100

kmeans = KMeans(n_clusters=4)
kmeans.fit(coords)

joblib.dump(kmeans, "models/clustering_model.pkl")
