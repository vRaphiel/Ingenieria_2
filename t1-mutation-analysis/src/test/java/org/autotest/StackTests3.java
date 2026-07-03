package org.autotest;

import java.util.ArrayList;
import java.util.LinkedList;

import static org.junit.jupiter.api.Assertions.*;

public class StackTests3 extends MutationAnalysisRunner {
    @Override
    protected boolean useVerboseMode() {
        return false;
    }

    // Tests de StackTests2.java
    public void testSizeIncreasesByOne() throws Exception {
        Stack stack = createStack();
        assertEquals(0, stack.size());
        stack.push(42);
        assertEquals(1, stack.size());
    }

    public void testDefaultConstructor() throws Exception {
        Stack stack = createStack();
        assertTrue(stack.isEmpty());
    }

    public void testConstructorWithSpecifiedCapacity() throws Exception {
        Stack stack = createStack(5);
    }

    public void testConstructorWithNegativeCapacity() {
        assertThrows(IllegalArgumentException.class, () -> {
            Stack stack = createStack(-1);
        });
    }

    public void testIsEmptyMethod() throws Exception {
        Stack stack = createStack();
        assertTrue(stack.isEmpty());
        stack.push(42);
        assertFalse(stack.isEmpty());
        stack.pop();
        assertTrue(stack.isEmpty());
    }

    public void testIsFullMethod() throws Exception {
        Stack stack = createStack(1);
        assertFalse(stack.isFull());
        stack.push(42);
        assertTrue(stack.isFull());
        stack.pop();
        assertFalse(stack.isFull());
    }

    public void testToStringMethod() throws Exception {
        Stack stack = createStack(2);
        assertEquals("[]", stack.toString());
        stack.push(42);
        assertEquals("[42]", stack.toString());
        stack.push(43);
        assertEquals("[42,43]", stack.toString());
    }

    // COMPLETAR
    public void testToKillTrueConditionalsMutator() throws Exception {
        Stack stack1 = createStack(1);
        Stack stack2 = createStack(1);
        stack1.push(5);
        assertFalse(stack1.equals(stack2));
    }

    public void testToKillTrueConditionalsMutator2() throws Exception {
        Stack stack1 = createStack(1);
        Stack stack2 = createStack(1);
        stack1.push(5);
        stack2.push("a");
        assertFalse(stack1.equals(stack2));
    }

    public void testToKillTrueConditionalsMutator3() throws Exception {
        Stack stack = createStack(1);
        stack.push(5);
        assertFalse(stack.equals("Hola"));
    }

    public void testGranTest() throws Exception {
        Stack stack = createStack(0);
        assertFalse(stack.equals(null));
    }

    public void testToKillTrueConditionalsMutator4() throws Exception {
        Stack stack = createStack(0);
        assertFalse(stack.equals(null));
    }

    public void testToKillTrueConditionalsMutator5() throws Exception {
        Stack stack = createStack(0);
        assertTrue(stack.equals(stack));
    }

    public void testToKillTrueConditionalsMutator6() throws Exception {
        Stack stack = createStack(1);
        stack.push(1);
        assertEquals(1, stack.pop());
    }

    public void testStacksAreEquals() throws Exception {
        Stack stack1 = createStack(1);
        Stack stack2 = createStack(1);

        stack1.push(1);
        stack2.push(1);
        assertTrue(stack1.equals(stack2));
    }

    public void testStackPopElementPush() throws Exception {
        Stack stack1 = createStack(1);
        stack1.push(1);

        assertEquals(1, stack1.top());
    }

    public void testCannotPopFromEmptyStack() throws Exception {
        Stack stack1 = createStack(1);
        assertThrows(IllegalStateException.class,
                () -> stack1.pop());
    }

    public void testCannotPushToFullStack() throws Exception {
        Stack stack1 = createStack(1);
        stack1.push(1);
        assertThrows(IllegalStateException.class,
                () -> stack1.push(2));
    }

    public void testHascode() throws Exception {
        Stack stack1 = createStack(1);
        assertEquals(stack1.hashCode(), 1921);
    }

    public void testCannotTopFromEmptyStack() throws Exception {
        Stack stack1 = createStack(1);
        assertThrows(IllegalStateException.class,
                () -> stack1.top());
    }

    public void testKillMutationStackEqualsByReadIndex() throws Exception {
        Stack stack1 = createStack(1);
        stack1.push(1);
        Stack stack2 = createStack(1);
        stack2.push(1);
        stack1.pop();
        assertFalse(stack2.equals(stack1));
    }

    public void testDefaultStackCapacityOne() throws Exception {
        Stack stack = createStack();
        for (int i = 0; i < 10; i++) stack.push(1);

        assertEquals(10, stack.size());
    }
}
