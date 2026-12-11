"""Ant Colony Optimization for choosing warehouse sites for customers."""

from math import hypot
from random import Random, choices

CUSTOMERS = [(1, 1), (2, 8), (7, 2), (8, 8), (5, 5), (3, 4)]
SITES = [(0, 0), (0, 9), (4, 2), (4, 7), (9, 1), (9, 9)]


def distance(a, b):
    return hypot(a[0] - b[0], a[1] - b[1])


def assignment_cost(open_sites):
    return sum(min(distance(customer, SITES[site]) for site in open_sites)
               for customer in CUSTOMERS)


def choose_sites(site_count=2, ant_count=24, iterations=80,
                 alpha=1.0, beta=2.0, evaporation=0.35, deposit=10.0, seed=19):
    rng = Random(seed)
    pheromone = [1.0] * len(SITES)
    best_sites, best_cost = None, float("inf")

    for _ in range(iterations):
        ant_solutions = []
        for _ant in range(ant_count):
            selected = []
            available = list(range(len(SITES)))
            while len(selected) < site_count:
                current_cost = assignment_cost(selected) if selected else None
                weights = []
                for site in available:
                    trial = selected + [site]
                    trial_cost = assignment_cost(trial)
                    if current_cost is None:
                        heuristic = 1.0 / (trial_cost + 1e-9)
                    else:
                        improvement = max(0.0, current_cost - trial_cost)
                        heuristic = (improvement + 1e-9) / (trial_cost + 1e-9)
                    weights.append((pheromone[site] ** alpha) * (heuristic ** beta))
                picked = choices(available, weights=weights, k=1)[0]
                selected.append(picked)
                available.remove(picked)
            cost = assignment_cost(selected)
            ant_solutions.append((selected, cost))
            if cost < best_cost:
                best_sites, best_cost = selected[:], cost

        pheromone = [value * (1.0 - evaporation) for value in pheromone]
        for sites, cost in ant_solutions:
            for site in sites:
                pheromone[site] += deposit / (cost + 1e-9)

    return best_sites, best_cost


if __name__ == "__main__":
    sites, cost = choose_sites()
    print("Open warehouse sites:", [SITES[i] for i in sites])
    print("Total customer distance:", round(cost, 3))
