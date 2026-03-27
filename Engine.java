interface Checker {
    boolean verify(String input);
}

class StatusChecker implements Checker {
    public boolean verify(String input) {
        // Logic: Return true if the string is not empty
        return input != null && !input.isEmpty();
    }
}

public class Engine {
    public static void main(String[] args) {
        Checker c = new StatusChecker();
        if (args.length > 0) {
            System.out.println(c.verify(args[0]));
        }
    }
}