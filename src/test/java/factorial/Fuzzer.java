package factorial;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;
import java.util.function.IntFunction;
import java.util.function.Predicate;
import java.util.function.ToIntFunction;

// A small fuzzer: the machine picks the inputs, and two oracles judge each answer.
//   property    fact returns a value or throws an IllegalArgumentException; it needs no reference
//   reference   fact gives the same answer as the reference, a value or an IllegalArgumentException
// Two strategies from The Fuzzing Book (Zeller et al., https://www.fuzzingbook.org/):
//   random      any int (chapter "Fuzzing: Breaking Things with Random Inputs")
//   mutation    an input from our example tests, changed a little (chapter "Mutation-Based Fuzzing")
//
//   java -cp target/classes:target/test-classes factorial.Fuzzer random mutation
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

    // Any other exception is a bug, for example a StackOverflowError.
    static boolean property(String outcome) {
        return outcome.matches("-?[0-9]+") || outcome.equals("IllegalArgumentException");
    }

    public static void main(String[] args) {
        for (String strategy : args.length > 0 ? args : new String[] {"random", "mutation"}) {
            ToIntFunction<Random> pick = switch (strategy) {
                case "random" -> Fuzzer::random;
                case "mutation" -> Fuzzer::mutate;
                default -> throw new IllegalArgumentException("unknown strategy: " + strategy);
            };
            fuzz(strategy, pick, "Recursive", Recursive::fact);
            fuzz(strategy, pick, "Table", Table::fact);
        }
    }

    // Runs fact on TRIES inputs and reports, for each oracle, how many answers it rejects.
    static void fuzz(String strategy, ToIntFunction<Random> pick, String name, IntFunction<Object> fact) {
        Random random = new Random(2026);
        List<Integer> inputs = new ArrayList<>();
        List<String> outcomes = new ArrayList<>();
        for (int i = 0; i < TRIES; i++) {
            int n = pick.applyAsInt(random);
            inputs.add(n);
            outcomes.add(Answers.run(fact, n));
        }
        report(strategy, name, "property", inputs, i -> property(outcomes.get(i)));
        report(strategy, name, "reference", inputs, i -> outcomes.get(i).equals(Answers.run(Reference::fact, inputs.get(i))));
    }

    static void report(String strategy, String name, String oracle, List<Integer> inputs, Predicate<Integer> ok) {
        List<Integer> failing = new ArrayList<>();
        for (int i = 0; i < inputs.size(); i++) if (!ok.test(i)) failing.add(inputs.get(i));
        List<Integer> first = failing.stream().distinct().limit(3).toList();
        System.out.printf("%-8s  %-9s  %-9s  %4d of %d tries fail%s%n", strategy, name, oracle, failing.size(), inputs.size(),
            failing.isEmpty() ? "" : "   first: " + first.toString().replaceAll("[\\[\\]]", ""));
    }
}
