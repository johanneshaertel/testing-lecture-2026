package factorial;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;

// The first tests: a check computed as a boolean, then the same check with assertEquals.
class FirstTest {

    @Test
    void fiveAsBoolean() {
        boolean passed = Recursive.fact(5) == 120;
        assertTrue(passed);
    }

    @Test
    void five() {
        assertEquals(120, Recursive.fact(5));
    }
}
