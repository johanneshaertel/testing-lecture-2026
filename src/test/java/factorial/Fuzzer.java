package factorial;

import java.util.LinkedHashSet;
import java.util.Random;
import java.util.Set;
import java.util.function.IntFunction;
import java.util.function.ToIntFunction;
import java.util.stream.Collectors;

// A small fuzzer: the machine picks the inputs, and the reference judges each answer.
// Two strategies from The Fuzzing Book (Zeller et al., https://www.fuzzingbook.org/):
//   random     any int (chapter "Fuzzing: Breaking Things with Random Inputs")
//   mutation   an input from our example tests, changed a little (chapter "Mutation-Based Fuzzing")
public class Fuzzer {

    static final int TRIES = 1000;
    static final int[] SEEDS = {-1, 0, 5, 20, 21};  // the inputs of RecursiveTest and TableTest

    static int random(Random random) {
        return random.nextInt();
    }

    static int mutate(Random random) {
        int seed = SEEDS[random.nextInt(SEEDS.length)];
        return switch (random.nextInt(3)) {
            case 0 -> seed + 1 + random.nextInt(5);        // a little larger
            case 1 -> seed - 1 - random.nextInt(5);        // a little smaller
            default -> seed ^ (1 << random.nextInt(32));   // one bit flipped
        };
    }

    public static void main(String[] args) {
        fuzz("random", Fuzzer::random, "Recursive", Recursive::fact);
        fuzz("random", Fuzzer::random, "Table", Table::fact);
        fuzz("mutation", Fuzzer::mutate, "Recursive", Recursive::fact);
        fuzz("mutation", Fuzzer::mutate, "Table", Table::fact);
    }

    static void fuzz(String strategy, ToIntFunction<Random> strategyFn, String name, IntFunction<Object> fact) {
        Random random = new Random(2026);
        int fails = 0;
        Set<Integer> found = new LinkedHashSet<>();  // the failing inputs, in the order found
        for (int i = 0; i < TRIES; i++) {
            int n = strategyFn.applyAsInt(random);
            if (!Jam.run(fact, n).equals(Jam.run(Reference::fact, n))) { fails++; found.add(n); }
        }
        String first = found.stream().limit(4).map(String::valueOf).collect(Collectors.joining(", "));
        System.out.printf("%-8s  %-9s  %4d of %d tries fail%s%n", strategy, name, fails, TRIES, fails == 0 ? "" : "   first: " + first);
    }
}
