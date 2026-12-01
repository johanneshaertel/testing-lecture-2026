package factorial;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

import org.junit.jupiter.api.Test;

// Example tests, chosen by partitions and boundaries.
//   partition n < 0          rejected    boundary -1
//   partition 0 <= n <= 20   n!          boundaries 0 and 20, and 5 from the middle
//   partition n > 20         rejected    boundary 21
class TableTest {

    @Test
    void minusOne() {
        assertThrows(IllegalArgumentException.class, () -> Table.fact(-1));
    }

    @Test
    void zero() {
        assertEquals(1, Table.fact(0));
    }

    @Test
    void five() {
        assertEquals(120, Table.fact(5));
    }

    @Test
    void twenty() {
        assertEquals(2432902008176640000L, Table.fact(20));
    }

    @Test
    void twentyOne() {
        assertThrows(IllegalArgumentException.class, () -> Table.fact(21));
    }
}
