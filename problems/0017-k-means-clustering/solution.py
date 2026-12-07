import numpy as np
def k_means_clustering(points: list[tuple[float, ...]], k: int, initial_centroids: list[tuple[float, ...]], max_iterations: int) -> list[tuple[float, ...]]:
    X = np.array(points)
    centroids = [np.array(c, dtype=float) for c in initial_centroids]
    for _ in range(max_iterations):
        clusters = {i: [] for i in range(k)}
        for x in X:
            distances = [np.linalg.norm(x - centroid) for centroid in centroids]
            closest_idx = int(np.argmin(distances))
            clusters[closest_idx].append(x)
        new_centroids = []
        for i in range(k):
            cluster_points = clusters[i]
            if len(cluster_points) > 0:
                new_center = np.mean(cluster_points, axis=0)
            else:
                new_center = centroids[i]
            new_centroids.append(new_center)
        if all(np.allclose(c_old, c_new) for c_old, c_new in zip(centroids, new_centroids)):
            centroids = new_centroids
            break
        centroids = new_centroids
    final_centroids = [tuple(float(val) for val in centroid) for centroid in centroids]
    return final_centroids