package example;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.io.IOException;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;

public class Production {
    private Map<String, Map<String, Double>> productionData;

    /**
     * Default constructor that initializes the production data and loads it from CSV
     */
    public Production() {
        this.productionData = new HashMap<>();
        loadProductionFromCSV();
    }

    /**
     * Constructor that allows initialization with custom production data
     * @param productionData the production data map to initialize with
     */
    public Production(Map<String, Map<String, Double>> productionData) {
        this.productionData = productionData != null ? new HashMap<>(productionData) : new HashMap<>();
    }

    /**
     * Constructor that initializes with empty data (useful for testing or manual data entry)
     * @param initializeEmpty if true, creates empty data structure
     */
    public Production(boolean initializeEmpty) {
        this.productionData = new HashMap<>();
        if (!initializeEmpty) {
            loadProductionFromCSV();
        }
    }

    public Double getProductionByProducerAndYear(String producerName, String year) {
        if (producerName == null || year == null) return null;
        
        // Extract UF from producer name (e.g., "produtor_MT" -> "MT")
        String uf = extractUFFromProducerName(producerName);
        if (uf == null) return null;
        
        Map<String, Double> ufData = productionData.get(uf.toUpperCase(Locale.ROOT));
        if (ufData == null) return null;
        
        // Convert simple year (e.g., "2024") to agricultural year format (e.g., "2024/25")
        String agriculturalYear = convertToAgriculturalYear(year);
        return ufData.get(agriculturalYear);
    }

    public Double getProductionByUFAndYear(String uf, String year) {
        if (uf == null || year == null) return null;
        System.out.println("Produção da UF "+uf+" do ano de "+ year);
        Map<String, Double> ufData = productionData.get(uf.toUpperCase(Locale.ROOT));
        if (ufData == null) return null;
        
        // Convert simple year (e.g., "2024") to agricultural year format (e.g., "2024/25")
        String agriculturalYear = convertToAgriculturalYear(year);
        return ufData.get(agriculturalYear);
    }

    public Map<String, Double> getProductionByUF(String uf) {
        if (uf == null) return new HashMap<>();
        Map<String, Double> result = productionData.get(uf.toUpperCase(Locale.ROOT));
        return result != null ? new HashMap<>(result) : new HashMap<>();
    }

    private void loadProductionFromCSV() {
        File file = new File("oops/csv/producaoUFAll.csv");
        if (!file.exists()) {
            file = new File("tcc-project/oops/csv/producaoUFAll.csv");
        }
        if (!file.exists()) {
            file = new File("c:/Users/gabri/OneDrive/Documents/TCC/tcc-project/oops/csv/producaoUFAll.csv");
        }

        List<String> headers = new ArrayList<>();
        try (BufferedReader br = new BufferedReader(new FileReader(file))) {
            String headerLine = br.readLine();
            if (headerLine == null) return;
            headers = parseCsvLine(headerLine);
            if (headers.isEmpty()) return;

            // Extract UF names from headers (skip first column which is year)
            List<String> ufNames = new ArrayList<>();
            for (int i = 1; i < headers.size(); i++) {
                String header = headers.get(i);
                String uf = extractUFFromHeader(header);
                if (uf != null) {
                    ufNames.add(uf);
                } else {
                    // If we can't extract UF, add null to maintain column alignment
                    ufNames.add(null);
                }
            }
            
            // Debug: Print the column mapping
            System.out.println("DEBUG - Column mapping:");
            for (int i = 0; i < ufNames.size(); i++) {
                System.out.println("Column " + (i + 2) + ": " + ufNames.get(i) + " (header: " + headers.get(i + 1) + ")");
            }

            String line;
            while ((line = br.readLine()) != null) {
                if (line.trim().isEmpty()) continue;
                List<String> cols = parseCsvLine(line);
                if (cols.isEmpty()) continue;
                
                String year = cols.get(0);
                if (year == null || year.trim().isEmpty()) continue;

                // Process each UF column
                for (int i = 1; i < cols.size() && i - 1 < ufNames.size(); i++) {
                    String uf = ufNames.get(i - 1);
                    if (uf == null) continue; // Skip columns without valid UF
                    
                    String value = cols.get(i);
                    
                    try {
                        // Remove quotes and commas, then parse as double
                        String cleanValue = value.replace("\"", "").replace(",", "").trim();
                        if (!cleanValue.isEmpty() && !cleanValue.equals(".")) {
                            double production = Double.parseDouble(cleanValue);
                            
                            // Initialize UF data if not exists
                            productionData.computeIfAbsent(uf, k -> new HashMap<>());
                            productionData.get(uf).put(year, production);
                        }
                    } catch (NumberFormatException e) {
                        // ignore malformed numbers
                    }
                }
            }
        } catch (IOException e) {
            // could log
        }
    }

    private static String extractUFFromProducerName(String producerName) {
        if (producerName == null) return null;
        
        String cleanName = producerName.trim();
        
        // Handle format like "produtor_MT" or "produtor_SC"
        if (cleanName.startsWith("produtor_")) {
            String uf = cleanName.substring("produtor_".length());
            if (uf.length() == 2) {
                return uf.toUpperCase(Locale.ROOT);
            }
        }
        
        // Handle format like "produtorMT" (without underscore)
        if (cleanName.startsWith("produtor") && cleanName.length() > 8) {
            String uf = cleanName.substring(8); // "produtor" is 8 characters
            if (uf.length() == 2) {
                return uf.toUpperCase(Locale.ROOT);
            }
        }
        
        return null;
    }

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

    private static String extractUFFromHeader(String header) {
        if (header == null) return null;
        String cleanHeader = header.replace("\"", "").trim();
        
        // Look for pattern like "UF/Producao (mil t)" or "UF/Producao"
        int slashIndex = cleanHeader.indexOf('/');
        if (slashIndex > 0) {
            String uf = cleanHeader.substring(0, slashIndex).trim();
            if (uf.length() == 2) {
                return uf.toUpperCase(Locale.ROOT);
            }
        }
        return null;
    }

    private static List<String> parseCsvLine(String line) {
        List<String> out = new ArrayList<>();
        if (line == null) return out;
        StringBuilder sb = new StringBuilder();
        boolean inQuotes = false;
        for (int i = 0; i < line.length(); i++) {
            char c = line.charAt(i);
            if (c == '"') {
                inQuotes = !inQuotes;
            } else if (c == ',' && !inQuotes) {
                out.add(sb.toString().trim());
                sb.setLength(0);
            } else {
                sb.append(c);
            }
        }
        out.add(sb.toString().trim());
        return out;
    }
}
