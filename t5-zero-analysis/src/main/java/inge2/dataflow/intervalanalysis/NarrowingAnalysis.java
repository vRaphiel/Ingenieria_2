package inge2.dataflow.intervalanalysis;

import soot.Local;
import soot.Unit;
import soot.jimple.DefinitionStmt;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class NarrowingAnalysis {
    private final Map<Unit, IntervalAbstractState> outSets;
    private final Map<Unit, List<Unit>> predecessors;
    private final Map<Unit, IntervalAbstractState> inSets;
    
    public NarrowingAnalysis(Map<Unit, IntervalAbstractState> outSets, Map<Unit, List<Unit>> predecessors) {
        this.outSets = new HashMap<>(outSets);
        this.predecessors = predecessors;
        this.inSets = new HashMap<>();
    }
    
    public void startAnalysis() {
        boolean changed = true;
        int maxIterations = 100;
        int iteration = 0;
        
        while (changed && iteration < maxIterations) {
            changed = false;
            iteration++;
            
            for (Unit unit : outSets.keySet()) {
                IntervalAbstractState previousOut = outSets.get(unit).cloneState();
                
                IntervalAbstractState inSet = calculateInSet(unit);
                inSets.put(unit, inSet);
                
                IntervalAbstractState newOutSet = computeNewOutSet(unit, inSet);
                
                if (!newOutSet.equals(previousOut)) {
                    changed = true;
                    outSets.put(unit, newOutSet);
                }
            }
        }
        
        System.out.println("Narrowing analysis converged after " + iteration + " iterations");
    }
    
    private IntervalAbstractState calculateInSet(Unit unit) {
        List<Unit> unitPredecessors = predecessors.get(unit);
        
        if (unitPredecessors == null || unitPredecessors.isEmpty()) {
            return new IntervalAbstractState();
        }
        
        if (unitPredecessors.size() == 1) {
            Unit predecessor = unitPredecessors.get(0);
            IntervalAbstractState predOut = outSets.get(predecessor);
            return predOut != null ? predOut.cloneState() : new IntervalAbstractState();
        }
        
        IntervalAbstractState result = new IntervalAbstractState();
        boolean first = true;
        
        for (Unit predecessor : unitPredecessors) {
            IntervalAbstractState predOut = outSets.get(predecessor);
            if (predOut != null) {
                if (first) {
                    result.copy(predOut);
                    first = false;
                } else {
                    result = result.join(predOut);
                }
            }
        }
        
        return result;
    }
    
    private IntervalAbstractState computeNewOutSet(Unit unit, IntervalAbstractState inSet) {
        IntervalAbstractState outSet = inSet.cloneState();
        
        if (unit instanceof DefinitionStmt) {
            DefinitionStmt definition = (DefinitionStmt) unit;
            Local variable = (Local) definition.getLeftOp();
            
            IntervalAbstractValueVisitorNaive naiveVisitor = new IntervalAbstractValueVisitorNaive(inSet);
            IntervalAbstractValue resolvedValue = naiveVisitor.visit(definition.getRightOp()).done();
            
            outSet = outSet.setIntervalForVariable(variable.getName(), resolvedValue);
        }
        
        return outSet;
    }
    
    public Map<Unit, IntervalAbstractState> getOutSets() {
        return outSets;
    }
    
    public Map<Unit, IntervalAbstractState> getInSets() {
        return inSets;
    }
}