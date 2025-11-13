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

public class Distances {
    private Map<String, Map<String, Integer>> distances;

    void init() {
        distances = new HashMap<>();
        loadDistancesFromCSV();
    }

    public Map<String, Integer> getDistancesByUF(String uf) {
        if (uf == null) return new HashMap<>();
        Map<String, Integer> result = distances.get(uf.toUpperCase(Locale.ROOT));
        return result != null ? new HashMap<>(result) : new HashMap<>();
    }

    private void loadDistancesFromCSV() {
        File file = new File("oops/csv/brazil_capitals_to_ports_distances.csv");
        if (!file.exists()) {
            file = new File("tcc-project/oops/csv/brazil_capitals_to_ports_distances.csv");
        }
        if (!file.exists()) {
            file = new File("c:/Users/gabri/OneDrive/Documents/TCC/tcc-project/oops/csv/brazil_capitals_to_ports_distances.csv");
        }

        List<String> headers = new ArrayList<>();
        try (BufferedReader br = new BufferedReader(new FileReader(file))) {
            String headerLine = br.readLine();
            if (headerLine == null) return;
            headers = parseCsvLine(headerLine);
            if (!headers.isEmpty()) headers.remove(0);

            String line;
            while ((line = br.readLine()) != null) {
                if (line.trim().isEmpty()) continue;
                List<String> cols = parseCsvLine(line);
                if (cols.isEmpty()) continue;
                String origin = cols.get(0);
                String uf = extractUF(origin);
                if (uf == null) continue;

                Map<String, Integer> portDistances = new HashMap<>();
                for (int i = 1; i < cols.size() && i - 1 < headers.size(); i++) {
                    String portName = headers.get(i - 1);
                    String value = cols.get(i);
                    try {
                        int distance = Integer.parseInt(value);
                        portDistances.put(portName, distance);
                    } catch (NumberFormatException e) {
                        // ignore malformed numbers
                    }
                }
                distances.put(uf, portDistances);
            }
        } catch (IOException e) {
            // could log
        }
    }

    private static String extractUF(String originCell) {
        if (originCell == null) return null;
        String cell = originCell.replace("\"", "").trim();
        int comma = cell.lastIndexOf(',');
        if (comma < 0 || comma + 1 >= cell.length()) return null;
        String uf = cell.substring(comma + 1).trim();
        if (uf.length() == 2) return uf.toUpperCase(Locale.ROOT);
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
