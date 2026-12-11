"""Parallel Cellular Genetic Algorithm for assigning jobs to machines."""

from concurrent.futures import ThreadPoolExecutor
from random import Random

JOB_TIMES = [6, 3, 8, 5, 7, 4, 9, 2, 6, 5, 3, 8]


def makespan(schedule, machine_count):
    loads = [0] * machine_count
    for job, machine in enumerate(schedule):
        loads[machine] += JOB_TIMES[job]
    return max(loads)


def improve(schedule, rng, machine_count):
    child = schedule[:]
    job = rng.randrange(len(child))
    choices = [machine for machine in range(machine_count) if machine != child[job]]
    child[job] = rng.choice(choices)
    return child


def optimize(cell_count=24, machine_count=3, iterations=100, seed=31):
    rng = Random(seed)
    cells = [[rng.randrange(machine_count) for _ in JOB_TIMES]
             for _ in range(cell_count)]
    best = min(cells, key=lambda cell: makespan(cell, machine_count))[:]

    for iteration in range(iterations):
        snapshot = [cell[:] for cell in cells]
        seeds = [rng.randrange(1_000_000_000) for _ in range(cell_count)]

        def update_cell(item):
            index, local_seed = item
            local_rng = Random(local_seed)
            neighbors = [snapshot[(index - 1) % cell_count],
                         snapshot[index],
                         snapshot[(index + 1) % cell_count]]
            parent = min(neighbors, key=lambda cell: makespan(cell, machine_count))
            candidate = improve(parent, local_rng, machine_count)
            return min([snapshot[index], parent, candidate],
                       key=lambda cell: makespan(cell, machine_count))[:]

        with ThreadPoolExecutor(max_workers=min(4, cell_count)) as pool:
            cells = list(pool.map(update_cell, enumerate(seeds)))
        candidate = min(cells, key=lambda cell: makespan(cell, machine_count))
        if makespan(candidate, machine_count) < makespan(best, machine_count):
            best = candidate[:]

    loads = [0] * machine_count
    for job, machine in enumerate(best):
        loads[machine] += JOB_TIMES[job]
    return best, loads, makespan(best, machine_count)


if __name__ == "__main__":
    schedule, loads, total_time = optimize()
    print("Machine assignment by job:", schedule)
    print("Workload per machine:", loads)
    print("Makespan:", total_time)
