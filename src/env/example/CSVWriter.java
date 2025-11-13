package example;

import cartago.*;

import java.io.BufferedWriter;
import java.io.FileWriter;
import java.io.IOException;
import java.nio.file.DirectoryStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.time.Year;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class CSVWriter extends Artifact {

    public static final String OUTPUT_FILES_PATH = "csv_output/";

    public static final String[] STATE_CODES = {
            "MT", "PR", "GO", "MS", "RS", "SP", "MG", "BA", "SC", "MA",
            "PI", "TO", "DF", "AC", "AL", "AP", "AM", "CE", "ES", "PA",
            "PB", "PE", "RJ", "RN", "RO", "RR", "SE"
    };
    public static final String[] PRODUCER_HEADERS = {"Day", "Year", "Stock", "QtProduced", "QtSold", "MoneyIn"};

    private static final int TOTAL_TRADERS = 4;
    public static final String[] TRADER_HEADERS_BASE = {"Day", "Year"};
    public static final String [] TRADER_STATE_HEADER_SUFFIX = {"QtBought","MoneyOut", "QtSold", "MoneyIn", "Stock"};

    public static final String[] TRADER_NAMES = {"trader_1", "trader_2", "trader_3", "trader_4"};

    public static final String [] CONSUMER_HEADERS = {"Day", "Year", "QtBought", "MoneyOut"};
    private static final int TOTAL_CONSUMERS = 3;
    public static final String [] PORT_NAMES_SUFFIX = {"santos", "paranagua", "rio_grande", "itaqui"};
    public static final String [] PORT_HEADERS = {"Day", "Year", "QtBought", "MoneyOut"};
    public static final String [] GOVERNMENT_HEADERS = {"Day", "Year", "TaxRevenue", "MoneyIn", "MoneyOut"};

    // Retry configuration for file writing operations (Windows file locking handling)
    private static final int MAX_RETRIES = 5;
    private static final int[] RETRY_DELAYS_MS = {10, 20, 30, 40, 50}; // Delays in milliseconds

    private String outputFilePath;

    void init(String path) {
        this.outputFilePath = path;
        // write each log csv file before starting
        initializeLogFiles();
        defineObsProperty("writer_ready", true);
        System.out.println("Output Writer artifact initialized with path: " + path);
    }
    
    private void initializeLogFiles() {
        initializeProducersLogFiles();
        initializeTradersLogFiles();
        initializeConsumersLogFiles();
        initializePortsLogFiles();
        initializeGovernmentLogFile();
    }

    private void initializePortsLogFiles() {
        String portFileNamePrefix = "porto_";
        Path portDirPath = Paths.get(OUTPUT_FILES_PATH, "portos");

        try {
            // First, ensure the directory exists. If not, create it.
            Files.createDirectories(portDirPath);

            // Clean the directory before creating new files.
            try (DirectoryStream<Path> stream = Files.newDirectoryStream(portDirPath)) {
                for (Path file : stream) {
                    // Delete each file inside the directory.
                    Files.delete(file);
                }
            }
        } catch (IOException e) {
            System.err.println("Error cleaning or creating directory " + portDirPath + ": " + e.getMessage());
            e.printStackTrace();
            // Stop execution if we can't prepare the directory.
            return;
        }

        // --- NEWLY ADDED CODE ---
        // Iterate over each port name suffix to create a corresponding log file.
        for (String portSuffix : PORT_NAMES_SUFFIX) {
            // Construct the full filename, e.g., "csv_output/portos/porto_santos.csv".
            String fileName = portDirPath.resolve(portFileNamePrefix + portSuffix + ".csv").toString();

            // Use a try-with-resources block to create and write to the file.
            try (BufferedWriter writer = new BufferedWriter(new FileWriter(fileName))) {
                // Write the comma-separated headers as the first line.
                writer.write(String.join(",", PORT_HEADERS));
                // Add a new line for the data that will follow.
                writer.newLine();
            } catch (IOException e) {
                // Handle potential errors during file creation.
                System.err.println("Error writing to file " + fileName + ": " + e.getMessage());
                e.printStackTrace();
            }
        }
        // -------------------------

        System.out.println("Port log files cleaned and initialized successfully.");
    }

    private void initializeGovernmentLogFile() {
        String governmentFileName = "governo.csv";
        Path governmentFilePath = Paths.get(OUTPUT_FILES_PATH, governmentFileName);

        try {
            // Clean the file if it exists
            if (Files.exists(governmentFilePath)) {
                Files.delete(governmentFilePath);
            }
        } catch (IOException e) {
            System.err.println("Error cleaning government log file " + governmentFilePath + ": " + e.getMessage());
            e.printStackTrace();
            return;
        }

        // Create the government log file with headers
        try (BufferedWriter writer = new BufferedWriter(new FileWriter(governmentFilePath.toFile()))) {
            writer.write(String.join(",", GOVERNMENT_HEADERS));
            writer.newLine();
        } catch (IOException e) {
            System.err.println("Error writing to government log file " + governmentFilePath + ": " + e.getMessage());
            e.printStackTrace();
        }

        System.out.println("Government log file cleaned and initialized successfully.");
    }

    private void initializeConsumersLogFiles() {
        String consumerFileNamePrefix = "consumidor_industria_";
        Path consumerDirPath = Paths.get(OUTPUT_FILES_PATH, "consumidores");

        try {
            // First, ensure the directory exists. If not, create it.
            Files.createDirectories(consumerDirPath);

            // Clean the directory before creating new files.
            try (DirectoryStream<Path> stream = Files.newDirectoryStream(consumerDirPath)) {
                for (Path file : stream) {
                    // Delete each file inside the directory.
                    Files.delete(file);
                }
            }
        } catch (IOException e) {
            System.err.println("Error cleaning or creating directory " + consumerDirPath + ": " + e.getMessage());
            e.printStackTrace();
            // Stop execution if we can't prepare the directory.
            return;
        }

        // --- NEWLY ADDED CODE ---
        // Iterate from 0 up to TOTAL_CONSUMERS to create a file for each consumer.
        for (int i = 1; i <= TOTAL_CONSUMERS; i++) {
            // Construct the full filename, e.g., "csv_output/consumidores/consumidor_industria_0.csv".
            String fileName = consumerDirPath.resolve(consumerFileNamePrefix + i + ".csv").toString();

            // Use a try-with-resources block to create and write to the file.
            try (BufferedWriter writer = new BufferedWriter(new FileWriter(fileName))) {
                // Write the comma-separated headers as the first line.
                writer.write(String.join(",", CONSUMER_HEADERS));
                // Add a new line for the data that will follow.
                writer.newLine();
            } catch (IOException e) {
                // Handle potential errors during file creation.
                System.err.println("Error writing to file " + fileName + ": " + e.getMessage());
                e.printStackTrace();
            }
        }
        // -------------------------

        System.out.println("Consumer log files cleaned and initialized successfully.");
    }

    private void initializeTradersLogFiles() {
        String traderFileNamePrefix = "trader_";
        Path traderDirPath = Paths.get(OUTPUT_FILES_PATH, "traders");

        try {
            // First, ensure the directory exists. If not, create it.
            Files.createDirectories(traderDirPath);

            // Clean the directory before creating new files.
            try (DirectoryStream<Path> stream = Files.newDirectoryStream(traderDirPath)) {
                for (Path file : stream) {
                    // Delete each file inside the directory.
                    Files.delete(file);
                }
            }
        } catch (IOException e) {
            System.err.println("Error cleaning or creating directory " + traderDirPath + ": " + e.getMessage());
            e.printStackTrace();
            // Stop execution if we can't prepare the directory.
            return;
        }

        // --- COMPLETED FOR LOOP ---
        // First, let's prepare the full list of headers once, since it's the same for all traders.
        List<String> fullHeaderList = new ArrayList<>(Arrays.asList(TRADER_HEADERS_BASE));

        // Loop through each state to build the state-specific part of the header.
        for (String state : STATE_CODES) {
            // For each state, loop through the suffixes (QtBought, QtSold, etc.).
            for (String suffix : TRADER_STATE_HEADER_SUFFIX) {
                // Prepend the state code to the suffix (e.g., "MT" + "QtBought")
                // and add it to our list of headers.
                fullHeaderList.add(state + suffix);
            }
        }

        // Now, create a file for each trader using the headers we just built.
        for (int i = 1; i <= TOTAL_TRADERS; i++) {
            // Construct the full filename, e.g., "csv_output/traders/trader_0.csv".
            String fileName = traderDirPath.resolve(traderFileNamePrefix + i + ".csv").toString();

            // Use a try-with-resources block to create and write to the file.
            try (BufferedWriter writer = new BufferedWriter(new FileWriter(fileName))) {
                // Join the full list of headers with a comma and write it as one line.
                writer.write(String.join(",", fullHeaderList));
                writer.newLine(); // Add a new line for the data.
            } catch (IOException e) {
                // Handle potential errors during file creation.
                System.err.println("Error writing to file " + fileName + ": " + e.getMessage());
                e.printStackTrace();
            }
        }
        // -------------------------

        System.out.println("Trader log files with dynamic headers initialized successfully.");
    }

    private void initializeProducersLogFiles() {
        String produtorFileNamePrefix = "produtor_";
        // Define the path to the directory where the files will be stored.
        Path producersDirPath = Paths.get(OUTPUT_FILES_PATH, "produtores");

        try {
            // First, ensure the directory exists. If not, create it.
            Files.createDirectories(producersDirPath);

            // --- NEW CODE: Clean the directory before creating new files ---
            // Use a DirectoryStream to iterate over the contents of the directory.
            // The try-with-resources statement ensures the stream is closed automatically.
            try (DirectoryStream<Path> stream = Files.newDirectoryStream(producersDirPath)) {
                for (Path file : stream) {
                    // Delete each file inside the directory.
                    Files.delete(file);
                }
            }
            // ----------------------------------------------------------------

        } catch (IOException e) {
            System.err.println("Error cleaning or creating directory " + producersDirPath + ": " + e.getMessage());
            e.printStackTrace();
            // Stop execution if we can't prepare the directory.
            return;
        }

        // Iterate over each state code to create a corresponding log file.
        for (String state : STATE_CODES) {
            // Construct the full filename, e.g., "csv_output/produtores/produtor_MT.csv".
            String fileName = producersDirPath.resolve(produtorFileNamePrefix + state + ".csv").toString();

            // Use a try-with-resources statement to create a FileWriter.
            try (BufferedWriter writer = new BufferedWriter(new FileWriter(fileName))) {

                // Join the headers with a comma and write them as the first line.
                writer.write(String.join(",", PRODUCER_HEADERS));

                // Add a new line after the header row.
                writer.newLine();

            } catch (IOException e) {
                // Handle potential file I/O errors during file creation.
                System.err.println("Error writing to file " + fileName + ": " + e.getMessage());
                e.printStackTrace();
            }
        }

        System.out.println("Producer log files cleaned and initialized successfully.");
    }

    /**
     * Helper method to write to a CSV file with retry logic to handle Windows file locking issues.
     * @param logFilePath The path to the CSV file to write to
     * @param logEntry The formatted CSV line to write
     * @param fileType Description of the file type for error messages (e.g., "producer log file")
     * @throws IOException if all retry attempts fail
     */
    private void writeToFileWithRetry(Path logFilePath, String logEntry, String fileType) throws IOException {
        // Retry logic with increasing delays to handle Windows file locking
        IOException lastException = null;

        for (int attempt = 0; attempt < MAX_RETRIES; attempt++) {
            try {
                // Use a try-with-resources block to write to the file.
                // The 'true' argument in the FileWriter constructor enables append mode.
                try (BufferedWriter writer = new BufferedWriter(new FileWriter(logFilePath.toFile(), true))) {
                    writer.write(logEntry); // Write the formatted string.
                    writer.newLine();       // Add a newline to move to the next row for the next entry.
                }
                // Success - exit the retry loop
                return;
            } catch (IOException e) {
                lastException = e;
                // Check if this is a file locking error (common on Windows)
                String errorMsg = e.getMessage();
                boolean isFileLockError = errorMsg != null && (
                    errorMsg.contains("being used by another process") ||
                    errorMsg.contains("cannot access the file") ||
                    errorMsg.contains("access is denied")
                );

                // If it's a file lock error and we have retries left, wait and retry
                if (isFileLockError && attempt < MAX_RETRIES - 1) {
                    try {
                        // Use delay from array, or 0 if index is out of bounds
                        int delay = (attempt < RETRY_DELAYS_MS.length) ? RETRY_DELAYS_MS[attempt] : 0;
                        Thread.sleep(delay);
                    } catch (InterruptedException ie) {
                        Thread.currentThread().interrupt();
                        throw new IOException("Interrupted during retry for " + fileType + " " + logFilePath, ie);
                    }
                    // Continue to next retry attempt
                } else {
                    // Not a file lock error or no retries left - fail immediately
                    break;
                }
            }
        }

        // All retries exhausted or non-lock error - throw exception
        throw new IOException("Error writing to " + fileType + " " + logFilePath + " after " + MAX_RETRIES + " attempts: " + 
               (lastException != null ? lastException.getMessage() : "Unknown error"), lastException);
    }

    /**
     * Logs the daily statistics for a producer agent to its corresponding CSV file.
     * The file is opened in append mode to add a new line without overwriting existing data.
     * Includes retry logic with increasing delays to handle Windows file locking issues.
     * @param day The current simulation day.
     * @param year The current simulation year.
     * @param stock The producer's current stock of corn.
     * @param qtProduced The total quantity of corn produced so far.
     * @param qtSold The total quantity of corn sold so far.
     * @param moneyIn The total revenue received.
     */
    @OPERATION
    void logProducer(int day, int year, double stock, double qtProduced, double qtSold, double moneyIn) {
        // Get the name of the agent calling this operation (e.g., "produtor_MT").
        String agentName = getCurrentOpAgentId().getAgentName();

        // Construct the full path to the log file (e.g., "csv_output/produtores/produtor_MT.csv").
        Path logFilePath = Paths.get(OUTPUT_FILES_PATH, "produtores", agentName + ".csv");

        // Format the data into a single comma-separated string for the CSV line.
        String logEntry = String.join(",",
                String.valueOf(day),
                String.valueOf(year),
                String.valueOf(stock),
                String.valueOf(qtProduced),
                String.valueOf(qtSold),
                String.valueOf(moneyIn)
        );

        try {
            writeToFileWithRetry(logFilePath, logEntry, "producer log file");
        } catch (IOException e) {
            failed("Error writing to producer log file " + logFilePath + ": " + e.getMessage());
            e.printStackTrace();
        }
    }

    /**
     * Logs trader data using arrays to avoid parameter limit issues
     * @param day The current simulation day
     * @param year The current simulation year
     * @param qtBought Array of quantities bought for each state (in STATE_CODES order)
     * @param qtSold Array of quantities sold for each state (in STATE_CODES order)
     * @param moneyIn Array of money received for each state (in STATE_CODES order)
     * @param moneyOut Array of money spent for each state (in STATE_CODES order)
     * @param stock Array of stock for each state (in STATE_CODES order)
     */
    @OPERATION
    void logTrader(int day, int year, Object[] qtBought, Object[] moneyOut, Object[] qtSold, Object[] moneyIn, Object[] stock) {
        String agentName = getCurrentOpAgentId().getAgentName();
        Path logFilePath = Paths.get(OUTPUT_FILES_PATH, "traders", agentName + ".csv");

        List<String> logData = new ArrayList<>();
        logData.add(String.valueOf(day));
        logData.add(String.valueOf(year));

        // Add all state data in the exact order of the CSV headers
        for (int i = 0; i < STATE_CODES.length; i++) {
            logData.add(String.valueOf(qtBought[i]));
            logData.add(String.valueOf(moneyOut[i]));
            logData.add(String.valueOf(qtSold[i]));
            logData.add(String.valueOf(moneyIn[i]));
            logData.add(String.valueOf(stock[i]));
        }

        String logEntry = String.join(",", logData);

        try {
            writeToFileWithRetry(logFilePath, logEntry, "trader log file");
        } catch (IOException e) {
            failed("Error writing to trader log file " + logFilePath + ": " + e.getMessage());
            e.printStackTrace();
        }
    }

    /**
 * Logs the daily statistics for a consumer agent to its CSV file.
 * The file is opened in append mode to add a new line.
 * @param day The current simulation day.
 * @param year The current simulation year.
 * @param qtBought The total quantity of corn bought by the consumer.
 * @param moneySpent The total money spent by the consumer.
 */
@OPERATION
void logConsumer(int day, int year, double qtBought, double moneySpent) {
    // Get the name of the agent calling this operation (e.g., "consumidor_industria_0").
    String agentName = getCurrentOpAgentId().getAgentName();

    // Construct the full path to the log file in the "consumidores" directory.
    Path logFilePath = Paths.get(OUTPUT_FILES_PATH, "consumidores", agentName + ".csv");

    // Format the data into a single comma-separated string.
    // Note: The CSV header "MoneyIn" is from the seller's perspective.
    // For the consumer, this value represents money spent (out).
    String logEntry = String.join(",",
            String.valueOf(day),
            String.valueOf(year),
            String.valueOf(qtBought),
            String.valueOf(moneySpent)
    );

    try {
        writeToFileWithRetry(logFilePath, logEntry, "consumer log file");
    } catch (IOException e) {
        failed("Error writing to consumer log file " + logFilePath + ": " + e.getMessage());
        e.printStackTrace();
    }
}

/**
 * Logs the daily statistics for a port agent to its CSV file.
 * The file is opened in append mode to add a new line.
 * @param day The current simulation day.
 * @param year The current simulation year.
 * @param qtBought The total quantity of corn bought by the port.
 * @param moneySpent The total money spent by the port.
 */
@OPERATION
void logPort(int day, int year, double qtBought, double moneySpent) {
    // Get the name of the agent calling this operation (e.g., "porto_santos").
    String agentName = getCurrentOpAgentId().getAgentName();

    // Construct the full path to the log file in the "portos" directory.
    Path logFilePath = Paths.get(OUTPUT_FILES_PATH, "portos", agentName + ".csv");

    // Format the data into a single comma-separated string.
    String logEntry = String.join(",",
            String.valueOf(day),
            String.valueOf(year),
            String.valueOf(qtBought),
            String.valueOf(moneySpent)
    );

    try {
        writeToFileWithRetry(logFilePath, logEntry, "port log file");
    } catch (IOException e) {
        failed("Error writing to port log file " + logFilePath + ": " + e.getMessage());
        e.printStackTrace();
    }
}

/**
 * Logs the daily statistics for the government agent to its CSV file.
 * The file is opened in append mode to add a new line.
 * @param day The current simulation day.
 * @param year The current simulation year.
 * @param taxRevenue The total tax revenue collected for the day.
 */
@OPERATION
void logGovernment(int day, int year, double taxRevenue, double moneyIn, double moneyOut) {
    // Construct the full path to the government log file.
    Path logFilePath = Paths.get(OUTPUT_FILES_PATH, "governo.csv");

    // Format the data into a single comma-separated string.
    String logEntry = String.join(",",
            String.valueOf(day),
            String.valueOf(year),
            String.valueOf(taxRevenue)
    );

    try {
        writeToFileWithRetry(logFilePath, logEntry, "government log file");
    } catch (IOException e) {
        failed("Error writing to government log file " + logFilePath + ": " + e.getMessage());
        e.printStackTrace();
    }
}

}
