"""Gene Expression Algorithm for a Traveling Salesman tour.

Each real-valued gene is a key. Gene expression sorts the keys to produce a
valid city permutation before its route distance is evaluated.
"""

from random import Random

CITIES = ["Depot", "A", "B", "C", "D"]
DISTANCE = [
    [0, 10, 15, 20, 25],
    [10, 0, 35, 25, 17],
    [15, 35, 0, 30, 20],
    [20, 25, 30, 0, 12],
    [25, 17, 20, 12, 0],
]


def express_genes(genes):
    """Decode a gene sequence into a valid route by sorting its keys."""
    return sorted(range(len(genes)), key=lambda city: genes[city])


def route_distance(route):
    return sum(DISTANCE[route[i]][route[(i + 1) % len(route)]]
               for i in range(len(route)))


def fitness(genes):
    return route_distance(express_genes(genes))


def crossover(parent_a, parent_b, rng):
    return [parent_a[i] if rng.random() < 0.5 else parent_b[i]
            for i in range(len(parent_a))]


def mutate(genes, rng, rate):
    child = genes[:]
    for i in range(len(child)):
        if rng.random() < rate:
            child[i] = rng.random()
    return child


def solve(population_size=50, generations=150, mutation_rate=0.08, seed=37):
    rng = Random(seed)
    population = [[rng.random() for _ in CITIES] for _ in range(population_size)]
    best = min(population, key=fitness)[:]

    for _ in range(generations):
        next_population = [best[:]]
        while len(next_population) < population_size:
            parent_a = min(rng.sample(population, 3), key=fitness)
            parent_b = min(rng.sample(population, 3), key=fitness)
            child = crossover(parent_a, parent_b, rng)
            child = mutate(child, rng, mutation_rate)
            next_population.append(child)
        population = next_population
        candidate = min(population, key=fitness)
        if fitness(candidate) < fitness(best):
            best = candidate[:]
    route = express_genes(best)
    return route, route_distance(route)


if __name__ == "__main__":
    route, distance = solve()
    closed_route = route + [route[0]]
    print("Expressed tour:", " -> ".join(CITIES[city] for city in closed_route))
    print("Route distance:", distance)
