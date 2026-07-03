package inge2.dataflow.intervalanalysis;

import java.util.ArrayList;

public class IntervalAbstractValue {
    public static final int NEG_INFINITY = Integer.MIN_VALUE;
    public static final int POS_INFINITY = Integer.MAX_VALUE;

    private final int lower;
    private final int upper;
    private final boolean isBottom;
    private final boolean isTop;

    // Bottom element (represents "not an integer")
    private static final IntervalAbstractValue BOTTOM = new IntervalAbstractValue(true, false);
    // Top element (represents the range of all integers)
    private static final IntervalAbstractValue TOP = new IntervalAbstractValue(false, true);

    // Private constructor for bottom and top
    private IntervalAbstractValue(boolean isBottom, boolean isTop) {
        if (isBottom && isTop) {
            throw new IllegalArgumentException("Invalid state both TOP and BOTTOM");
        }
        this.isBottom = isBottom;
        this.lower = isTop ? NEG_INFINITY : 0;
        this.upper = isTop ? POS_INFINITY : 0;
        this.isTop = isTop;
    }


    // region constructors
    public IntervalAbstractValue(int lower, int upper) {
        if (lower > upper) {
            throw new IllegalArgumentException("Invalid interval: lower > upper");
        }
        this.lower = lower;
        this.upper = upper;
        this.isBottom = false;
        this.isTop = false;
    }

    public static IntervalAbstractValue bottom() {
        return BOTTOM;
    }

    public static IntervalAbstractValue singleton(int value) {
        return new IntervalAbstractValue(value, value);
    }

    public static IntervalAbstractValue top() {
        return TOP;
    }
    // endregion

    // region abstract operations

    public IntervalAbstractValue add(IntervalAbstractValue other){
        if (this.isBottom() || other.isBottom()) return BOTTOM;
        if (this.isTop || other.isTop) return TOP;
        long newLower = (long)this.lower + other.lower;
        long newUpper = (long)this.upper + other.upper;
        int finalLower = (newLower <= NEG_INFINITY) ? NEG_INFINITY : (int) newLower;
        int finalUpper = (newUpper >= POS_INFINITY) ? POS_INFINITY : (int) newUpper;
        return new IntervalAbstractValue(finalLower, finalUpper);
    }

    public IntervalAbstractValue widenAdd(IntervalAbstractValue other, ArrayList<Integer> breaks) {
        IntervalAbstractValue naiveResult = this.add(other);
        int newLower = this.lower;
        int newUpper = this.upper;
        if (naiveResult.lower < this.lower && this.lower != NEG_INFINITY) {
            newLower = NEG_INFINITY;
        }
        if (naiveResult.upper > this.upper && this.upper != POS_INFINITY) {
            newUpper = POS_INFINITY;
        }
        return new IntervalAbstractValue(newLower, newUpper);
    }

    public IntervalAbstractValue mul(IntervalAbstractValue other){
        if (this.isBottom() || other.isBottom()) return BOTTOM;
        if (this.isTop || other.isTop) return TOP;
        long p1 = (long)this.lower * other.lower;
        long p2 = (long)this.lower * other.upper;
        long p3 = (long)this.upper * other.lower;
        long p4 = (long)this.upper * other.upper;
        long minProd = Math.min(Math.min(p1, p2), Math.min(p3, p4));
        long maxProd = Math.max(Math.max(p1, p2), Math.max(p3, p4));
        int finalLower = (minProd <= NEG_INFINITY) ? NEG_INFINITY : (int) minProd;
        int finalUpper = (maxProd >= POS_INFINITY) ? POS_INFINITY : (int) maxProd;
        return new IntervalAbstractValue(finalLower, finalUpper);
    }

    public IntervalAbstractValue widenMul(IntervalAbstractValue other, ArrayList<Integer> breaks) {
        IntervalAbstractValue naiveResult = this.mul(other);
        if (this.isBottom()) return naiveResult;
        int newLower;
        int newUpper;
        if (naiveResult.lower < this.lower) {
            newLower = NEG_INFINITY;
        } else {
            newLower = naiveResult.lower;
        }
        if (naiveResult.upper > this.upper) {
            newUpper = POS_INFINITY;
        } else {
            newUpper = naiveResult.upper;
        }
        return this.join(new IntervalAbstractValue(newLower, newUpper));
    }

    public IntervalAbstractValue widenSubtract(IntervalAbstractValue other, ArrayList<Integer> breaks) {
        IntervalAbstractValue naiveResult = this.subtract(other);
        if (this.isBottom()) return naiveResult;
        int newLower;
        int newUpper;
        if (naiveResult.lower < this.lower) {
            newLower = NEG_INFINITY;
        } else {
            newLower = naiveResult.lower;
        }
        if (naiveResult.upper > this.upper) {
            newUpper = POS_INFINITY;
        } else {
            newUpper = naiveResult.upper;
        }
        return this.join(new IntervalAbstractValue(newLower, newUpper));
    }

    public IntervalAbstractValue subtract(IntervalAbstractValue other){
        if (this.isBottom() || other.isBottom()) return BOTTOM;
        if (this.isTop || other.isTop) return TOP;
        long newLower = (long)this.lower - other.upper;
        long newUpper = (long)this.upper - other.lower;
        int finalLower = (newLower <= NEG_INFINITY) ? NEG_INFINITY : (int) newLower;
        int finalUpper = (newUpper >= POS_INFINITY) ? POS_INFINITY : (int) newUpper;
        return new IntervalAbstractValue(finalLower, finalUpper);
    }

    public IntervalAbstractValue div(IntervalAbstractValue other){
        if (this.isBottom() || other.isBottom()) return BOTTOM;
        if (this.isTop || other.isTop) return TOP;
        // Si el intervalo contiene al 0, entonces indefinimos devolviendo bottom.
        if (other.lower <= 0 && 0 <= other.upper) {
            return BOTTOM;
        }
        int r1 = this.lower / other.lower;
        int r2 = this.lower / other.upper;
        int r3 = this.upper / other.lower;
        int r4 = this.upper / other.upper;

        int min12 = Math.min(r1, r2);
        int min34 = Math.min(r3, r4);
        int finalLower = Math.min(min12, min34);

        int max12 = Math.max(r1, r2);
        int max34 = Math.max(r3, r4);
        int finalUpper = Math.max(max12, max34);

        return new IntervalAbstractValue(finalLower, finalUpper);
    }

    public IntervalAbstractValue widenDiv(IntervalAbstractValue other, ArrayList<Integer> breaks) {
        IntervalAbstractValue naiveResult = this.div(other);
        if (naiveResult.isTop) return TOP;
        if (this.isBottom()) return naiveResult;
        int newLower;
        int newUpper;
        if (naiveResult.lower < this.lower) {
            newLower = NEG_INFINITY;
        } else {
            newLower = naiveResult.lower;
        }
        if (naiveResult.upper > this.upper) {
            newUpper = POS_INFINITY;
        } else {
            newUpper = naiveResult.upper;
        }
        return this.join(new IntervalAbstractValue(newLower, newUpper));
    }

    public IntervalAbstractValue join(IntervalAbstractValue other) {
        if (this.isBottom()) return other;
        if (other.isBottom()) return this;
        if (this.isTop || other.isTop) return TOP;
        int newLower = Math.min(this.lower, other.lower);
        int newUpper = Math.max(this.upper, other.upper);
        return new IntervalAbstractValue(newLower, newUpper);
    }

    public boolean isBottom() {
        return isBottom;
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        IntervalAbstractValue that = (IntervalAbstractValue) o;
        return this.toString().equals(that.toString());
    }

    // endregion

    @Override
    public String toString() {
        if (isBottom) return "⊥";
        if (lower == NEG_INFINITY && upper == POS_INFINITY) return "[-∞,∞]";
        if (lower == NEG_INFINITY) return "[-∞," + upper + "]";
        if (upper == POS_INFINITY) return "[" + lower + ",∞]";
        return "[" + lower + "," + upper + "]";
    }
}