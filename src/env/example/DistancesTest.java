package example;

import java.util.Map;

public class DistancesTest {
    public static void main(String[] args) {
        Distances d = new Distances();
        d.init();

        Map<String, Integer> mt = d.getDistancesByUF("MT");
        if (mt == null || mt.isEmpty()) {
            throw new AssertionError("Distances for MT should not be empty");
        }

        // Expected values from CSV for "Cuiabá, MT"
        assertEquals(2630, mt.get("Porto de Belém - PA"), "Belém distance mismatch");
        assertEquals(2668, mt.get("Porto de Itaqui - MA"), "Itaqui distance mismatch");
        assertEquals(1617, mt.get("Porto de Santos - SP"), "Santos distance mismatch");
        assertEquals(1773, mt.get("Porto de Paranaguá - PR"), "Paranaguá distance mismatch");
        assertEquals(2638, mt.get("Porto do Rio Grande - RS"), "Rio Grande distance mismatch");

        System.out.println("MT distances:");
        for (Map.Entry<String, Integer> e : mt.entrySet()) {
            System.out.println(e.getKey() + ": " + e.getValue());
        }

        // --- SP ---
        Map<String, Integer> sp = d.getDistancesByUF("SP");
        if (sp == null || sp.isEmpty()) {
            throw new AssertionError("Distances for SP should not be empty");
        }

        // Expected values from CSV for "São Paulo, SP"
        assertEquals(2870, sp.get("Porto de Belém - PA"), "Belém distance mismatch (SP)");
        assertEquals(3060, sp.get("Porto de Itaqui - MA"), "Itaqui distance mismatch (SP)");
        assertEquals(86, sp.get("Porto de Santos - SP"), "Santos distance mismatch (SP)");
        assertEquals(438, sp.get("Porto de Paranaguá - PR"), "Paranaguá distance mismatch (SP)");
        assertEquals(1356, sp.get("Porto do Rio Grande - RS"), "Rio Grande distance mismatch (SP)");

        System.out.println("SP distances:");
        for (Map.Entry<String, Integer> e : sp.entrySet()) {
            System.out.println(e.getKey() + ": " + e.getValue());
        }

        System.out.println("All assertions passed.");
    }

    private static void assertEquals(int expected, Integer actual, String message) {
        if (actual == null) {
            throw new AssertionError(message + " (was null, expected " + expected + ")");
        }
        if (expected != actual) {
            throw new AssertionError(message + " (expected " + expected + ", got " + actual + ")");
        }
    }
}


