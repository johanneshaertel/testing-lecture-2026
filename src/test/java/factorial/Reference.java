package factorial;

import java.math.BigInteger;

// The reference: slow and obvious. A BigInteger never overflows, so every value is exact.
// It follows the specification: n! for 0 <= n <= 20, an IllegalArgumentException for every other n.
public class Reference {

    private Reference() {}  // no objects, fact is static

    public static BigInteger fact(int n) {
        if (n < 0 || n > 20) {
            throw new IllegalArgumentException("n out of range: " + n);
        }
        BigInteger result = BigInteger.ONE;
        for (int i = 2; i <= n; i++) {
            result = result.multiply(BigInteger.valueOf(i));
        }
        return result;
    }
}
