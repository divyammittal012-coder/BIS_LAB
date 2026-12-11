"""Cuckoo Search for a grayscale threshold using Otsu's between-class score."""

from math import ceil, gamma, pi, sin
from random import Random

# Example grayscale values; replace this list with pixels from an image.
PIXELS = [22, 28, 35, 39, 43, 47, 50, 53, 57, 61, 68,
          142, 150, 156, 162, 168, 173, 180, 188, 194, 205]


def otsu_score(threshold):
    split = int(round(threshold))
    dark = [pixel for pixel in PIXELS if pixel <= split]
    light = [pixel for pixel in PIXELS if pixel > split]
    if not dark or not light:
        return 0.0
    weight_dark = len(dark) / len(PIXELS)
    weight_light = len(light) / len(PIXELS)
    mean_dark = sum(dark) / len(dark)
    mean_light = sum(light) / len(light)
    return weight_dark * weight_light * (mean_dark - mean_light) ** 2


def levy_step(rng, beta=1.5):
    sigma = (gamma(1 + beta) * sin(pi * beta / 2) /
             (gamma((1 + beta) / 2) * beta * 2 ** ((beta - 1) / 2))) ** (1 / beta)
    u = rng.gauss(0, sigma)
    v = rng.gauss(0, 1)
    return u / (abs(v) ** (1 / beta) + 1e-12)


def search(nest_count=25, iterations=100, discovery_rate=0.25,
           step_size=12.0, seed=23):
    rng = Random(seed)
    nests = [rng.uniform(0, 255) for _ in range(nest_count)]
    best = max(nests, key=otsu_score)

    for _ in range(iterations):
        for i in range(nest_count):
            candidate = max(0.0, min(255.0, nests[i] + step_size * levy_step(rng)))
            chosen = rng.randrange(nest_count)
            if otsu_score(candidate) > otsu_score(nests[chosen]):
                nests[chosen] = candidate

        abandoned = sorted(range(nest_count), key=lambda i: otsu_score(nests[i]))
        for i in abandoned[:ceil(discovery_rate * nest_count)]:
            nests[i] = rng.uniform(0, 255)
        candidate = max(nests, key=otsu_score)
        if otsu_score(candidate) > otsu_score(best):
            best = candidate

    return int(round(best)), otsu_score(best)


if __name__ == "__main__":
    threshold, score = search()
    print("Best grayscale threshold:", threshold)
    print("Between-class score:", round(score, 3))
