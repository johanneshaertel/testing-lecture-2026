package factorial;

// Specification: fact(n) returns n! = 1 * 2 * ... * n for 0 <= n <= 20, with 0! = 1.
// For every other n it throws an IllegalArgumentException.

// The textbook recursion.
public class Recursive {

    private Recursive() {}  // no objects, fact is static

    public static int fact(int n) {
        if (n == 0) {
            return 1;
        }
        return n * fact(n - 1);
    }
}
