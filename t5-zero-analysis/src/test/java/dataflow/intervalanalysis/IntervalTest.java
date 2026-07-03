package dataflow.intervalanalysis;

import inge2.dataflow.IntervalLauncher;
import inge2.dataflow.intervalanalysis.IntervalAbstractState;
import inge2.dataflow.intervalanalysis.IntervalAnalysis;
import org.junit.jupiter.api.Assertions;
import org.junit.jupiter.api.Test;
import soot.Unit;

import java.util.Set;

public class IntervalTest {

    // Assumes unique return.
    Unit findReturnUnit(Set<Unit> units) {
        return units.stream().filter((unit -> unit.toString().contains("return"))).findFirst().get();
    }

    @Test
    public void testSingletonsAndTopAreProperlyAssigned() {
        IntervalLauncher.analyzeClass("inge2.dataflow.intervaltargets.IntervalAnalysis1", IntervalLauncher.IntervalAnalysisType.NAIVE);
        IntervalAnalysis intervalAnalysis = IntervalLauncher.getCurrentIntervalAnalysis();
        Unit returnUnit = findReturnUnit(intervalAnalysis.outSet.keySet());
        IntervalAbstractState stateForReturn = intervalAnalysis.outSet.get(returnUnit);
        Assertions.assertEquals("[5,5]", stateForReturn.getIntervalForVariable("x").toString());
        Assertions.assertEquals("[-∞,∞]", stateForReturn.getIntervalForVariable("n").toString());
        Assertions.assertEquals("[-∞,∞]", stateForReturn.getIntervalForVariable("m").toString());
    }

    @Test
    public void testAdditionsAndSubtractionAreProperlyAssigned() {
        IntervalLauncher.analyzeClass("inge2.dataflow.intervaltargets.IntervalAnalysis2", IntervalLauncher.IntervalAnalysisType.NAIVE);
        IntervalAnalysis intervalAnalysis = IntervalLauncher.getCurrentIntervalAnalysis();
        Unit returnUnit = findReturnUnit(intervalAnalysis.outSet.keySet());
        IntervalAbstractState stateForReturn = intervalAnalysis.outSet.get(returnUnit);
        Assertions.assertEquals("[7,7]", stateForReturn.getIntervalForVariable("x").toString());
        Assertions.assertEquals("[0,0]", stateForReturn.getIntervalForVariable("y").toString());
        Assertions.assertEquals("[7,7]", stateForReturn.getIntervalForVariable("z").toString());
        Assertions.assertEquals("[7,7]", stateForReturn.getIntervalForVariable("w").toString());
        Assertions.assertEquals("[14,14]", stateForReturn.getIntervalForVariable("v").toString());
    }

    @Test
    public void testWideningAssignInfinityIfOutOfProgramConstants() {
        IntervalLauncher.analyzeClass("inge2.dataflow.intervaltargets.IntervalAnalysis3", IntervalLauncher.IntervalAnalysisType.WIDENING);
        IntervalAnalysis intervalAnalysis = IntervalLauncher.getCurrentIntervalAnalysis();
        Unit returnUnit = findReturnUnit(intervalAnalysis.outSet.keySet());
        IntervalAbstractState stateForReturn = intervalAnalysis.outSet.get(returnUnit);
        Assertions.assertEquals("[7,∞]", stateForReturn.getIntervalForVariable("x").toString());
        Assertions.assertEquals("[0,∞]", stateForReturn.getIntervalForVariable("y").toString());
        Assertions.assertEquals("[-∞,3]", stateForReturn.getIntervalForVariable("k").toString());
    }

    @Test
    public void testNarrowingAdjustVariablesProperly() {
        IntervalLauncher.analyzeClass("inge2.dataflow.intervaltargets.IntervalAnalysis3", IntervalLauncher.IntervalAnalysisType.NARROWING);
        IntervalAnalysis intervalAnalysis = IntervalLauncher.getCurrentIntervalAnalysis();
        Unit returnUnit = findReturnUnit(intervalAnalysis.outSet.keySet());
        IntervalAbstractState stateForReturn = intervalAnalysis.outSet.get(returnUnit);
        Assertions.assertEquals("[8,8]", stateForReturn.getIntervalForVariable("x").toString());
        Assertions.assertEquals("[0,∞]", stateForReturn.getIntervalForVariable("y").toString());
        Assertions.assertEquals("[-∞,3]", stateForReturn.getIntervalForVariable("k").toString());

    }
}
