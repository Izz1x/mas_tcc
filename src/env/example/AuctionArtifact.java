package example;

import jason.asSyntax.Atom;
import cartago.*;
import java.util.*;

public class AuctionArtifact extends Artifact {

    String currentWinner = "no_winner";
    double currentPrice = 0.0;
    double currentQuantity = 0.0;
    double minimumPrice = 0.0; // Preço mínimo/reserva do leilão
    Map<String, Double> allBids = new HashMap<>(); // Mapa de agente -> lance máximo do agente


    public static final String[] TRADER_NAMES = {"trader_1", "trader_2", "trader_3", "trader_4"};
    private int simulationScenario = 1; // Default to scenario 1

    public void init(int simulationScenario) {
        this.simulationScenario = simulationScenario;
        // Observable properties for auction state

        
        defineObsProperty("producer_minimum_price", 50.0);
        defineObsProperty("best_bid", 0.0);
        defineObsProperty("last_winning_bid", 60.0);
        defineObsProperty("winner", new Atom(currentWinner));
        defineObsProperty("price", currentPrice);
        defineObsProperty("quantity", currentQuantity);
        defineObsProperty("auction_type", "none"); // "producer" or "trader"
        defineObsProperty("bid_count", 0);
        defineObsProperty("expected_bids", 0);
        defineObsProperty("simulation_scenario", simulationScenario);
    }

    @OPERATION 
    public void startProducerAuction(String producerName, double quantity, double minPrice) {
        try {
            var agentProducer = getCurrentOpAgentId().getAgentName();
            defineObsProperty("producer", new Atom(agentProducer));
            getObsProperty("auction_type").updateValue("producer");
            getObsProperty("best_bid").updateValue(minPrice);
            getObsProperty("quantity").updateValue(quantity);
            // Set expected_bids based on scenario
            int expectedBids = (simulationScenario == 1) ? 3 : 4; // 2 traders in scenario 1, 3 in scenario 2
            getObsProperty("expected_bids").updateValue(expectedBids);
            getObsProperty("bid_count").updateValue(0);
            currentWinner = "no_winner";
            currentPrice = minPrice;
            currentQuantity = quantity;
            minimumPrice = minPrice; // Armazenar preço mínimo para Vickrey
            allBids.clear(); // Limpar lances anteriores
            defineObsProperty("running", "yes");
            defineObsProperty("task", "corn_auction_" + producerName);
        } catch (Exception e) {
            e.printStackTrace();
        }
    }
    
    @OPERATION 
    public void startTraderAuction(String traderName, String state, double quantity, double minPrice) {
        try {
            if (hasObsProperty("running")){
                failed("The auction is already running!");}
            var agentTrader = getCurrentOpAgentId().getAgentName();
            defineObsProperty("trader", new Atom(agentTrader));
            defineObsProperty("state_producer", new Atom(state));
            getObsProperty("auction_type").updateValue("trader");
            getObsProperty("best_bid").updateValue(minPrice);
            getObsProperty("quantity").updateValue(quantity);
            if (traderName.equals("trader_4")) {
                getObsProperty("expected_bids").updateValue(3); // 3 consumers + 4 ports
            } else {
                getObsProperty("expected_bids").updateValue(7); // 3 consumers
            }
            getObsProperty("bid_count").updateValue(0);
            currentWinner = "no_winner";
            currentPrice = minPrice;
            currentQuantity = quantity;
            minimumPrice = minPrice; // Armazenar preço mínimo para Vickrey
            allBids.clear(); 
            defineObsProperty("running", "yes");
            defineObsProperty("task", "trader_auction_" + traderName + "_" + state);
        
    } catch (Exception e) {
        e.printStackTrace();
    }
    }

    @OPERATION 
    public void stop() {
        if (!getObsProperty("running").stringValue().equals("yes"))
            failed("The auction is not running!");

        // Calcular vencedor e preço usando mecanismo Vickrey
        calculateVickreyWinner();
        
        getObsProperty("winner").updateValue(new Atom(currentWinner));
        getObsProperty("price").updateValue(currentPrice);
        
        // Save winning bid to last_winning_bid if there was a winner
        if (!currentWinner.equals("no_winner")) {
            getObsProperty("last_winning_bid").updateValue(currentPrice);
        }
        
        // Remove bids_finished property
        try {
            removeObsProperty("bids_finished");
        } catch (Exception e) {
            // Property might not exist, ignore
            e.printStackTrace();
        }
        removeObsProperty("running");
        removeObsProperty("task");
    }

    /**
     * Calcula o vencedor e o preço usando o mecanismo Vickrey:
     * - Vencedor: agente com maior lance
     * - Preço: segundo maior lance distinto (ou preço mínimo se houver apenas um lance)
     */
    private void calculateVickreyWinner() {
        if (allBids.isEmpty()) {
            // Nenhum lance recebido
            currentWinner = "no_winner";
            currentPrice = minimumPrice;
            return;
        }
        
        // Coletar todos os lances únicos e ordená-los em ordem decrescente
        Set<Double> uniqueBids = new TreeSet<>(Collections.reverseOrder());
        uniqueBids.addAll(allBids.values());
        
        // Encontrar o maior lance e seu agente
        double highestBid = uniqueBids.iterator().next();
        String winner = null;
        for (Map.Entry<String, Double> entry : allBids.entrySet()) {
            // Usar Double.compare para comparação segura de doubles
            if (Double.compare(entry.getValue(), highestBid) == 0) {
                winner = entry.getKey();
                break; // Pega o primeiro agente com o maior lance
            }
        }
        
        currentWinner = winner;
        
        // Calcular preço Vickrey (segundo maior lance distinto)
        if (uniqueBids.size() == 1) {
            // Caso especial: apenas um lance único (todos os lances são iguais ou apenas um agente)
            // Usar preço mínimo conforme especificado
            currentPrice = minimumPrice;
        } else {
            // Pegar o segundo maior lance distinto
            Iterator<Double> it = uniqueBids.iterator();
            it.next(); // Pular o maior
            currentPrice = it.next(); // Segundo maior
        }
    }

    @OPERATION 
    public void bid(double bidValue) {
        String agentName = getCurrentOpAgentId().getAgentName();
        if (hasObsProperty("running")) {
            // failed("You cannot bid for this auction, it is not running!");
        }

        int bidsBefore = allBids.size();
        
        // Armazenar o lance (mantendo o maior lance de cada agente)
        if (!allBids.containsKey(agentName) || bidValue > allBids.get(agentName)) {
            allBids.put(agentName, bidValue);
        }
        
        // Atualizar best_bid para manter compatibilidade com código existente
        ObsProperty opCurrentValue = getObsProperty("best_bid");
        if (bidValue > opCurrentValue.doubleValue()) {
            opCurrentValue.updateValue(bidValue);
            currentWinner = agentName;
            currentPrice = bidValue;
        }
        // Increment bid_count if a new unique agent bid
        int bidsAfter = allBids.size();
        if (bidsAfter > bidsBefore) {
            getObsProperty("bid_count").updateValue(bidsAfter);
            
            // Check if we have received all expected bids
            int expectedBids = (int)getObsProperty("expected_bids").intValue();
            if (bidsAfter == expectedBids) {
                try {
                    defineObsProperty("bids_finished", "yes");
                } catch (Exception e) {
                    e.printStackTrace();
                }
            }
        }
    }

    @OPERATION 
    public void reset() {
        // Reset all internal state
        currentWinner = "no_winner";
        currentPrice = 0.0;
        currentQuantity = 0.0;
        minimumPrice = 0.0;
        allBids.clear(); // Limpar todos os lances
        
        // Reset observable properties
        getObsProperty("best_bid").updateValue(0.0);
        getObsProperty("winner").updateValue(new Atom("no_winner"));
        getObsProperty("price").updateValue(0.0);
        getObsProperty("quantity").updateValue(0.0);
        getObsProperty("auction_type").updateValue("none");
        getObsProperty("bid_count").updateValue(0);
        getObsProperty("expected_bids").updateValue(0);
        updateObsProperty("winner", new Atom("no_winner"));
        // Clear any additional properties that might exist
        
        if (hasObsProperty("trader")) {
            removeObsProperty("trader");
        }
        if (hasObsProperty("state_producer")) {
            removeObsProperty("state_producer");
        }
        if (hasObsProperty("task")) {
            removeObsProperty("task");
        }
        if (hasObsProperty("bids_finished")) {
            removeObsProperty("bids_finished");
        }
        if (hasObsProperty("running")) {
            removeObsProperty("running");
        }
        if (hasObsProperty("producer")) {
            removeObsProperty("producer");
        }
        if (hasObsProperty("state_producer")) {
            removeObsProperty("state_producer");
        }
    }
}
