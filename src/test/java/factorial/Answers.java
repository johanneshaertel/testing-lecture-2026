package factorial;

import java.util.Iterator;
import java.util.List;
import java.util.Scanner;
import java.util.function.IntFunction;

// Print the answer of fact for each input next to the reference. The slides and the coverage pictures run it.
//   java -cp target/classes:target/test-classes factorial.Answers 13 -1        inputs for Recursive
//   java -cp target/classes:target/test-classes factorial.Answers table 17     the word "table" switches to Table
//   java -cp target/classes:target/test-classes factorial.Answers              type the inputs, one or more per line
public class Answers {

    public static void main(String[] args) {
        Iterator<String> words = args.length > 0 ? List.of(args).iterator() : new Scanner(System.in);
        if (args.length == 0) System.out.println("Type inputs. The words table and recursive switch the implementation.");
        String name = "Recursive";
        IntFunction<Object> fact = Recursive::fact;
        while (words.hasNext()) {
            String word = words.next();
            if (word.equals("recursive")) { name = "Recursive"; fact = Recursive::fact; continue; }
            if (word.equals("table")) { name = "Table"; fact = Table::fact; continue; }
            int n;
            try { n = Integer.parseInt(word); } catch (NumberFormatException e) { System.out.println("not an int: " + word); continue; }
            String got = run(fact, n), expected = run(Reference::fact, n);
            System.out.printf("%s.fact(%d) = %s   reference: %s   %s%n", name, n, got, expected, got.equals(expected) ? "ok" : "WRONG");
        }
    }

    // What fact(n) does: the value it returns, or the name of the exception it throws.
    static String run(IntFunction<Object> fact, int n) {
        try { return String.valueOf(fact.apply(n)); }
        catch (Throwable e) { return e.getClass().getSimpleName(); }
    }
}
