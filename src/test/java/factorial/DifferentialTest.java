package factorial;

import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Test;

// Differential testing: compare an implementation with the reference, or with the other implementation, on every
// input of a range.
class DifferentialTest {

    @Test
    void recursiveAgreesWithReference() {
        for (int n = 0; n <= 20; n++) {
            assertEquals(Reference.fact(n).longValue(), Recursive.fact(n), "n = " + n);
        }
    }

    @Test
    void tableAgreesWithReference() {
        for (int n = 0; n <= 20; n++) {
            assertEquals(Reference.fact(n).longValue(), Table.fact(n), "n = " + n);
        }
    }

    @Test
    void tableAgreesWithRecursive() {
        for (int n = 0; n <= 20; n++) {
            assertEquals(Recursive.fact(n), Table.fact(n), "n = " + n);
        }
    }
}
