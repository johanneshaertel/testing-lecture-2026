package factorial;

import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Test;

// A test of the kind a generator writes when it reads the code instead of the specification:
// it asserts whatever the code returns. It passes, and it locks the bug in.
// Written by hand for the lecture, not the output of a specific tool.
class RecordsTheBugTest {

    @Test
    void factorialOf13() {
        assertEquals(1932053504, Recursive.fact(13));
    }
}
