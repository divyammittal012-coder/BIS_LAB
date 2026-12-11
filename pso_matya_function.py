"""Particle Swarm Optimization for the two-variable Matyas function."""

from random import Random


def objective(position):
    x, y = position
    return 0.26 * (x * x + y * y) - 0.48 * x * y


def solve(particle_count=30, iterations=150, inertia=0.7,
          cognitive=1.5, social=1.5, bound=10.0, seed=11):
    rng = Random(seed)
    positions = [[rng.uniform(-bound, bound) for _ in range(2)]
                 for _ in range(particle_count)]
    velocities = [[rng.uniform(-1, 1) for _ in range(2)]
                  for _ in range(particle_count)]
    personal_best = [point[:] for point in positions]
    global_best = min(personal_best, key=objective)[:]

    for _ in range(iterations):
        for i in range(particle_count):
            if objective(positions[i]) < objective(personal_best[i]):
                personal_best[i] = positions[i][:]
        global_best = min(personal_best, key=objective)[:]

        for i in range(particle_count):
            for dimension in range(2):
                r1, r2 = rng.random(), rng.random()
                velocities[i][dimension] = (
                    inertia * velocities[i][dimension]
                    + cognitive * r1 * (personal_best[i][dimension] - positions[i][dimension])
                    + social * r2 * (global_best[dimension] - positions[i][dimension])
                )
                positions[i][dimension] += velocities[i][dimension]
                positions[i][dimension] = max(-bound, min(bound, positions[i][dimension]))

    return global_best, objective(global_best)


if __name__ == "__main__":
    point, value = solve()
    print("Best point:", tuple(round(v, 5) for v in point))
    print("Matyas value:", round(value, 8))
