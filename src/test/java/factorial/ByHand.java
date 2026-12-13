package factorial;

// Tests without a framework: each check is a boolean, and main reports the result.
public class ByHand {

    public static void main(String[] args) {
        boolean zero = Recursive.fact(0) == 1;
        boolean five = Recursive.fact(5) == 120;
        boolean twenty = Recursive.fact(20) == 2432902008176640000L;
        if (zero && five && twenty) {
            System.out.println("succeeded");
        } else {
            System.out.println("failed: zero " + zero + ", five " + five + ", twenty " + twenty);
        }
    }
}
