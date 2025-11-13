package example;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.io.IOException;
import java.util.Calendar;
import java.util.Date;
import java.util.HashMap;
import java.util.Map;
import java.util.Random;


import cartago.Artifact;
import cartago.OPERATION;
import cartago.ObsProperty;

public class Coordinator extends Artifact {
    
    // Removed unused finalDay and finalYear fields

    // private int totalProducers = 1; // all states
    // private int totalTraders = 1; // 3 max
    // private int totalConsumers = 1; // 3 max
    // private int totalPorts = 1; // 4 max
    // private int totalAgents = totalProducers + totalTraders + totalConsumers + totalPorts; // 37 when we have all agents
    private int totalAgents = 0;

    private int currentYear;
    private Date currentDate;
    private Map<String, Object> simulationParams;

    private int agentsReadyStartDayCount;
    private int agentsReadyToLogCount;
    private int agentsReadyForNextDayCount;
    
    // Phase management
    private int currentPhase = 0;
    private long phase1Timeout = 0;
    private long phase2Timeout = 0;
    
    private int simulationScenario = 1; // Default to scenario 1

    private Map<String, Double> internationalPrices;
    
    void init(int tProducers, int tTraders, int tConsumers, int tPorts, int simulationScenario) {
        this.currentYear = 1988; // Default starting year
        // Initialize to January 1st, 1988 using Calendar
        Calendar cal = Calendar.getInstance();
        cal.set(1988, Calendar.JANUARY, 1); // January 1st, 1988
        this.currentDate = cal.getTime();
        this.simulationParams = new HashMap<>();

        int totalProducers = tProducers; // 27 all states
        int totalTraders = tTraders + simulationScenario - 1 ; // 2 max + 1 for government trader
        int totalConsumers = tConsumers; // 3 max
        int totalPorts = tPorts; // 4 max
        int totalTraderAuctions = totalProducers*totalTraders;
        this.totalAgents = totalProducers + totalTraders + totalConsumers + totalPorts + 1; // +1 for government
        
        defineObsProperty("current_year", currentYear);
        int currentDateInt = cal.get(Calendar.DAY_OF_YEAR);
        defineObsProperty("current_day", currentDateInt);
        defineObsProperty("coordinator_ready", true);
        defineObsProperty("agents_ready_start_count", 0);
        defineObsProperty("agents_ready_for_phase_1", 0);
        defineObsProperty("agents_done_with_phase_1", 0);
        defineObsProperty("total_producers", totalProducers);
        defineObsProperty("total_trader_auctions_completed", 0);
        defineObsProperty("total_trader_auctions", totalTraderAuctions);
        defineObsProperty("agents_ready_log_count", 0);
        defineObsProperty("agents_ready_next_day_count", 0);
        defineObsProperty("total_producers", totalProducers);
        defineObsProperty("total_traders", totalTraders);
        defineObsProperty("total_agents", totalAgents);
        defineObsProperty("current_phase", currentPhase);
        defineObsProperty("phase_1_timeout", phase1Timeout);
        defineObsProperty("phase_2_timeout", phase2Timeout);
        defineObsProperty("simulation_scenario", simulationScenario);
        
        
        loadInternationalPrices();
        defineObsProperty("p_intl_today", updateInternationalPrice(currentYear, currentDateInt));
        System.out.println("Coordinator artifact initialized - Scenario: " + simulationScenario + ", Starting date: " + currentDate);
    }
    
    private void loadInternationalPrices() {
        // Initialize the map
        internationalPrices = new HashMap<>();
        
        // Try multiple paths to find the CSV file (matching pattern from other Java files)
        File csvFile = new File("csv/international_prices.csv");
        if (!csvFile.exists()) {
            csvFile = new File("oops/csv/international_prices.csv");
        }
        if (!csvFile.exists()) {
            csvFile = new File("tcc-project/oops/csv/international_prices.csv");
        }
        if (!csvFile.exists()) {
            csvFile = new File("c:/Users/gabri/OneDrive/Documents/TCC/tcc-project/oops/csv/international_prices.csv");
        }
        
        if (!csvFile.exists()) {
            String errorMsg = "ERROR: international_prices.csv not found! Tried multiple paths.\n" +
                             "Current working directory: " + System.getProperty("user.dir");
            System.err.println(errorMsg);
            throw new RuntimeException(errorMsg);
        }
        
        try (BufferedReader reader = new BufferedReader(new FileReader(csvFile))) {
            // Skip header line
            String line = reader.readLine();
            
            // Read all lines and store in map
            int lineNumber = 1; // Track line number for error messages
            while ((line = reader.readLine()) != null) {
                lineNumber++;
                String[] parts = line.split(",");
                if (parts.length == 3) {
                    try {
                        int csvDay = Integer.parseInt(parts[0].trim());
                        int csvYear = Integer.parseInt(parts[1].trim());
                        double price = Double.parseDouble(parts[2].trim());
                        
                        // Create key as "year-dayOfYear" (e.g., "1988-1")
                        String key = csvYear + "-" + csvDay;
                        internationalPrices.put(key, price);
                    } catch (NumberFormatException e) {
                        // Malformed line - throw exception to stop simulation
                        String errorMsg = "Error parsing CSV line " + lineNumber + ": " + line + " - " + e.getMessage();
                        System.err.println(errorMsg);
                        throw new RuntimeException(errorMsg, e);
                    }
                }
            }
            System.out.println("Loaded " + internationalPrices.size() + " international prices into memory");
        } catch (IOException e) {
            // File reading error - throw exception to stop simulation
            String errorMsg = "Error reading international prices CSV: " + e.getMessage() +
                             "\nFile path attempted: " + csvFile.getAbsolutePath();
            System.err.println(errorMsg);
            throw new RuntimeException(errorMsg, e);
        }
    }
    
    public double updateInternationalPrice(int year, int dayOfYear) {
        // Look up price from in-memory map
        String key = year + "-" + dayOfYear;
        Double price = internationalPrices.get(key);
        
        if (price == null) {
            // Price not found - throw exception to stop simulation
            String errorMsg = "Price not found for year=" + year + ", day=" + dayOfYear;
            System.err.println(errorMsg);
            throw new RuntimeException(errorMsg);
        }
        
        return price;
    }

    @OPERATION
    void incrementDay() {

        resetCounters();

        // Use Calendar to add one day to the current date
        Calendar cal = Calendar.getInstance();
        cal.setTime(currentDate);
        cal.add(Calendar.DAY_OF_MONTH, 1); // Add one day
        currentDate = cal.getTime();
        
        // Update the year if it changed
        int newYear = cal.get(Calendar.YEAR);
        if (newYear != currentYear) {
            currentYear = newYear;
            getObsProperty("current_year").updateValue(currentYear);
        }
        
        // Update the observable property with day of year (1-365 or 366 for leap year)
        int dayOfYear = cal.get(Calendar.DAY_OF_YEAR);
        getObsProperty("current_day").updateValue(dayOfYear);
        
        // Log the date with month information for seasonal calculations
        int month = cal.get(Calendar.MONTH) + 1; // Calendar months are 0-based
        int day = cal.get(Calendar.DAY_OF_MONTH);
        System.out.println("Day incremented to: " + day + "/" + month + "/" + currentYear + " (Date: " + currentDate + ")");

        double InternationalPrice = updateInternationalPrice(currentYear, dayOfYear);
        updateObsProperty("p_intl_today", InternationalPrice);
    }
    
    private void resetCounters() {
        // This method will reset:
        updateObsProperty("agents_ready_start_count", 0);
        updateObsProperty("agents_ready_for_phase_1", 0);
        updateObsProperty("agents_done_with_phase_1", 0);
        updateObsProperty("total_trader_auctions_completed", 0);
        updateObsProperty("agents_ready_log_count", 0);
        updateObsProperty("agents_ready_next_day_count", 0);
    }


    @OPERATION
    void setSimulationParam(String paramName, Object value) {
        simulationParams.put(paramName, value);
    }
    
    @OPERATION
    void getSimulationParam(String paramName) {
        Object value = simulationParams.get(paramName);
        if (value != null) {
            System.out.println("Simulation parameter " + paramName + " = " + value);
        } else {
            System.out.println("Parameter " + paramName + " not found");
        }
    }
    
    @OPERATION
    void initializeSimulation() {
        // Initialize simulation parameters
        setSimulationParam("seasonal_factor", 1.0);
        setSimulationParam("market_condition", "stable");
        setSimulationParam("tax_policy", "standard");
        System.out.println("Simulation initialized with default parameters");
    }
    
    @OPERATION
    void updateSeasonalFactor(double factor) {
        setSimulationParam("seasonal_factor", factor);
        System.out.println("Seasonal factor updated to: " + factor);
    }

    @OPERATION
    void incrementAgentsReady() {
        ObsProperty agentsReadyTotal = getObsProperty("agents_ready_start_count");
        agentsReadyTotal.updateValue(agentsReadyTotal.intValue()+1);
        var agentName = getCurrentOpAgentId().getAgentName();
    }

    @OPERATION void incrementAgentsReadyForPhase1() {
        ObsProperty agentsReadyForPhase1 = getObsProperty("agents_ready_for_phase_1");
        agentsReadyForPhase1.updateValue(agentsReadyForPhase1.intValue() + 1);
    }

    @OPERATION void incrementAgentsDoneWithPhase1() {
        ObsProperty agentsDoneWithPhase1 = getObsProperty("agents_done_with_phase_1");
        agentsDoneWithPhase1.updateValue(agentsDoneWithPhase1.intValue() + 1);
    }

    @OPERATION void incrementTotalTraderAuctionsCompleted() {
        ObsProperty totalTraderAuctionsCompleted = getObsProperty("total_trader_auctions_completed");
        totalTraderAuctionsCompleted.updateValue(totalTraderAuctionsCompleted.intValue() + 1);
    }

    @OPERATION void incrementAgentsToLog() {
        ObsProperty agentsToLogTotal = getObsProperty("agents_ready_log_count");
        agentsToLogTotal.updateValue(agentsToLogTotal.intValue()+1);
    }

    @OPERATION void incrementAgentsNextDay() {
        ObsProperty agentsNextDay = getObsProperty("agents_ready_next_day_count");
        agentsNextDay.updateValue(agentsNextDay.intValue()+1);
    }

    
    @OPERATION
    void getCurrentMonth() {
        Calendar cal = Calendar.getInstance();
        cal.setTime(currentDate);
        int month = cal.get(Calendar.MONTH) + 1; // Calendar months are 0-based, so add 1
    }
    
    @OPERATION
    void getCurrentSeason() {
        Calendar cal = Calendar.getInstance();
        cal.setTime(currentDate);
        int month = cal.get(Calendar.MONTH) + 1; // Calendar months are 0-based
        
        String season;
        if (month >= 3 && month <= 5) {
            season = "Autumn"; // March-May (harvest season in Brazil)
        } else if (month >= 6 && month <= 8) {
            season = "Winter"; // June-August
        } else if (month >= 9 && month <= 11) {
            season = "Spring"; // September-November
        } else {
            season = "Summer"; // December-February
        }
        
        System.out.println("Current season: " + season + " (Month: " + month + ")");
    }
    
    @OPERATION
    void startPhase1() {
        currentPhase = 1;
        phase1Timeout = System.currentTimeMillis() + 1000; // 500ms timeout
        getObsProperty("current_phase").updateValue(currentPhase);
        getObsProperty("phase_1_timeout").updateValue(phase1Timeout);
        System.out.println("<1> <1> <1> <1> <1> <1> <1> <1> <1> <1> <1> <1> <1> <1> <1> <1> <1> <1> <1> <1> <1> <1> <1> <1>)");
    }
    
    @OPERATION
    void startPhase2() {
        currentPhase = 2;
        phase2Timeout = System.currentTimeMillis() + 1000; // 500ms timeout
        getObsProperty("current_phase").updateValue(currentPhase);
        getObsProperty("phase_2_timeout").updateValue(phase2Timeout);
        System.out.println("<2> <2> <2> <2> <2> <2> <2> <2> <2> <2> <2> <2> <2> <2> <2> <2> <2> <2> <2> <2> <2> <2> <2> <2>");
    }
    
    @OPERATION
    void endPhase() {
        currentPhase = 0;
        getObsProperty("current_phase").updateValue(currentPhase);
    }
    
    @OPERATION
    void getSimulationScenario() {
        ObsProperty scenario = getObsProperty("simulation_scenario");
        System.out.println("Simulation scenario: " + scenario.intValue());
    }
}