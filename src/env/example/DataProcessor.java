package example;

import cartago.*;
import java.util.HashMap;
import java.util.Map;

public class DataProcessor extends Artifact {
    private Map<String, Double> priceCache;
    private Production production;
    
    void init() {
        this.priceCache = new HashMap<>();
        this.production = new Production();
        defineObsProperty("calculator_ready", true);
        System.out.println("Simulation Calculator artifact initialized");
    }
    
    @OPERATION
    void calculatePrice(double production, double demand) {
        // Simple price calculation logic
        double price = 100.0 + (production - demand) * 0.5;
        priceCache.put("current_price", price);
        System.out.println("Calculated price: " + price);
    }
    
    @OPERATION 
    void calculateProduction(double baseProduction, double seasonalFactor) {
        // Production calculation with seasonal factor
        double finalProduction = baseProduction * seasonalFactor;
        System.out.println("Calculated production: " + finalProduction);
    }
    
    @OPERATION
    void calculateExportQuantity(double localDemand, double totalProduction) {
        // Export quantity calculation
        double exportQuantity = Math.max(0.0, totalProduction - localDemand);
        System.out.println("Calculated export quantity: " + exportQuantity);
    }
    
    @OPERATION
    void calculateProfit(double revenue, double costs) {
        // Profit calculation
        double profit = revenue - costs;
        System.out.println("Calculated profit: " + profit);
    }

    @OPERATION
    void mod(double a, double b, OpFeedbackParam<Double> r) {
        r.set(a%b);
    }

    @OPERATION
    void getProductionForTheDay(double yearlyProduction, double dayOfYear, int year, OpFeedbackParam<Double> dailyProduction) {
        // for now we don't use the day of the year in the calculation, but we will later for the sigmoid function

        // get the length of the year in days:
        int days = java.time.Year.of(year).length(); 
        double production = yearlyProduction/days;
        dailyProduction.set(production);
    }

    @OPERATION void getYearlyProduction(int year, OpFeedbackParam<Double> yearlyProd) {
        String agentName = getCurrentOpAgentId().getAgentName(); // string do formato produtor_XX
        // duas ultimas letras do nome do agente representam o estado:
        System.out.println("Coletando produção anual do agente "+ agentName);
        String uf = agentName.substring(agentName.length()-2);
        String yearString = String.valueOf(year);
        System.out.println("DEBUG: Looking for UF=" + uf + ", Year=" + yearString);
        
        Double yearlyProduction = production.getProductionByUFAndYear(uf, yearString);
        
        if (yearlyProduction == null) {
            System.err.println("Warning: No production data found for UF " + uf + " in year " + year);
            System.err.println("DEBUG: This might be because the year " + year + " is not available in the production data");
            yearlyProd.set(0.0); // Set default value instead of null
        } else {
            System.out.println("DEBUG: Found production data: " + yearlyProduction + " for UF " + uf + " in year " + year);
            yearlyProd.set(yearlyProduction);
        }
    }


    // @OPERATION
    // void getBestPort(double)

    @OPERATION void extractStateCode(String agentName, OpFeedbackParam<String> stateCode) {
        String[] parts = agentName.split("_");
        if (parts.length >= 2) {
            // set state code to lowercase
            String stateCodeLC = parts[1].toLowerCase();
            stateCode.set(stateCodeLC);
            } else {
                stateCode.set("default"); // Default state code if not found
            }
    }

    // REMOVED: rankAndAllocateOffers - no longer needed with simplified auction system

    // Inner class
    public static class Offer {
        public double quantity;
        public double factor;
        public String traderName;
        
        public Offer(double quantity, double factor, String traderName) {
            this.quantity = quantity;
            this.factor = factor;
            this.traderName = traderName;
        }
    }

    // REMOVED: sortCounterOffers - no longer needed with simplified auction system

    // REMOVED: allocateSales - no longer needed with simplified auction system
}
