# The same functions as the Python package, in base R.

# Change of a share in points and relative to the start
change <- function(before, after) {
  stopifnot(before > 0, before <= 1, after >= 0, after <= 1)
  c(points = after - before, relative = after / before - 1)
}

people <- function(rate_per_100000, population) rate_per_100000 / 1e5 * population

wilson <- function(p, n, level = 0.95, design_effect = 1) {
  stopifnot(p >= 0, p <= 1, n > 0, design_effect >= 1)
  z <- qnorm(0.5 + level / 2)
  m <- n / design_effect
  centre <- (p + z^2 / (2 * m)) / (1 + z^2 / m)
  half <- z * sqrt(p * (1 - p) / m + z^2 / (4 * m^2)) / (1 + z^2 / m)
  c(low = max(0, min(p, centre - half)), high = min(1, max(p, centre + half)))
}

# Newcombe interval for p1 - p2, two shares from separate samples
difference <- function(p1, n1, p2, n2, level = 0.95) {
  a <- wilson(p1, n1, level)
  b <- wilson(p2, n2, level)
  d <- p1 - p2
  c(low = d - sqrt((p1 - a[["low"]])^2 + (b[["high"]] - p2)^2),
    high = d + sqrt((a[["high"]] - p1)^2 + (p2 - b[["low"]])^2))
}
