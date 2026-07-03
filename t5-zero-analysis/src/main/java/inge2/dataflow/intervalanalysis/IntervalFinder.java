package inge2.dataflow.intervalanalysis;

import java.util.List;

public class IntervalFinder {

    /**
     * Finds the best fitting interval according to ω'([l,h]) = [max{i ∈ B | i ≤ l}, min{i ∈ B | h ≤ i}]
     *
     * @param lower lower bound of input interval
     * @param upper upper bound of input interval
     * @param B set of boundary points (must be sorted)
     * @return array with [lowerBound, upperBound] of best fitting interval, or null if no valid interval exists
     */
    public static int[] findBestFittingInterval(int lower, int upper, int[] B) {
        if (B == null || B.length == 0) {
            return null;
        }

        int newLower = B[0];

        for (int boundary : B) {
            if (boundary <= lower) {
                newLower = boundary;
            } else {
                break;
            }
        }

        int newUpper = B[B.length - 1];

        for (int boundary : B) {
            if (boundary >= upper) {
                newUpper = boundary;
                break;
            }
        }
        if (newLower > newUpper) {
            return null;
        }

        return new int[]{newLower, newUpper};
    }

    /**
     * Convenience method that takes a List instead of array
     */
    public static int[] findBestFittingInterval(int lower, int upper, List<Integer> B) {
        if (B == null || B.isEmpty()) {
            return null;
        }

        // Convert to array and sort
        int[] sortedB = B.stream()
                .mapToInt(Integer::intValue)
                .sorted()
                .toArray();

        return findBestFittingInterval(lower, upper, sortedB);
    }

    public static int findBestSingleton(int value, List<Integer> B) {
        if (B == null || B.isEmpty()) {
            throw new IllegalArgumentException("Boundary points B must be non-empty.");
        }

        int[] sortedB = B.stream()
                .mapToInt(Integer::intValue)
                .sorted()
                .toArray();

        for (int boundary : sortedB) {
            if (boundary >= value) {
                return boundary;
            }
        }

        return sortedB[sortedB.length - 1];
    }
}