// N.Jovanovic  VI/2026
import java.io.*;
import java.util.*;

public class ExperimentRunner {

    private static final String BENCHMARK = "InlineBenchmark";

    private static final int REPEATS = 10;

    // 5 nivoa
    private static final int[] COMPILE_THRESHOLD = {
            500, 2000, 5000, 10000, 20000
    };

    private static final int[] MAX_INLINE_SIZE = {
            10, 20, 35, 60, 100
    };

    private static final int[] FREQ_INLINE_SIZE = {
            50, 150, 325, 450, 600
    };

    public static void main(String[] args) throws Exception {

        try (PrintWriter out = new PrintWriter(new FileWriter("results.csv"))) {

            out.println("CompileThreshold,MaxInlineSize,FreqInlineSize,Run,Time");

            for (int ct : COMPILE_THRESHOLD) {

                for (int mis : MAX_INLINE_SIZE) {

                    for (int fis : FREQ_INLINE_SIZE) {

                        for (int run = 1; run <= REPEATS; run++) {

                            double time = runBenchmark(ct, mis, fis);

                            out.printf(
                                    Locale.US,
                                    "%d,%d,%d,%d,%.6f%n",
                                    ct,
                                    mis,
                                    fis,
                                    run,
                                    time
                            );

                            System.out.printf(
                                    Locale.US,
                                    "CT=%5d MIS=%3d FIS=%3d Run=%2d Time=%8.3f ms%n",
                                    ct,
                                    mis,
                                    fis,
                                    run,
                                    time
                            );
                        }
                    }
                }
            }
        }

        System.out.println("\nFinished.");
    }

    private static double runBenchmark(
            int compileThreshold,
            int maxInlineSize,
            int freqInlineSize
    ) throws Exception {

        List<String> command = new ArrayList<>();

        command.add("java");
        command.add("-XX:CompileThreshold=" + compileThreshold);
        command.add("-XX:MaxInlineSize=" + maxInlineSize);
        command.add("-XX:FreqInlineSize=" + freqInlineSize);
        command.add(BENCHMARK);

        ProcessBuilder pb = new ProcessBuilder(command);
        pb.redirectErrorStream(true);

        Process process = pb.start();

        String lastLine = null;

        try (BufferedReader reader =
                     new BufferedReader(
                             new InputStreamReader(process.getInputStream()))) {

            String line;

            while ((line = reader.readLine()) != null) {

                if (!line.isBlank()) {
                    lastLine = line.trim();
                }
            }
        }

        if (process.waitFor() != 0)
            throw new RuntimeException("Benchmark - greska.");
        return Double.parseDouble(lastLine);
    }
}
