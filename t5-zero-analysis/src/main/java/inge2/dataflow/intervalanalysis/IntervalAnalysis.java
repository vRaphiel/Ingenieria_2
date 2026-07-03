package inge2.dataflow.intervalanalysis;

import inge2.dataflow.util.soot.UnitUtils;
import soot.Local;
import soot.Unit;
import soot.jimple.DefinitionStmt;
import soot.toolkits.graph.DirectedGraph;
import soot.toolkits.scalar.ForwardFlowAnalysis;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class IntervalAnalysis extends ForwardFlowAnalysis<Unit, IntervalAbstractState> {
    private IntervalAbstractValueVisitor visitor;
    public Map<Unit, IntervalAbstractState> outSet = new HashMap<>();

    public IntervalAnalysis(DirectedGraph<Unit> graph, IntervalAbstractValueVisitor visitor, boolean applyNarrowing) {
        super(graph);
        this.visitor = visitor;
        doAnalysis();
        if (applyNarrowing) {
            NarrowingAnalysis narrowingAnalysis = new NarrowingAnalysis(outSet, getPredsForUnit());
            narrowingAnalysis.startAnalysis();
            outSet = narrowingAnalysis.getOutSets();
        }
    }

    @Override
    protected void flowThrough(IntervalAbstractState in, Unit unit, IntervalAbstractState out) {
        out.clear();
        out.copy(in);
        // Check if the unit is a definition statement.
        if (unit instanceof DefinitionStmt) {
            DefinitionStmt definition = (DefinitionStmt) unit;

            // Assume just local variables
            Local variable = (Local) definition.getLeftOp();

            // Create a visitor for the right operand of the assignment.
            visitor = visitor.newInstanceFromState(in);
            IntervalAbstractValue resolvedValue = visitor.visit(definition.getRightOp()).done();

            // Set the IntervalAbstractValue in OUT set for the variable being assigned.
            IntervalAbstractState s = out.setIntervalForVariable(variable.getName(), resolvedValue);
            out.copy(s);
        }
        outSet.put(unit, out);
        System.out.println("IN for unit " + UnitUtils.getLineNumberFromUnit(unit) + ": " + unit + " is " + in);
        System.out.println("OUT for unit " + UnitUtils.getLineNumberFromUnit(unit) + ": " + unit + " is " + out);
    }


    @Override
    protected IntervalAbstractState newInitialFlow() {
        return new IntervalAbstractState();
    }

    @Override
    protected void merge(IntervalAbstractState input1, IntervalAbstractState input2, IntervalAbstractState output) {
        output.clear();
        output.copy(input1.join(input2));
    }

    @Override
    protected void copy(IntervalAbstractState source, IntervalAbstractState dest) {
        dest.clear();
        dest.copy(source);
    }


    public Map<Unit, List<Unit>> getPredsForUnit() {
        HashMap<Unit, List<Unit>> predsForUnit = new HashMap<>();
        for(Unit u : outSet.keySet()) {
            List<Unit> preds = graph.getPredsOf(u);
            predsForUnit.put(u, preds);
        }
        return predsForUnit;
    }


}
