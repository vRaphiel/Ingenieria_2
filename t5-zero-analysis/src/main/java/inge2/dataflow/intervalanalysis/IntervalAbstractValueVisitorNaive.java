package inge2.dataflow.intervalanalysis;

import inge2.dataflow.util.visitor.ValueVisitor;
import soot.Local;
import soot.jimple.ParameterRef;

public class IntervalAbstractValueVisitorNaive extends IntervalAbstractValueVisitor {

    private IntervalAbstractValue resolvedValue;

    public IntervalAbstractValueVisitorNaive(IntervalAbstractState state) {
        super(state);
    }

    @Override
    public IntervalAbstractValueVisitor newInstanceFromState(IntervalAbstractState in) {
        return new IntervalAbstractValueVisitorNaive(in);
    }

    @Override
    protected void visitLocal(Local variable) {
        String varName = variable.getName();
        resolvedValue = state.getIntervalForVariable(varName);
    }

    @Override
    protected void visitDivExpression(IntervalAbstractValue leftOperand, IntervalAbstractValue rightOperand) {
        resolvedValue = leftOperand.div(rightOperand);
    }

    @Override
    protected void visitMulExpression(IntervalAbstractValue leftOperand, IntervalAbstractValue rightOperand) {
        resolvedValue = leftOperand.mul(rightOperand);
    }

    @Override
    protected void visitSubExpression(IntervalAbstractValue leftOperand, IntervalAbstractValue rightOperand) {
        resolvedValue = leftOperand.subtract(rightOperand);
    }

    @Override
    protected void visitAddExpression(IntervalAbstractValue leftOperand, IntervalAbstractValue rightOperand) {
        resolvedValue = leftOperand.add(rightOperand);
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
        return new IntervalAbstractValueVisitorNaive(state);
    }

}
