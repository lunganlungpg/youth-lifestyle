package youthlifestyle

/** One example of every function. */
fun main() {
    println("change points: ${change(0.72, 0.5).points}")
    println("change relative: ${change(0.72, 0.5).relative}")
    println("people: ${people(0.75, 1474000000.0)}")
    println("wilson low: ${wilson(0.65, 121.0).low}")
    println("wilson high: ${wilson(0.65, 121.0).high}")
    println("difference low: ${difference(0.34, 14384.0, 0.3, 8211.0).low}")
    println("difference high: ${difference(0.34, 14384.0, 0.3, 8211.0).high}")
}
