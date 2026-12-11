"""Grey Wolf Optimizer for clustering a small two-dimensional dataset."""

from random import Random

POINTS = [
    (1.0, 1.0), (1.5, 2.0), (2.0, 1.2),
    (7.0, 1.0), (8.0, 1.5), (7.5, 2.2),
    (4.5, 7.0), (5.2, 8.0), (6.0, 7.3),
]


def cluster_error(wolf, cluster_count):
    centers = [(wolf[i], wolf[i + 1]) for i in range(0, 2 * cluster_count, 2)]
    return sum(min((point[0] - center[0]) ** 2 + (point[1] - center[1]) ** 2
                   for center in centers) for point in POINTS)


def optimize(wolf_count=24, cluster_count=3, iterations=100, seed=29):
    rng = Random(seed)
    low_x, high_x = min(p[0] for p in POINTS), max(p[0] for p in POINTS)
    low_y, high_y = min(p[1] for p in POINTS), max(p[1] for p in POINTS)
    bounds = [(low_x, high_x), (low_y, high_y)] * cluster_count
    wolves = [[rng.uniform(low, high) for low, high in bounds]
              for _ in range(wolf_count)]

    for iteration in range(iterations):
        leaders = sorted(wolves, key=lambda wolf: cluster_error(wolf, cluster_count))[:3]
        alpha, beta, delta = leaders
        a = 2.0 - 2.0 * iteration / max(1, iterations - 1)
        next_wolves = []
        for wolf in wolves:
            updated = []
            for d, (low, high) in enumerate(bounds):
                estimates = []
                for leader in (alpha, beta, delta):
                    r1, r2 = rng.random(), rng.random()
                    coefficient_a = 2 * a * r1 - a
                    coefficient_c = 2 * r2
                    distance_to_leader = abs(coefficient_c * leader[d] - wolf[d])
                    estimates.append(leader[d] - coefficient_a * distance_to_leader)
                updated.append(max(low, min(high, sum(estimates) / 3.0)))
            next_wolves.append(updated)
        wolves = next_wolves

    best = min(wolves, key=lambda wolf: cluster_error(wolf, cluster_count))
    centers = [(round(best[i], 3), round(best[i + 1], 3))
               for i in range(0, len(best), 2)]
    return centers, cluster_error(best, cluster_count)


if __name__ == "__main__":
    centers, error = optimize()
    print("Cluster centers:", centers)
    print("Within-cluster squared error:", round(error, 4))
