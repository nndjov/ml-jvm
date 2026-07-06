// N.Jovanovic  VI/2026
public class InlineBenchmark {

    private static final int WARMUP = 20_000_000;
    private static final int ITERATIONS = 100_000_000;

    private static volatile long sink = 0;

    public static void main(String[] args) {
        long input = System.nanoTime() & 1023;

        for (int i = 0; i < WARMUP; i++) {
            long x = (i * 1103515245L + input) & 0xFFFFFFFFL;

            sink += smallInlineCandidate(x);
            sink += mediumInlineCandidate(x);
            sink += largeInlineCandidate(x);
        }

        long start = System.nanoTime();

        long sum = 0;

        for (int i = 0; i < ITERATIONS; i++) {
            long x = (i * 1103515245L + input) & 0xFFFFFFFFL;

            sum += smallInlineCandidate(x);
            sum += mediumInlineCandidate(x);
            sum += largeInlineCandidate(x);
        }

        long end = System.nanoTime();

        sink = sum;

        if (sink == Long.MIN_VALUE) {
            System.out.println(sink);
        }

        double timeMs = (end - start) / 1_000_000.0;
        System.out.println(timeMs);
    }

    private static long smallInlineCandidate(long x) {
        return x + 1;
    }

    private static long mediumInlineCandidate(long x) {
        x = x + 1;
        x = x * 3;
        x = x ^ 0x5A5A5A5A;
        x = x + 7;
        return x;
    }

    private static long largeInlineCandidate(long x) {
        x = x + 1;
        x = x * 3;
        x = x ^ 0x5A5A5A5A;
        x = x + 7;
        x = x * 11;
        x = x ^ (x >>> 3);
        x = x + 17;
        x = x * 31;
        x = x ^ (x << 5);
        x = x + 23;
        x = x * 13;
        x = x ^ (x >>> 7);
        return x;
    }
}
