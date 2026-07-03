package inge2.dataflow;

import inge2.dataflow.intervalanalysis.*;
import org.slf4j.Logger;
import soot.*;
import soot.toolkits.graph.ExceptionalUnitGraph;

import java.io.File;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Map;

import static org.slf4j.LoggerFactory.getLogger;

public class IntervalLauncher {
    private final static Logger LOGGER = getLogger(IntervalLauncher.class);

    public static final String INTERVAL_SOOT_PHASE_NAME = "jtp.IntervalAnalysis";

    private static IntervalAnalysis intervalAnalysis;

    public enum IntervalAnalysisType {
        NAIVE, WIDENING, NARROWING
    }

    private static String getSootClassPath() {
        String sootClassPath = System.getProperty("sootClassPath");
        if (sootClassPath == null) {
            String jreRtPath = Paths.get(System.getProperty("java.home"), "lib", "rt.jar").toString();
            String jarPath = Paths.get(System.getProperty("user.dir"), "build", "libs", "Dataflow-1.0-SNAPSHOT.jar").toString();
            sootClassPath = jarPath + File.pathSeparator + jreRtPath;
        }
        System.out.println("SCP: " + sootClassPath);
        return sootClassPath;
    }

    /**
     * Runs the interval analysis on a given target class.
     * The Soot class path is read from the system property "sootClassPath".
     *
     * @param targetClass the target class to analyze.
     */
    public static void analyzeClass(String targetClass, IntervalAnalysisType analysisType) {
        String sootClassPath = IntervalLauncher.getSootClassPath();

        String[] sootArgs = {targetClass, "-cp", sootClassPath, "-f", "J", "-v", "-print-tags", "-p", "jtp.IntervalAnalysis", "on", "-p", "jb", "use-original-names:true", "-p", "jb.ls", "off", "-p", "jb.sils", "off", "-p", "jb.ule", "off", "-p", "jb.cp", "off", "-keep-line-number",};

        IntervalLauncher.main(sootArgs, analysisType);
    }

    public static void main(String[] args, IntervalAnalysisType analysisType) {
        // Reset soot in case we are calling it multiple times.
        G.reset();
        setupIntervalAnalysis(analysisType);
        // Run Soot.
        Main.main(args);
    }

    public static void setupIntervalAnalysis(IntervalAnalysisType analysisType) {
        Pack jtpPack = PackManager.v().getPack("jtp");

        jtpPack.add(new Transform(INTERVAL_SOOT_PHASE_NAME, new BodyTransformer() {
            @Override
            protected void internalTransform(Body body, String s, Map<String, String> map) {
                if ("<init>".equals(body.getMethod().getName())) {
                    // Ignore constructors.
                    return;
                }
                switch (analysisType) {
                    case NAIVE:
                        intervalAnalysis = new IntervalAnalysis(new ExceptionalUnitGraph(body), new IntervalAbstractValueVisitorNaive(new IntervalAbstractState()), false);
                        break;
                    case WIDENING:
                        ArrayList<Integer> breaks = new ArrayList<>(
                                Arrays.asList(
                                        IntervalAbstractValue.NEG_INFINITY, 0, 1, 3, 7, IntervalAbstractValue.POS_INFINITY
                                )
                        );
                        intervalAnalysis = new IntervalAnalysis(new ExceptionalUnitGraph(body), new IntervalAbstractValueVisitorWithWidening(new IntervalAbstractState(), breaks), false);
                        break;
                    case NARROWING:
                        ArrayList<Integer> breaksNarrowing = new ArrayList<>(
                                Arrays.asList(
                                        IntervalAbstractValue.NEG_INFINITY, 0, 1, 3, 7, IntervalAbstractValue.POS_INFINITY
                                )
                        );
                        intervalAnalysis = new IntervalAnalysis(new ExceptionalUnitGraph(body), new IntervalAbstractValueVisitorWithWidening(new IntervalAbstractState(), breaksNarrowing), true);
                        break;
                }
            }
        }));
    }

    public static IntervalAnalysis getCurrentIntervalAnalysis() {
        return intervalAnalysis;
    }
}
