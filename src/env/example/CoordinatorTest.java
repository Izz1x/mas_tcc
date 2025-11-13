
package example;

public class CoordinatorTest {
    public static void main(String[] args) {
        Coordinator coordinator = new Coordinator();
        
        // Test 5 specific dates from the CSV file
        // Format: {year, dayOfYear, expectedPrice}
        int[][] testCases = {
            {1988, 1, 8525},    // Day 1, 1988 - expected: 85.25 (stored as 8525 for integer comparison)
            {1990, 268, 9307},  // Day 268, 1990 - expected: 93.07
            {2001, 250, 9520},  // Day 250, 2001 - expected: 95.2
            {2015, 137, 8474},  // Day 137, 2015 - expected: 84.74
            {2025, 304, 7998}   // Day 304, 2025 - expected: 79.98
        };
        
        System.out.println("Testing international price lookup from CSV file...\n");
        
        boolean allTestsPassed = true;
        
        for (int i = 0; i < testCases.length; i++) {
            int year = testCases[i][0];
            int dayOfYear = testCases[i][1];
            double expectedPrice = testCases[i][2] / 100.0; // Convert from integer representation
            
            double actualPrice = coordinator.updateInternationalPrice(year, dayOfYear);
            
            System.out.println("Test " + (i + 1) + ": Year=" + year + ", Day=" + dayOfYear);
            System.out.println("  Expected: " + expectedPrice);
            System.out.println("  Actual:   " + actualPrice);
            
            // Check if prices match (with small tolerance for floating point comparison)
            if (Math.abs(actualPrice - expectedPrice) < 0.01) {
                System.out.println("  ✓ PASSED\n");
            } else {
                System.out.println("  ✗ FAILED - Price mismatch!\n");
                allTestsPassed = false;
            }
        }
        
        if (allTestsPassed) {
            System.out.println("All tests passed!");
        } else {
            System.out.println("Some tests failed!");
            System.exit(1);
        }
    }
}
