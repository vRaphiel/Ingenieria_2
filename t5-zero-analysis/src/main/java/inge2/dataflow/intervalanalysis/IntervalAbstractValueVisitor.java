package inge2.dataflow.intervalanalysis;

import inge2.dataflow.util.visitor.AbstractValueVisitor;

public abstract class IntervalAbstractValueVisitor extends AbstractValueVisitor<IntervalAbstractValue> {
    protected final IntervalAbstractState state;

    protected IntervalAbstractValueVisitor(IntervalAbstractState state) {
        this.state = state;
    }

    public abstract IntervalAbstractValueVisitor newInstanceFromState(IntervalAbstractState in);
}
