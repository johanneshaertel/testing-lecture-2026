package factorial;

// Specification: fact(n) returns n! = 1 * 2 * ... * n for 0 <= n <= 20, with 0! = 1.
// For every other n it throws an IllegalArgumentException.

// The fast one: every answer is looked up in a precomputed table.
public class Table {

    static final long[] FACTORIALS = {
        1L, 1L, 2L, 6L, 24L, 120L, 720L, 5040L, 40320L, 362880L,
        3628800L, 39916800L, 479001600L, 6227020800L, 87178291200L,
        1307674368000L, 20922789888000L, 355687482096000L,
        6402373705728000L, 121645100408832000L, 2432902008176640000L };

    private Table() {}  // no objects, fact is static

    public static long fact(int n) {
        if (n < 0 || n >= FACTORIALS.length) {
            throw new IllegalArgumentException("n out of range: " + n);
        }
        return FACTORIALS[n];
    }
}
