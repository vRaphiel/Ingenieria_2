package inge2.dataflow.intervalanalysis;

import inge2.dataflow.util.visitor.ValueVisitor;
import soot.Local;
import soot.jimple.ParameterRef;

import java.util.ArrayList;

public class IntervalAbstractValueVisitorWithWidening extends IntervalAbstractValueVisitor {

    private final ArrayList<Integer> breaks;

    private IntervalAbstractValue resolvedValue;

    public IntervalAbstractValueVisitorWithWidening(IntervalAbstractState state, ArrayList<Integer> breaks) {
        super(state);
        if (breaks.isEmpty()) throw new IllegalArgumentException("Breaks should be non empty.");
        boolean containsInfinity = breaks.contains(IntervalAbstractValue.NEG_INFINITY) && breaks.contains(IntervalAbstractValue.POS_INFINITY);
        if (!containsInfinity) throw new IllegalArgumentException("Breaks should contain infinity.");
        this.breaks = breaks;
    }

    @Override
    protected void visitLocal(Local variable) {
        String varName = variable.getName();
        resolvedValue = state.getIntervalForVariable(varName);
    }

    @Override
    protected void visitDivExpression(IntervalAbstractValue leftOperand, IntervalAbstractValue rightOperand) {
        resolvedValue = leftOperand.widenDiv(rightOperand, this.breaks);
    }

    @Override
    protected void visitMulExpression(IntervalAbstractValue leftOperand, IntervalAbstractValue rightOperand) {
        resolvedValue = leftOperand.widenMul(rightOperand, this.breaks);
    }

    @Override
    protected void visitSubExpression(IntervalAbstractValue leftOperand, IntervalAbstractValue rightOperand) {
        resolvedValue = leftOperand.widenSubtract(rightOperand, this.breaks);
    }

    @Override
    protected void visitAddExpression(IntervalAbstractValue leftOperand, IntervalAbstractValue rightOperand) {
        resolvedValue = leftOperand.widenAdd(rightOperand, this.breaks);
    }

    @Override
    protected void visitIntegerConstant(int value) {
        resolvedValue = IntervalAbstractValue.singleton(value);
    }

    @Override
    protected void visitParameterRef(ParameterRef parameter) {
        resolvedValue = IntervalAbstractValue.top();
    }

    @Override
    public IntervalAbstractValue done() {
        return resolvedValue;
    }

    @Override
    public ValueVisitor<IntervalAbstractValue> cloneVisitor() {
        return new IntervalAbstractValueVisitorWithWidening(state, breaks);
    }

    @Override
    public IntervalAbstractValueVisitor newInstanceFromState(IntervalAbstractState in) {
        return new IntervalAbstractValueVisitorWithWidening(in, breaks);
    }
}
