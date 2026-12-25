package youthlifestyle

data class Change(val points: Double, val relative: Double)

/** Change of a share in points and relative to the start. */
fun change(before: Double, after: Double): Change {
    require(before > 0 && before <= 1 && after in 0.0..1.0)
    return Change(after - before, after / before - 1)
}

/** Number of people behind a rate per 100,000. */
fun people(ratePer100000: Double, population: Double): Double = ratePer100000 / 100_000 * population
