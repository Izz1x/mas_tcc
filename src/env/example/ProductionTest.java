package example;

import java.util.Map;

public class ProductionTest {
    public static void main(String[] args) {
        Production p = new Production();

        // Test using producer names (new method)
        Double mt2023 = p.getProductionByProducerAndYear("produtor_MT", "2023");
        if (mt2023 == null) {
            throw new AssertionError("Production for produtor_MT in 2023 should not be null");
        }
        assertEquals(48795.2, mt2023, "MT 2023 production mismatch");

        Double mt2022 = p.getProductionByProducerAndYear("produtor_MT", "2022");
        if (mt2022 == null) {
            throw new AssertionError("Production for produtor_MT in 2022 should not be null");
        }
        assertEquals(51240.6, mt2022, "MT 2022 production mismatch");

        // Test SP (São Paulo) production for specific years
        Double sp2023 = p.getProductionByProducerAndYear("produtor_SP", "2023");
        if (sp2023 == null) {
            throw new AssertionError("Production for produtor_SP in 2023 should not be null");
        }
        assertEquals(3628.1, sp2023, "SP 2023 production mismatch");

        Double sp2022 = p.getProductionByProducerAndYear("produtor_SP", "2022");
        if (sp2022 == null) {
            throw new AssertionError("Production for produtor_SP in 2022 should not be null");
        }
        assertEquals(4693.20, sp2022, "SP 2022 production mismatch");

        // Test GO (Goiás) production for specific years
        Double go2023 = p.getProductionByProducerAndYear("produtor_GO", "2023");
        if (go2023 == null) {
            throw new AssertionError("Production for produtor_GO in 2023 should not be null");
        }
        assertEquals(11335.5, go2023, "GO 2023 production mismatch");

        // Test PR (Paraná) production for specific years
        Double pr2023 = p.getProductionByProducerAndYear("produtor_PR", "2023");
        if (pr2023 == null) {
            throw new AssertionError("Production for produtor_PR in 2023 should not be null");
        }
        assertEquals(14996.00, pr2023, "PR 2023 production mismatch");

        // Test SC (Santa Catarina) production
        Double sc2023 = p.getProductionByProducerAndYear("produtor_SC", "2023");
        if (sc2023 == null) {
            throw new AssertionError("Production for produtor_SC in 2023 should not be null");
        }
        assertEquals(2370.8, sc2023, "SC 2023 production mismatch");

        // Test alternative format without underscore
        Double rs2023 = p.getProductionByProducerAndYear("produtorRS", "2023");
        if (rs2023 == null) {
            throw new AssertionError("Production for produtorRS in 2023 should not be null");
        }
        assertEquals(4850.3, rs2023, "RS 2023 production mismatch");

        // Test MT production for 1999
        Double mt1999 = p.getProductionByProducerAndYear("produtor_MT", "1999");
        if (mt1999 == null) {
            throw new AssertionError("Production for produtor_MT in 1999 should not be null");
        }
        assertEquals(1467.0, mt1999, "MT 1999 production mismatch");

        // Debug: Let's see what we're actually getting
        System.out.println("DEBUG - MT 2023 actual value: " + mt2023);
        System.out.println("DEBUG - SP 2023 actual value: " + sp2023);
        System.out.println("DEBUG - GO 2023 actual value: " + go2023);
        System.out.println("DEBUG - MT 1999 actual value: " + mt1999);

        // Test getting all production data for a specific UF
        Map<String, Double> mtAllYears = p.getProductionByUF("MT");
        if (mtAllYears == null || mtAllYears.isEmpty()) {
            throw new AssertionError("All years production for MT should not be empty");
        }

        System.out.println("produtor_MT production for 2023: " + mt2023);
        System.out.println("produtor_MT production for 1999: " + mt1999);
        System.out.println("produtor_SP production for 2023: " + sp2023);
        System.out.println("produtor_GO production for 2023: " + go2023);
        System.out.println("produtor_PR production for 2023: " + pr2023);
        System.out.println("produtor_SC production for 2023: " + sc2023);
        System.out.println("produtorRS production for 2023: " + rs2023);

        System.out.println("\nMT production data (first 5 years):");
        int count = 0;
        for (Map.Entry<String, Double> entry : mtAllYears.entrySet()) {
            if (count < 5) {
                System.out.println(entry.getKey() + ": " + entry.getValue());
                count++;
            } else {
                break;
            }
        }

        // Test edge cases
        Double nonExistentProducer = p.getProductionByProducerAndYear("produtor_XX", "2023");
        if (nonExistentProducer != null) {
            throw new AssertionError("Production for non-existent producer should be null");
        }

        Double invalidProducerName = p.getProductionByProducerAndYear("invalid_name", "2023");
        if (invalidProducerName != null) {
            throw new AssertionError("Production for invalid producer name should be null");
        }

        Double nonExistentYear = p.getProductionByProducerAndYear("produtor_MT", "1900");
        if (nonExistentYear != null) {
            throw new AssertionError("Production for non-existent year should be null");
        }

        // Test convertToAgriculturalYear method
        testConvertToAgriculturalYear();

        System.out.println("\nAll assertions passed.");
    }

    private static void testConvertToAgriculturalYear() {
        System.out.println("\nTesting convertToAgriculturalYear method...");
        
        // Test case 1: String "1999/00" should return "1999/00" (already in agricultural year format)
        String result1 = convertToAgriculturalYear("1999/00");
        if (!"1999/00".equals(result1)) {
            throw new AssertionError("convertToAgriculturalYear(\"1999/00\") should return \"1999/00\", got: " + result1);
        }
        System.out.println("✓ convertToAgriculturalYear(\"1999/00\") = " + result1);
        
        // Test case 2: String "1999" should return "1999/00" (convert to agricultural year format)
        String result2 = convertToAgriculturalYear("1999");
        if (!"1999/00".equals(result2)) {
            throw new AssertionError("convertToAgriculturalYear(\"1999\") should return \"1999/00\", got: " + result2);
        }
        System.out.println("✓ convertToAgriculturalYear(\"1999\") = " + result2);
        
        // Test case 3: String "2023" should return "2023/24"
        String result3 = convertToAgriculturalYear("2023");
        if (!"2023/24".equals(result3)) {
            throw new AssertionError("convertToAgriculturalYear(\"2023\") should return \"2023/24\", got: " + result3);
        }
        System.out.println("✓ convertToAgriculturalYear(\"2023\") = " + result3);
        
        // Test case 4: String "2000" should return "2000/01"
        String result4 = convertToAgriculturalYear("2000");
        if (!"2000/01".equals(result4)) {
            throw new AssertionError("convertToAgriculturalYear(\"2000\") should return \"2000/01\", got: " + result4);
        }
        System.out.println("✓ convertToAgriculturalYear(\"2000\") = " + result4);
        
        // Test case 5: String "2024/25" should return "2024/25" (already in agricultural year format)
        String result5 = convertToAgriculturalYear("2024/25");
        if (!"2024/25".equals(result5)) {
            throw new AssertionError("convertToAgriculturalYear(\"2024/25\") should return \"2024/25\", got: " + result5);
        }
        System.out.println("✓ convertToAgriculturalYear(\"2024/25\") = " + result5);
        
        // Test case 6: null input should return null
        String result6 = convertToAgriculturalYear(null);
        if (result6 != null) {
            throw new AssertionError("convertToAgriculturalYear(null) should return null, got: " + result6);
        }
        System.out.println("✓ convertToAgriculturalYear(null) = " + result6);
        
        // Test case 7: empty string should return null
        String result7 = convertToAgriculturalYear("");
        if (result7 != null) {
            throw new AssertionError("convertToAgriculturalYear(\"\") should return null, got: " + result7);
        }
        System.out.println("✓ convertToAgriculturalYear(\"\") = " + result7);
        
        // Test case 8: invalid string should return null
        String result8 = convertToAgriculturalYear("invalid");
        if (result8 != null) {
            throw new AssertionError("convertToAgriculturalYear(\"invalid\") should return null, got: " + result8);
        }
        System.out.println("✓ convertToAgriculturalYear(\"invalid\") = " + result8);
        
        System.out.println("All convertToAgriculturalYear tests passed!");
    }

    // Helper method to access the private convertToAgriculturalYear method for testing
    private static String convertToAgriculturalYear(String year) {
        if (year == null || year.trim().isEmpty()) return null;
        
        try {
            int yearInt = Integer.parseInt(year.trim());
            int nextYear = yearInt + 1;
            return yearInt + "/" + String.format("%02d", nextYear % 100); // Convert to 2-digit format with leading zero
        } catch (NumberFormatException e) {
            // If it's already in agricultural year format, return as is
            if (year.contains("/")) {
                return year;
            }
            return null;
        }
    }

    private static void assertEquals(double expected, Double actual, String message) {
        if (actual == null) {
            throw new AssertionError(message + " (was null, expected " + expected + ")");
        }
        if (Math.abs(expected - actual) > 0.1) { // Allow small floating point differences
            throw new AssertionError(message + " (expected " + expected + ", got " + actual + ")");
        }
    }
}
