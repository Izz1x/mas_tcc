package example;

import cartago.*;

import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;

public class CSVReader extends Artifact{ // TODO: start this artifact with the UF so we can get the production data for the UF
    private String csvPath;
    
    void init(String path) {
        this.csvPath = path;
        defineObsProperty("reader_ready", true);
        System.out.println("CSV Reader artifact initialized with path: " + path);
    }
    
    @OPERATION
    void readProductionData() {
        // Implementation for reading production data from CSV
        try {
            BufferedReader br = new BufferedReader(new FileReader(csvPath + "producaoUFAll.csv"));
            String line;
            while ((line = br.readLine()) != null) {
                // Process each line of the CSV
                System.out.println("Reading: " + line);
            }
            br.close();
        } catch (IOException e) {
            System.err.println("Error reading CSV file: " + e.getMessage());
        }
    }
    
}
