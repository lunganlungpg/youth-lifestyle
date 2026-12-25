"""Change of a share over time, and what it means in people."""


def change(before, after):
    """Change of a share in two ways: in points and relative to the start.

    From 0.72 to 0.50 is -0.22 (22 percentage points) and -0.31 (31 percent).
    """
    if not 0 < before <= 1 or not 0 <= after <= 1:
        raise ValueError("need 0 < before <= 1 and 0 <= after <= 1")
    return after - before, after / before - 1


def people(rate_per_100000, population):
    """Number of people behind a rate per 100,000."""
    if rate_per_100000 < 0 or population < 0:
        raise ValueError("numbers must not be negative")
    return rate_per_100000 / 100_000 * population
