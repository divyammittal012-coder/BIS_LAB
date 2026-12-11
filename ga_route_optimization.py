"""Genetic Algorithm for a small delivery-route problem."""

from random import Random

CITIES = ["Depot", "A", "B", "C", "D"]
DISTANCE = [
    [0, 10, 15, 20, 25],
    [10, 0, 35, 25, 17],
    [15, 35, 0, 30, 20],
    [20, 25, 30, 0, 12],
    [25, 17, 20, 12, 0],
]


def route_distance(route):
    """Return the closed-tour length for a permutation of city indexes."""
    return sum(DISTANCE[route[i]][route[(i + 1) % len(route)]] for i in range(len(route)))


def tournament(population, rng, size=3):
    group = rng.sample(population, min(size, len(population)))
    return min(group, key=route_distance)


def ordered_crossover(parent_a, parent_b, rng):
    """Order crossover keeps each city exactly once."""
    left, right = sorted(rng.sample(range(len(parent_a)), 2))
    child = [-1] * len(parent_a)
    child[left : right + 1] = parent_a[left : right + 1]
    remaining = [city for city in parent_b if city not in child]
    for index in range(len(child)):
        if child[index] == -1:
            child[index] = remaining.pop(0)
    return child


def mutate(route, rng):
    result = route[:]
    a, b = rng.sample(range(len(result)), 2)
    result[a], result[b] = result[b], result[a]
    return result


def solve(population_size=50, generations=150, crossover_rate=0.9,
          mutation_rate=0.15, seed=7):
    rng = Random(seed)
    city_indexes = list(range(len(CITIES)))
    population = [rng.sample(city_indexes, len(city_indexes)) for _ in range(population_size)]
    best = min(population, key=route_distance)[:]

    for _ in range(generations):
        next_population = [best[:]]  # Elitism: keep the best route.
        while len(next_population) < population_size:
            parent_a = tournament(population, rng)
            parent_b = tournament(population, rng)
            if rng.random() < crossover_rate:
                child = ordered_crossover(parent_a, parent_b, rng)
            else:
                child = parent_a[:]
            if rng.random() < mutation_rate:
                child = mutate(child, rng)
            next_population.append(child)
        population = next_population
        candidate = min(population, key=route_distance)
        if route_distance(candidate) < route_distance(best):
            best = candidate[:]
    return best, route_distance(best)


if __name__ == "__main__":
    route, distance = solve()
    closed_route = route + [route[0]]
    print("Best route:", " -> ".join(CITIES[city] for city in closed_route))
    print("Route distance:", distance)
