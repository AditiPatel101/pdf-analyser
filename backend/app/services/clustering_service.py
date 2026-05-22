import hdbscan
import numpy as np
from typing import List, Dict, Any

class ClusteringService:
    @staticmethod
    def cluster_embeddings(embeddings: List[List[float]], min_cluster_size: int = 2) -> List[int]:
        if not embeddings or len(embeddings) < min_cluster_size:
            return [-1] * len(embeddings)
        X = np.array(embeddings)
        clusterer = hdbscan.HDBSCAN(min_cluster_size=min_cluster_size, metric='euclidean', cluster_selection_method='eom')
        cluster_labels = clusterer.fit_predict(X)
        return cluster_labels.tolist()

    @staticmethod
    def group_questions_by_cluster(questions: List[Dict[str, Any]], cluster_labels: List[int]) -> Dict[int, List[Dict[str, Any]]]:
        clusters = {}
        for q, label in zip(questions, cluster_labels):
            if label not in clusters:
                clusters[label] = []
            clusters[label].append(q)
        return clusters
