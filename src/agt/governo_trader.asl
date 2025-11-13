// trader_1.asl
// Agente trader que recebe milho e distribui para consumidores e portos

!start.

// Inicialização do trader
+!start: true <-
    .my_name(MyName);
    .print("Trader ", MyName, " iniciado");
    !create_auction_artifacts;
    incrementAgentsReady.

// Create auction artifacts for each ProducerState once at startup
+!create_auction_artifacts: true <-
    .my_name(MyName);
    ?simulation_scenario(Scenario);
    
    // Create auction artifact for MT (Mato Grosso)
    .concat("trader_auction_", MyName, "_produtor_MT", MTArtifactName);
    makeArtifact(MTArtifactName, "example.AuctionArtifact", [Scenario], MTArtId);
    MyName::focus(MTArtId);  // Initialize with clean ProducerState
    
    // Create auction artifact for PR (Paraná) - when enabled
    .concat("trader_auction_", MyName, "_produtor_PR", PRArtifactName);
    makeArtifact(PRArtifactName, "example.AuctionArtifact", [Scenario], PRArtId);
    MyName::focus(PRArtId);
    
    // Create auction artifact for GO (Goiás)
    .concat("trader_auction_", MyName, "_produtor_GO", GOArtifactName);
    makeArtifact(GOArtifactName, "example.AuctionArtifact", [Scenario], GOArtId);
    MyName::focus(GOArtId);
    
    // Create auction artifact for MS (Mato Grosso do Sul)
    .concat("trader_auction_", MyName, "_produtor_MS", MSArtifactName);
    makeArtifact(MSArtifactName, "example.AuctionArtifact", [Scenario], MSArtId);
    MyName::focus(MSArtId);
    
    // Create auction artifact for RS (Rio Grande do Sul)
    .concat("trader_auction_", MyName, "_produtor_RS", RSArtifactName);
    makeArtifact(RSArtifactName, "example.AuctionArtifact", [Scenario], RSArtId);
    MyName::focus(RSArtId);
    
    // Create auction artifact for SP (São Paulo)
    .concat("trader_auction_", MyName, "_produtor_SP", SPArtifactName);
    makeArtifact(SPArtifactName, "example.AuctionArtifact", [Scenario], SPArtId);
    MyName::focus(SPArtId);
    
    // Create auction artifact for MG (Minas Gerais)
    .concat("trader_auction_", MyName, "_produtor_MG", MGArtifactName);
    makeArtifact(MGArtifactName, "example.AuctionArtifact", [Scenario], MGArtId);
    MyName::focus(MGArtId);
    
    // Create auction artifact for BA (Bahia)
    .concat("trader_auction_", MyName, "_produtor_BA", BAArtifactName);
    makeArtifact(BAArtifactName, "example.AuctionArtifact", [Scenario], BAArtId);
    MyName::focus(BAArtId);
    
    // Create auction artifact for SC (Santa Catarina)
    .concat("trader_auction_", MyName, "_produtor_SC", SCArtifactName);
    makeArtifact(SCArtifactName, "example.AuctionArtifact", [Scenario], SCArtId);
    MyName::focus(SCArtId);
    
    // Create auction artifact for MA (Maranhão)
    .concat("trader_auction_", MyName, "_produtor_MA", MAArtifactName);
    makeArtifact(MAArtifactName, "example.AuctionArtifact", [Scenario], MAArtId);
    MyName::focus(MAArtId);
    
    // Create auction artifact for PI (Piauí)
    .concat("trader_auction_", MyName, "_produtor_PI", PIArtifactName);
    makeArtifact(PIArtifactName, "example.AuctionArtifact", [Scenario], PIArtId);
    MyName::focus(PIArtId);
    
    // Create auction artifact for TO (Tocantins)
    .concat("trader_auction_", MyName, "_produtor_TO", TOArtifactName);
    makeArtifact(TOArtifactName, "example.AuctionArtifact", [Scenario], TOArtId);
    MyName::focus(TOArtId);
    
    // Create auction artifact for DF (Distrito Federal)
    .concat("trader_auction_", MyName, "_produtor_DF", DFArtifactName);
    makeArtifact(DFArtifactName, "example.AuctionArtifact", [Scenario], DFArtId);
    MyName::focus(DFArtId);
    
    // Create auction artifact for AC (Acre)
    .concat("trader_auction_", MyName, "_produtor_AC", ACArtifactName);
    makeArtifact(ACArtifactName, "example.AuctionArtifact", [Scenario], ACArtId);
    MyName::focus(ACArtId);
    
    // Create auction artifact for AL (Alagoas)
    .concat("trader_auction_", MyName, "_produtor_AL", ALArtifactName);
    makeArtifact(ALArtifactName, "example.AuctionArtifact", [Scenario], ALArtId);
    MyName::focus(ALArtId);
    
    // Create auction artifact for AP (Amapá)
    .concat("trader_auction_", MyName, "_produtor_AP", APArtifactName);
    makeArtifact(APArtifactName, "example.AuctionArtifact", [Scenario], APArtId);
    MyName::focus(APArtId);
    
    // Create auction artifact for AM (Amazonas)
    .concat("trader_auction_", MyName, "_produtor_AM", AMArtifactName);
    makeArtifact(AMArtifactName, "example.AuctionArtifact", [Scenario], AMArtId);
    MyName::focus(AMArtId);
    
    // Create auction artifact for CE (Ceará)
    .concat("trader_auction_", MyName, "_produtor_CE", CEArtifactName);
    makeArtifact(CEArtifactName, "example.AuctionArtifact", [Scenario], CEArtId);
    MyName::focus(CEArtId);
    
    // Create auction artifact for ES (Espírito Santo)
    .concat("trader_auction_", MyName, "_produtor_ES", ESArtifactName);
    makeArtifact(ESArtifactName, "example.AuctionArtifact", [Scenario], ESArtId);
    MyName::focus(ESArtId);
    
    // Create auction artifact for PA (Pará)
    .concat("trader_auction_", MyName, "_produtor_PA", PAArtifactName);
    makeArtifact(PAArtifactName, "example.AuctionArtifact", [Scenario], PAArtId);
    MyName::focus(PAArtId);
    
    // Create auction artifact for PB (Paraíba)
    .concat("trader_auction_", MyName, "_produtor_PB", PBArtifactName);
    makeArtifact(PBArtifactName, "example.AuctionArtifact", [Scenario], PBArtId);
    MyName::focus(PBArtId);
    
    // Create auction artifact for PE (Pernambuco)
    .concat("trader_auction_", MyName, "_produtor_PE", PEArtifactName);
    makeArtifact(PEArtifactName, "example.AuctionArtifact", [Scenario], PEArtId);
    MyName::focus(PEArtId);
    
    // Create auction artifact for RJ (Rio de Janeiro)
    .concat("trader_auction_", MyName, "_produtor_RJ", RJArtifactName);
    makeArtifact(RJArtifactName, "example.AuctionArtifact", [Scenario], RJArtId);
    MyName::focus(RJArtId);
    
    // Create auction artifact for RN (Rio Grande do Norte)
    .concat("trader_auction_", MyName, "_produtor_RN", RNArtifactName);
    makeArtifact(RNArtifactName, "example.AuctionArtifact", [Scenario], RNArtId);
    MyName::focus(RNArtId);
    
    // Create auction artifact for RO (Rondônia)
    .concat("trader_auction_", MyName, "_produtor_RO", ROArtifactName);
    makeArtifact(ROArtifactName, "example.AuctionArtifact", [Scenario], ROArtId);
    MyName::focus(ROArtId);
    
    // Create auction artifact for RR (Roraima)
    .concat("trader_auction_", MyName, "_produtor_RR", RRArtifactName);
    makeArtifact(RRArtifactName, "example.AuctionArtifact", [Scenario], RRArtId);
    MyName::focus(RRArtId);
    
    // Create auction artifact for SE (Sergipe)
    .concat("trader_auction_", MyName, "_produtor_SE", SEArtifactName);
    makeArtifact(SEArtifactName, "example.AuctionArtifact", [Scenario], SEArtId);
    MyName::focus(SEArtId);

    .print("Trader finished creating auction artifacts").

// Reage ao início do dia dado pelo governo
+!start_day(Day): true <-
    -+total_trades(0);
    -+day(Day);
    .my_name(MyName);
    !reset_daily_log_beliefs;
    MyName::reset;
    incrementAgentsReadyForPhase1.

+!reset_daily_log_beliefs: true <-
    // Mato Grosso (MT)
    -corn_bought(produtor_MT, _);
    +corn_bought(produtor_MT, 0.0);
    -corn_sold(produtor_MT, _);
    +corn_sold(produtor_MT, 0.0);
    -money_out(produtor_MT, _);
    +money_out(produtor_MT, 0.0);
    -money_in(produtor_MT, _);
    +money_in(produtor_MT, 0.0);

    // --- Paraná (PR) ---
    -corn_bought(produtor_PR, _);
    +corn_bought(produtor_PR, 0.0);
    -corn_sold(produtor_PR, _);
    +corn_sold(produtor_PR, 0.0);
    -money_out(produtor_PR, _);
    +money_out(produtor_PR, 0.0);
    -money_in(produtor_PR, _);
    +money_in(produtor_PR, 0.0);

    // --- Goiás (GO) ---
    -corn_bought(produtor_GO, _);
    +corn_bought(produtor_GO, 0.0);
    -corn_sold(produtor_GO, _);
    +corn_sold(produtor_GO, 0.0);
    -money_out(produtor_GO, _);
    +money_out(produtor_GO, 0.0);
    -money_in(produtor_GO, _);
    +money_in(produtor_GO, 0.0);

    // --- Mato Grosso do Sul (MS) ---
    -corn_bought(produtor_MS, _);
    +corn_bought(produtor_MS, 0.0);
    -corn_sold(produtor_MS, _);
    +corn_sold(produtor_MS, 0.0);
    -money_out(produtor_MS, _);
    +money_out(produtor_MS, 0.0);
    -money_in(produtor_MS, _);
    +money_in(produtor_MS, 0.0);

    // --- Rio Grande do Sul (RS) ---
    -corn_bought(produtor_RS, _);
    +corn_bought(produtor_RS, 0.0);
    -corn_sold(produtor_RS, _);
    +corn_sold(produtor_RS, 0.0);
    -money_out(produtor_RS, _);
    +money_out(produtor_RS, 0.0);
    -money_in(produtor_RS, _);
    +money_in(produtor_RS, 0.0);

    // --- São Paulo (SP) ---
    -corn_bought(produtor_SP, _);
    +corn_bought(produtor_SP, 0.0);
    -corn_sold(produtor_SP, _);
    +corn_sold(produtor_SP, 0.0);
    -money_out(produtor_SP, _);
    +money_out(produtor_SP, 0.0);
    -money_in(produtor_SP, _);
    +money_in(produtor_SP, 0.0);

    // --- Minas Gerais (MG) ---
    -corn_bought(produtor_MG, _);
    +corn_bought(produtor_MG, 0.0);
    -corn_sold(produtor_MG, _);
    +corn_sold(produtor_MG, 0.0);
    -money_out(produtor_MG, _);
    +money_out(produtor_MG, 0.0);
    -money_in(produtor_MG, _);
    +money_in(produtor_MG, 0.0);

    // --- Bahia (BA) ---
    -corn_bought(produtor_BA, _);
    +corn_bought(produtor_BA, 0.0);
    -corn_sold(produtor_BA, _);
    +corn_sold(produtor_BA, 0.0);
    -money_out(produtor_BA, _);
    +money_out(produtor_BA, 0.0);
    -money_in(produtor_BA, _);
    +money_in(produtor_BA, 0.0);

    // --- Santa Catarina (SC) ---
    -corn_bought(produtor_SC, _);
    +corn_bought(produtor_SC, 0.0);
    -corn_sold(produtor_SC, _);
    +corn_sold(produtor_SC, 0.0);
    -money_out(produtor_SC, _);
    +money_out(produtor_SC, 0.0);
    -money_in(produtor_SC, _);
    +money_in(produtor_SC, 0.0);

    // --- Maranhão (MA) ---
    -corn_bought(produtor_MA, _);
    +corn_bought(produtor_MA, 0.0);
    -corn_sold(produtor_MA, _);
    +corn_sold(produtor_MA, 0.0);
    -money_out(produtor_MA, _);
    +money_out(produtor_MA, 0.0);
    -money_in(produtor_MA, _);
    +money_in(produtor_MA, 0.0);

    // --- Piauí (PI) ---
    -corn_bought(produtor_PI, _);
    +corn_bought(produtor_PI, 0.0);
    -corn_sold(produtor_PI, _);
    +corn_sold(produtor_PI, 0.0);
    -money_out(produtor_PI, _);
    +money_out(produtor_PI, 0.0);
    -money_in(produtor_PI, _);
    +money_in(produtor_PI, 0.0);

    // --- Tocantins (TO) ---
    -corn_bought(produtor_TO, _);
    +corn_bought(produtor_TO, 0.0);
    -corn_sold(produtor_TO, _);
    +corn_sold(produtor_TO, 0.0);
    -money_out(produtor_TO, _);
    +money_out(produtor_TO, 0.0);
    -money_in(produtor_TO, _);
    +money_in(produtor_TO, 0.0);

    // --- Distrito Federal (DF) ---
    -corn_bought(produtor_DF, _);
    +corn_bought(produtor_DF, 0.0);
    -corn_sold(produtor_DF, _);
    +corn_sold(produtor_DF, 0.0);
    -money_out(produtor_DF, _);
    +money_out(produtor_DF, 0.0);
    -money_in(produtor_DF, _);
    +money_in(produtor_DF, 0.0);

    // --- Acre (AC) ---
    -corn_bought(produtor_AC, _);
    +corn_bought(produtor_AC, 0.0);
    -corn_sold(produtor_AC, _);
    +corn_sold(produtor_AC, 0.0);
    -money_out(produtor_AC, _);
    +money_out(produtor_AC, 0.0);
    -money_in(produtor_AC, _);
    +money_in(produtor_AC, 0.0);

    // --- Alagoas (AL) ---
    -corn_bought(produtor_AL, _);
    +corn_bought(produtor_AL, 0.0);
    -corn_sold(produtor_AL, _);
    +corn_sold(produtor_AL, 0.0);
    -money_out(produtor_AL, _);
    +money_out(produtor_AL, 0.0);
    -money_in(produtor_AL, _);
    +money_in(produtor_AL, 0.0);

    // --- Amapá (AP) ---
    -corn_bought(produtor_AP, _);
    +corn_bought(produtor_AP, 0.0);
    -corn_sold(produtor_AP, _);
    +corn_sold(produtor_AP, 0.0);
    -money_out(produtor_AP, _);
    +money_out(produtor_AP, 0.0);
    -money_in(produtor_AP, _);
    +money_in(produtor_AP, 0.0);

    // --- Amazonas (AM) ---
    -corn_bought(produtor_AM, _);
    +corn_bought(produtor_AM, 0.0);
    -corn_sold(produtor_AM, _);
    +corn_sold(produtor_AM, 0.0);
    -money_out(produtor_AM, _);
    +money_out(produtor_AM, 0.0);
    -money_in(produtor_AM, _);
    +money_in(produtor_AM, 0.0);

    // --- Ceará (CE) ---
    -corn_bought(produtor_CE, _);
    +corn_bought(produtor_CE, 0.0);
    -corn_sold(produtor_CE, _);
    +corn_sold(produtor_CE, 0.0);
    -money_out(produtor_CE, _);
    +money_out(produtor_CE, 0.0);
    -money_in(produtor_CE, _);
    +money_in(produtor_CE, 0.0);

    // --- Espírito Santo (ES) ---
    -corn_bought(produtor_ES, _);
    +corn_bought(produtor_ES, 0.0);
    -corn_sold(produtor_ES, _);
    +corn_sold(produtor_ES, 0.0);
    -money_out(produtor_ES, _);
    +money_out(produtor_ES, 0.0);
    -money_in(produtor_ES, _);
    +money_in(produtor_ES, 0.0);

    // --- Pará (PA) ---
    -corn_bought(produtor_PA, _);
    +corn_bought(produtor_PA, 0.0);
    -corn_sold(produtor_PA, _);
    +corn_sold(produtor_PA, 0.0);
    -money_out(produtor_PA, _);
    +money_out(produtor_PA, 0.0);
    -money_in(produtor_PA, _);
    +money_in(produtor_PA, 0.0);

    // --- Paraíba (PB) ---
    -corn_bought(produtor_PB, _);
    +corn_bought(produtor_PB, 0.0);
    -corn_sold(produtor_PB, _);
    +corn_sold(produtor_PB, 0.0);
    -money_out(produtor_PB, _);
    +money_out(produtor_PB, 0.0);
    -money_in(produtor_PB, _);
    +money_in(produtor_PB, 0.0);

    // --- Pernambuco (PE) ---
    -corn_bought(produtor_PE, _);
    +corn_bought(produtor_PE, 0.0);
    -corn_sold(produtor_PE, _);
    +corn_sold(produtor_PE, 0.0);
    -money_out(produtor_PE, _);
    +money_out(produtor_PE, 0.0);
    -money_in(produtor_PE, _);
    +money_in(produtor_PE, 0.0);

    // --- Rio de Janeiro (RJ) ---
    -corn_bought(produtor_RJ, _);
    +corn_bought(produtor_RJ, 0.0);
    -corn_sold(produtor_RJ, _);
    +corn_sold(produtor_RJ, 0.0);
    -money_out(produtor_RJ, _);
    +money_out(produtor_RJ, 0.0);
    -money_in(produtor_RJ, _);
    +money_in(produtor_RJ, 0.0);

    // --- Rio Grande do Norte (RN) ---
    -corn_bought(produtor_RN, _);
    +corn_bought(produtor_RN, 0.0);
    -corn_sold(produtor_RN, _);
    +corn_sold(produtor_RN, 0.0);
    -money_out(produtor_RN, _);
    +money_out(produtor_RN, 0.0);
    -money_in(produtor_RN, _);
    +money_in(produtor_RN, 0.0);

    // --- Rondônia (RO) ---
    -corn_bought(produtor_RO, _);
    +corn_bought(produtor_RO, 0.0);
    -corn_sold(produtor_RO, _);
    +corn_sold(produtor_RO, 0.0);
    -money_out(produtor_RO, _);
    +money_out(produtor_RO, 0.0);
    -money_in(produtor_RO, _);
    +money_in(produtor_RO, 0.0);

    // --- Roraima (RR) ---
    -corn_bought(produtor_RR, _);
    +corn_bought(produtor_RR, 0.0);
    -corn_sold(produtor_RR, _);
    +corn_sold(produtor_RR, 0.0);
    -money_out(produtor_RR, _);
    +money_out(produtor_RR, 0.0);
    -money_in(produtor_RR, _);
    +money_in(produtor_RR, 0.0);

    // --- Sergipe (SE) ---
    -corn_bought(produtor_SE, _);
    +corn_bought(produtor_SE, 0.0);
    -corn_sold(produtor_SE, _);
    +corn_sold(produtor_SE, 0.0);
    -money_out(produtor_SE, _);
    +money_out(produtor_SE, 0.0);
    -money_in(produtor_SE, _);
    +money_in(produtor_SE, 0.0). // Final action ends with a period

+!focus(AuctionName): true <-
    .my_name(MyName);
    lookupArtifact(AuctionName, ToolId);
    focus(ToolId).

+task(D)[artifact_id(AId)] : running("yes")[artifact_id(AId)] &
    my_cost(C) &
    my_learning_rate(W_new) &
    my_resale_belief(E_old) &
    p_domestic_max(P_dom) &
    p_domestic_tax_rate(T_dom)
    <-
    .my_name(MyName);

    // --- 2. Calculate Target Revenue (THE KEY DIFFERENCE) ---
    // This agent's target is *always* the domestic price.
    // It IGNORES the p_intl_today benchmark.
    Target_Revenue = P_dom * (1.0 - T_dom); // e.g., 90 * (1 - 0.0) = 90
    
    // --- 3. Update Adaptive Belief (Passive Learning) ---
    // This agent's belief will quickly "learn" its target (90)
    // and then stay there, as the target never changes.
    W_old = 1.0 - W_new;
    E_new = (E_old * W_old) + (Target_Revenue * W_new);
    
    // This is the "passive learning" update. It saves the new belief
    // immediately, which solves the "losing streak" problem.
    -+my_resale_belief(E_new);

    // --- 4. Calculate True Value (Factor 1: My Costs) ---
    // This will stabilize at (90 - C)
    V_true = E_new - C;

    // --- 5. Add Randomness (Factor 3: Epsilon) ---
    .random(R); 
    Epsilon = (R * 0.5) - 0.25; 
    
    MyBid = V_true + Epsilon;
    .print("@@@ @@@ @@@ ", MyName, " (Reserve) bidding: ", MyBid, " (Target=", Target_Revenue, ")");
    bid(MyBid)[artifact_id(AId)].

// Watch for winner announcements from auction artifacts
@update_atomic[atomic]
+winner(W)[artifact_id(AId)] : .my_name(W) <-
    .my_name(MyName);
    ?quantity(Quantity)[artifact_id(AId)];
    ?price(Price)[artifact_id(AId)];
    ?producer(Producer)[artifact_id(AId)];
    
    TotalCost = Price * Quantity;
    -money_out(Producer, _);
    +money_out(Producer, TotalCost);
    -corn_bought(Producer, _);
    +corn_bought(Producer, Quantity);
    ?stock(Producer, OldStock);
    NewStock = OldStock + Quantity;
    -stock(Producer, _);
    +stock(Producer, NewStock);
    -daily_production(Producer, _);
    +daily_production(Producer, Quantity).


// Reactive plan for phase 2
+current_phase(2): true <-
    !start_selling.

// Start selling stock to all buyers (consumers and ports)
+!start_selling: true <-
    .my_name(MyName);
    !sell_to_all_buyers.

// Sell to all buyers (consumers and ports) in ProducerState-specific auctions
+!sell_to_all_buyers: true <-
    .my_name(MyName);
    !sell_ProducerState_stock("MT", produtor_MT);
    !sell_ProducerState_stock("PR", produtor_PR);
    !sell_ProducerState_stock("GO", produtor_GO);
    !sell_ProducerState_stock("MS", produtor_MS);
    !sell_ProducerState_stock("RS", produtor_RS);
    !sell_ProducerState_stock("SP", produtor_SP);
    !sell_ProducerState_stock("MG", produtor_MG);
    !sell_ProducerState_stock("BA", produtor_BA);
    !sell_ProducerState_stock("SC", produtor_SC);
    !sell_ProducerState_stock("MA", produtor_MA);
    !sell_ProducerState_stock("PI", produtor_PI);
    !sell_ProducerState_stock("TO", produtor_TO);
    !sell_ProducerState_stock("DF", produtor_DF);
    !sell_ProducerState_stock("AC", produtor_AC);
    !sell_ProducerState_stock("AL", produtor_AL);
    !sell_ProducerState_stock("AP", produtor_AP);
    !sell_ProducerState_stock("AM", produtor_AM);
    !sell_ProducerState_stock("CE", produtor_CE);
    !sell_ProducerState_stock("ES", produtor_ES);
    !sell_ProducerState_stock("PA", produtor_PA);
    !sell_ProducerState_stock("PB", produtor_PB);
    !sell_ProducerState_stock("PE", produtor_PE);
    !sell_ProducerState_stock("RJ", produtor_RJ);
    !sell_ProducerState_stock("RN", produtor_RN);
    !sell_ProducerState_stock("RO", produtor_RO);
    !sell_ProducerState_stock("RR", produtor_RR);
    !sell_ProducerState_stock("SE", produtor_SE);

    .print("Trader ", MyName, " vendeu estoque para todos os compradores").


@sell_ProducerState_stock[atomic]
+!sell_ProducerState_stock(ProducerState, Producer): 
    p_intl_today(P_intl) &
    p_domestic_max(P_dom_max) &
    daily_production(Producer, DailyProd) &
    stock_cap_multiplier(Multiplier) & 
    stock(Producer, S) & S > 0.0
    <-
    ?stock(Producer, Stock);
    ListOfBuyers = [consumidor_industria_1, consumidor_industria_2, consumidor_industria_3];

    .my_name(MyName);
    
    // --- 3. "Surplus Dump" Logic (Always runs) ---
    Cap = DailyProd * Multiplier;
    Surplus = Stock - Cap;
    if (Surplus > 0.0) {
        Amount_To_Sell_Surplus = Surplus;
        .print(MyName, " (Reserve) Over cap for ", Producer, ". Dumping surplus: ", Amount_To_Sell_Surplus);
    } else {
        Amount_To_Sell_Surplus = 0.0;
    }

    // --- 4. "Panic Sell" Logic (Runs only if price is high) ---
    // This sells a fraction of the stock that is *under* the cap.
    Stock_Under_Cap = Stock - Amount_To_Sell_Surplus;
    
    if (P_intl > P_dom_max & Stock_Under_Cap > 0.0) {
        // --- "SELL PERIOD" ---
        .print(MyName, " (Reserve) Int'l price (", P_intl, ") is HIGH. Calculating panic release...");

        // Calculate "Price-Gap" Release Amount
        P_base = P_dom_max;
        P_max_pressure = 180.0;    // The price for a "max panic" 10% release
        Max_Release_Percent = 0.1; // 10% daily max
 
        PressureFactor = (P_intl - P_base) / (P_max_pressure - P_base);
        
        // Ensure PressureFactor is at least 0
        .max([0.0, PressureFactor], Clamped_Pressure_Min);
        // Ensure the result is at most 1
        .min([1.0, Clamped_Pressure_Min], Clamped_Pressure_Max);
        
        ReleaseFactor = Max_Release_Percent * Clamped_Pressure_Max;
        
        // IMPORTANT: Calculate panic sell based on *Stock_Under_Cap*
        Amount_To_Sell_Panic = Stock_Under_Cap * ReleaseFactor;
        
    } else {
        // --- "BUY PERIOD" ---
        // Int'l price is low. Hold stock (under the cap).
        // Amount_To_Sell_Panic stays 0.0
        Amount_To_Sell_Panic = 0.0;
    };

    // --- 5. Calculate Final Amount ---
    
    // Step 1: Calculate the initial sum
    Total_To_Sell_Initial = Amount_To_Sell_Surplus + Amount_To_Sell_Panic;
    // Step 2: "Clean up" the (0, 1) case by creating a new variable.
    // This is the .asl replacement for: if (Total > 0 & Total < 1) { Total = 1.0 }
    if (Total_To_Sell_Initial > 0.0 & Total_To_Sell_Initial < 1.0) { 
        Total_To_Sell_Cleaned = 1.0;
    } else {
        Total_To_Sell_Cleaned = Total_To_Sell_Initial;
    };
    // Step 3: Ensure it's not negative (as in your original logic)
    .max([0.0, Total_To_Sell_Cleaned], Final_Amount_To_Sell_Positive);
    
    // Step 4: Ensure it's not more than we have in stock
    // This gives us the *final* variable to use in the auction.
    .min([Stock, Final_Amount_To_Sell_Positive], Final_Amount_To_Sell);

    // --- 6. Start the Auction (DOMESTIC BUYERS ONLY) ---
   
    .concat("trader_auction_", MyName, "_", Producer, ArtifactName);
    lookupArtifact(ArtifactName, ArtifactId);
    MyName::reset[artifact_id(ArtifactId)];
    .send(ListOfBuyers, achieve, focus(ArtifactName));
    .wait(5);
    
    // --- 7. Sell the *calculated* amount (which could be 0) ---
    MyName::startTraderAuction(MyName, Producer, Final_Amount_To_Sell, 0.0)[artifact_id(ArtifactId)].

@sell_ProducerState_stock_skip[atomic]
+!sell_ProducerState_stock(ProducerState, Producer): stock(Producer, S) & S <= 0.0 <-
    incrementTotalTraderAuctionsCompleted.

+NS::bids_finished("yes")[artifact_id(AId)]: .my_name(NS) & 
        NS::auction_type("trader")[artifact_id(AId)] & 
        NS::running("yes")[artifact_id(AId)] <-
    NS::stop[artifact_id(AId)];
    !handle_trader_auction_completion(AId).

// Handle trader auction completion (learning logic + winner check)
+!handle_trader_auction_completion(ArtifactId): 
    .my_name(MyName) &
    my_resale_belief(OldBelief) &
    my_learning_rate(W_new)
    <-
    .my_name(MyName);
    ?NS::state_producer(Producer)[artifact_id(ArtifactId)];
    
    // --- INÍCIO DA LÓGICA DE APRENDIZAGEM ---
    ?NS::last_winning_bid(SalePrice)[artifact_id(ArtifactId)];
    ?NS::quantity(Quantity)[artifact_id(ArtifactId)];
    if (Quantity > 0.0) {
        W_old = 1 - W_new;
        E_new = (OldBelief * W_old) + (SalePrice * W_new);
        -+my_resale_belief(E_new);
    };
    // --- FIM DA LÓGICA DE APRENDIZAGEM ---

    !check_trader_winner_with_artifact(MyName, ArtifactId).

// Check trader auction winner using artifact_id (same pattern as producer)
+!check_trader_winner_with_artifact(MyName, ArtifactId): true <-
    ?NS::winner(Winner)[artifact_id(ArtifactId)];
    ?NS::price(Price)[artifact_id(ArtifactId)];
    ?NS::quantity(Quantity)[artifact_id(ArtifactId)];
    ?NS::state_producer(Producer)[artifact_id(ArtifactId)];
    
    if (Winner == no_winner) {
        incrementAgentsToLog;
    } else {
        !complete_buyer_trade(Winner, Price, Quantity, Producer);
    };
    incrementTotalTraderAuctionsCompleted.

// Check trader auction winner for specific Producer (legacy - kept for compatibility)
+!check_trader_winner(Producer): true <-
    .my_name(MyName);
    .concat("trader_auction_", MyName, "_", Producer, ArtifactName);
    lookupArtifact(ArtifactName, ArtifactId);
    !check_trader_winner_with_artifact(MyName, ArtifactId).


// Complete buyer trade (unified for consumers and ports)
+!complete_buyer_trade(Winner, Price, Quantity, Producer): true <-    
    // Calculate gross amount received
    ?money_in(Producer, OldReceived);
    TotalReceived = Price * Quantity;
    .my_name(MyName);
    
    // Check if winner is a domestic consumer (consumidor_industria) or export (porto)
    if (.substring("consumidor_industria", Winner)) {
        // Domestic sale - apply 12% tax and deduct from received amount
        ?p_domestic_tax_rate(TaxRate);
        TaxAmount = TotalReceived * TaxRate;
        NetReceived = TotalReceived - TaxAmount;
        -money_in(Producer, _);
        +money_in(Producer, NetReceived);
        .send(governo, achieve, tax_payment(TaxAmount));
    } else {
        // Export sale - no tax, register gross amount
        ?p_export_tax_rate(TaxRate);
        TaxAmount = TotalReceived * TaxRate;
        NetReceived = TotalReceived - TaxAmount;
        -money_in(Producer, _);
        +money_in(Producer, NetReceived);
        .send(governo, achieve, tax_payment(TaxAmount));
    };
    
    -corn_sold(Producer, _);
    +corn_sold(Producer, Quantity);
    ?stock(Producer, OldStock);
    NewStock = OldStock - Quantity;
    -stock(Producer, _);
    +stock(Producer, NewStock);    
    incrementAgentsToLog.


// This plan is triggered at the end of a day's cycle to log all transactional data.
// It gathers every ProducerState-specific belief and passes them to the logTrader CArtAgO operation.
@log_day[atomic]
+!log_day:
    current_day(Day) & current_year(Year) &
    // Mato Grosso (MT)
    corn_bought(produtor_MT, MT_QB) & money_out(produtor_MT, MT_MO) &  
     corn_sold(produtor_MT, MT_QS) & money_in(produtor_MT, MT_MI) &
      stock(produtor_MT, MT_ST) &
    // Paraná (PR)
    corn_bought(produtor_PR, PR_QB) & money_out(produtor_PR, PR_MO)  &
     corn_sold(produtor_PR, PR_QS) & money_in(produtor_PR, PR_MI) &
      stock(produtor_PR, PR_ST) &
    // Goiás (GO)
    corn_bought(produtor_GO, GO_QB) & money_out(produtor_GO, GO_MO) &
     corn_sold(produtor_GO, GO_QS) & money_in(produtor_GO, GO_MI) &
      stock(produtor_GO, GO_ST) &
    // Mato Grosso do Sul (MS)
    corn_bought(produtor_MS, MS_QB) & money_out(produtor_MS, MS_MO) &
     corn_sold(produtor_MS, MS_QS) & money_in(produtor_MS, MS_MI) &
      stock(produtor_MS, MS_ST) &
    // Rio Grande do Sul (RS)
    corn_bought(produtor_RS, RS_QB) & money_out(produtor_RS, RS_MO) &
     corn_sold(produtor_RS, RS_QS) & money_in(produtor_RS, RS_MI) &
      stock(produtor_RS, RS_ST) &
    // São Paulo (SP)
    corn_bought(produtor_SP, SP_QB) & money_out(produtor_SP, SP_MO) &
     corn_sold(produtor_SP, SP_QS) & money_in(produtor_SP, SP_MI) &
      stock(produtor_SP, SP_ST) &
    // Minas Gerais (MG)
    corn_bought(produtor_MG, MG_QB) & money_out(produtor_MG, MG_MO) &
     corn_sold(produtor_MG, MG_QS) & money_in(produtor_MG, MG_MI) &
      stock(produtor_MG, MG_ST) &
    // Bahia (BA)
    corn_bought(produtor_BA, BA_QB) & money_out(produtor_BA, BA_MO) &
     corn_sold(produtor_BA, BA_QS) & money_in(produtor_BA, BA_MI) &
      stock(produtor_BA, BA_ST) &
    // Santa Catarina (SC)
    corn_bought(produtor_SC, SC_QB) & money_out(produtor_SC, SC_MO) &
     corn_sold(produtor_SC, SC_QS) & money_in(produtor_SC, SC_MI) &
      stock(produtor_SC, SC_ST) &
    // Maranhão (MA)
    corn_bought(produtor_MA, MA_QB) & money_out(produtor_MA, MA_MO) &
     corn_sold(produtor_MA, MA_QS) & money_in(produtor_MA, MA_MI) &
      stock(produtor_MA, MA_ST) &
    // Piauí (PI)
    corn_bought(produtor_PI, PI_QB) & money_out(produtor_PI, PI_MO) &
     corn_sold(produtor_PI, PI_QS) & money_in(produtor_PI, PI_MI) &
      stock(produtor_PI, PI_ST) &
    // Tocantins (TO)
    corn_bought(produtor_TO, TO_QB) & money_out(produtor_TO, TO_MO) &
     corn_sold(produtor_TO, TO_QS) & money_in(produtor_TO, TO_MI) &
      stock(produtor_TO, TO_ST) &
    // Distrito Federal (DF)
    corn_bought(produtor_DF, DF_QB) & money_out(produtor_DF, DF_MO) &
     corn_sold(produtor_DF, DF_QS) & money_in(produtor_DF, DF_MI) &
      stock(produtor_DF, DF_ST) &
    // Acre (AC)
    corn_bought(produtor_AC, AC_QB) & money_out(produtor_AC, AC_MO) &
     corn_sold(produtor_AC, AC_QS) & money_in(produtor_AC, AC_MI) &
      stock(produtor_AC, AC_ST) &
    // Alagoas (AL)
    corn_bought(produtor_AL, AL_QB) & money_out(produtor_AL, AL_MO) &
     corn_sold(produtor_AL, AL_QS) & money_in(produtor_AL, AL_MI) &
      stock(produtor_AL, AL_ST) &
    // Amapá (AP)
    corn_bought(produtor_AP, AP_QB) & money_out(produtor_AP, AP_MO) &
     corn_sold(produtor_AP, AP_QS) & money_in(produtor_AP, AP_MI) &
      stock(produtor_AP, AP_ST) &
    // Amazonas (AM)
    corn_bought(produtor_AM, AM_QB) & money_out(produtor_AM, AM_MO) &
     corn_sold(produtor_AM, AM_QS) & money_in(produtor_AM, AM_MI) &
      stock(produtor_AM, AM_ST) &
    // Ceará (CE)
    corn_bought(produtor_CE, CE_QB) & money_out(produtor_CE, CE_MO) &
     corn_sold(produtor_CE, CE_QS) & money_in(produtor_CE, CE_MI) &
      stock(produtor_CE, CE_ST) &
    // Espírito Santo (ES)
    corn_bought(produtor_ES, ES_QB) & money_out(produtor_ES, ES_MO) &
     corn_sold(produtor_ES, ES_QS) & money_in(produtor_ES, ES_MI) &
      stock(produtor_ES, ES_ST) &
    // Pará (PA)
    corn_bought(produtor_PA, PA_QB) & money_out(produtor_PA, PA_MO) &
     corn_sold(produtor_PA, PA_QS) & money_in(produtor_PA, PA_MI) &
      stock(produtor_PA, PA_ST) &
    // Paraíba (PB)
    corn_bought(produtor_PB, PB_QB) & money_out(produtor_PB, PB_MO) &
     corn_sold(produtor_PB, PB_QS) & money_in(produtor_PB, PB_MI) &
      stock(produtor_PB, PB_ST) &
    // Pernambuco (PE)
    corn_bought(produtor_PE, PE_QB) & money_out(produtor_PE, PE_MO) &
     corn_sold(produtor_PE, PE_QS) & money_in(produtor_PE, PE_MI) &
      stock(produtor_PE, PE_ST) &
    // Rio de Janeiro (RJ)
    corn_bought(produtor_RJ, RJ_QB) & money_out(produtor_RJ, RJ_MO) &
     corn_sold(produtor_RJ, RJ_QS) & money_in(produtor_RJ, RJ_MI) &
      stock(produtor_RJ, RJ_ST) &
    // Rio Grande do Norte (RN)
    corn_bought(produtor_RN, RN_QB) & money_out(produtor_RN, RN_MO) &
     corn_sold(produtor_RN, RN_QS) & money_in(produtor_RN, RN_MI) &
      stock(produtor_RN, RN_ST) &
    // Rondônia (RO)
    corn_bought(produtor_RO, RO_QB) & money_out(produtor_RO, RO_MO) &
     corn_sold(produtor_RO, RO_QS) & money_in(produtor_RO, RO_MI) &
      stock(produtor_RO, RO_ST) &
    // Roraima (RR)
    corn_bought(produtor_RR, RR_QB) & money_out(produtor_RR, RR_MO) &
     corn_sold(produtor_RR, RR_QS) & money_in(produtor_RR, RR_MI) &
      stock(produtor_RR, RR_ST) &
    // Sergipe (SE)
    corn_bought(produtor_SE, SE_QB) & money_out(produtor_SE, SE_MO) &
     corn_sold(produtor_SE, SE_QS) & money_in(produtor_SE, SE_MI) &
      stock(produtor_SE, SE_ST)
<- 
    logTrader(Day, Year, 
        [MT_QB, PR_QB, GO_QB, MS_QB, RS_QB, SP_QB, MG_QB, BA_QB, SC_QB, MA_QB, PI_QB, TO_QB, DF_QB, AC_QB, AL_QB, AP_QB, AM_QB, CE_QB, ES_QB, PA_QB, PB_QB, PE_QB, RJ_QB, RN_QB, RO_QB, RR_QB, SE_QB],
        [MT_MO, PR_MO, GO_MO, MS_MO, RS_MO, SP_MO, MG_MO, BA_MO, SC_MO, MA_MO, PI_MO, TO_MO, DF_MO, AC_MO, AL_MO, AP_MO, AM_MO, CE_MO, ES_MO, PA_MO, PB_MO, PE_MO, RJ_MO, RN_MO, RO_MO, RR_MO, SE_MO],
        [MT_QS, PR_QS, GO_QS, MS_QS, RS_QS, SP_QS, MG_QS, BA_QS, SC_QS, MA_QS, PI_QS, TO_QS, DF_QS, AC_QS, AL_QS, AP_QS, AM_QS, CE_QS, ES_QS, PA_QS, PB_QS, PE_QS, RJ_QS, RN_QS, RO_QS, RR_QS, SE_QS],
        [MT_MI, PR_MI, GO_MI, MS_MI, RS_MI, SP_MI, MG_MI, BA_MI, SC_MI, MA_MI, PI_MI, TO_MI, DF_MI, AC_MI, AL_MI, AP_MI, AM_MI, CE_MI, ES_MI, PA_MI, PB_MI, PE_MI, RJ_MI, RN_MI, RO_MI, RR_MI, SE_MI],
        [MT_ST, PR_ST, GO_ST, MS_ST, RS_ST, SP_ST, MG_ST, BA_ST, SC_ST, MA_ST, PI_ST, TO_ST, DF_ST, AC_ST, AL_ST, AP_ST, AM_ST, CE_ST, ES_ST, PA_ST, PB_ST, PE_ST, RJ_ST, RN_ST, RO_ST, RR_ST, SE_ST]
    );
    .print("Trader escreveu nos logs");
    
    // No need to dispose artifacts - we keep them for reuse
    //.print("Keeping ProducerState-specific auction artifacts for reuse on next day");
    .abolish(bid(_,_));
    .abolish(buyer_payment(_));
    .abolish(corn_delivered(_));
    

    incrementAgentsNextDay.

// Finaliza simulação
+!end_simulation: true <-

    .my_name(MyName);
    .print("Trader ", MyName, " finalizando.").



// Pending winner tracking for reactive payment handling
// pending_winner(Winner, Price, Quantity, ProducerState) - will be added dynamically

// Beliefs for each producer ProducerState

// --- Mato Grosso (MT) ---
corn_bought(produtor_MT, 0.0).
corn_sold(produtor_MT, 0.0).
money_out(produtor_MT, 0.0).
money_in(produtor_MT, 0.0).
stock(produtor_MT, 0.0).
daily_production(produtor_MT, 0.0).

// --- Paraná (PR) ---
corn_bought(produtor_PR, 0.0).
corn_sold(produtor_PR, 0.0).
money_out(produtor_PR, 0.0).
money_in(produtor_PR, 0.0).
stock(produtor_PR, 0.0).
daily_production(produtor_PR, 0.0).

// --- Goiás (GO) ---
corn_bought(produtor_GO, 0.0).
corn_sold(produtor_GO, 0.0).
money_out(produtor_GO, 0.0).
money_in(produtor_GO, 0.0).
stock(produtor_GO, 0.0).
daily_production(produtor_GO, 0.0).

// --- Mato Grosso do Sul (MS) ---
corn_bought(produtor_MS, 0.0).
corn_sold(produtor_MS, 0.0).
money_out(produtor_MS, 0.0).
money_in(produtor_MS, 0.0).
stock(produtor_MS, 0.0).
daily_production(produtor_MS, 0.0).

// --- Rio Grande do Sul (RS) ---
corn_bought(produtor_RS, 0.0).
corn_sold(produtor_RS, 0.0).
money_out(produtor_RS, 0.0).
money_in(produtor_RS, 0.0).
stock(produtor_RS, 0.0).
daily_production(produtor_RS, 0.0).

// --- São Paulo (SP) ---
corn_bought(produtor_SP, 0.0).
corn_sold(produtor_SP, 0.0).
money_out(produtor_SP, 0.0).
money_in(produtor_SP, 0.0).
stock(produtor_SP, 0.0).
daily_production(produtor_SP, 0.0).

// --- Minas Gerais (MG) ---
corn_bought(produtor_MG, 0.0).
corn_sold(produtor_MG, 0.0).
money_out(produtor_MG, 0.0).
money_in(produtor_MG, 0.0).
stock(produtor_MG, 0.0).
daily_production(produtor_MG, 0.0).

// --- Bahia (BA) ---
corn_bought(produtor_BA, 0.0).
corn_sold(produtor_BA, 0.0).
money_out(produtor_BA, 0.0).
money_in(produtor_BA, 0.0).
stock(produtor_BA, 0.0).
daily_production(produtor_BA, 0.0).

// --- Santa Catarina (SC) ---
corn_bought(produtor_SC, 0.0).
corn_sold(produtor_SC, 0.0).
money_out(produtor_SC, 0.0).
money_in(produtor_SC, 0.0).
stock(produtor_SC, 0.0).
daily_production(produtor_SC, 0.0).

// --- Maranhão (MA) ---
corn_bought(produtor_MA, 0.0).
corn_sold(produtor_MA, 0.0).
money_out(produtor_MA, 0.0).
money_in(produtor_MA, 0.0).
stock(produtor_MA, 0.0).
daily_production(produtor_MA, 0.0).

// --- Piauí (PI) ---
corn_bought(produtor_PI, 0.0).
corn_sold(produtor_PI, 0.0).
money_out(produtor_PI, 0.0).
money_in(produtor_PI, 0.0).
stock(produtor_PI, 0.0).
daily_production(produtor_PI, 0.0).

// --- Tocantins (TO) ---
corn_bought(produtor_TO, 0.0).
corn_sold(produtor_TO, 0.0).
money_out(produtor_TO, 0.0).
money_in(produtor_TO, 0.0).
stock(produtor_TO, 0.0).
daily_production(produtor_TO, 0.0).

// --- Distrito Federal (DF) ---
corn_bought(produtor_DF, 0.0).
corn_sold(produtor_DF, 0.0).
money_out(produtor_DF, 0.0).
money_in(produtor_DF, 0.0).
stock(produtor_DF, 0.0).
daily_production(produtor_DF, 0.0).
// --- Acre (AC) ---
corn_bought(produtor_AC, 0.0).
corn_sold(produtor_AC, 0.0).
money_out(produtor_AC, 0.0).
money_in(produtor_AC, 0.0).
stock(produtor_AC, 0.0).
daily_production(produtor_AC, 0.0).
// --- Alagoas (AL) ---
corn_bought(produtor_AL, 0.0).
corn_sold(produtor_AL, 0.0).
money_out(produtor_AL, 0.0).
money_in(produtor_AL, 0.0).
stock(produtor_AL, 0.0).
daily_production(produtor_AL, 0.0).
// --- Amapá (AP) ---
corn_bought(produtor_AP, 0.0).
corn_sold(produtor_AP, 0.0).
money_out(produtor_AP, 0.0).
money_in(produtor_AP, 0.0).
stock(produtor_AP, 0.0).
daily_production(produtor_AP, 0.0).
// --- Amazonas (AM) ---
corn_bought(produtor_AM, 0.0).
corn_sold(produtor_AM, 0.0).
money_out(produtor_AM, 0.0).
money_in(produtor_AM, 0.0).
stock(produtor_AM, 0.0).
daily_production(produtor_AM, 0.0).
// --- Ceará (CE) ---
corn_bought(produtor_CE, 0.0).
corn_sold(produtor_CE, 0.0).
money_out(produtor_CE, 0.0).
money_in(produtor_CE, 0.0).
stock(produtor_CE, 0.0).
daily_production(produtor_CE, 0.0).
// --- Espírito Santo (ES) ---
corn_bought(produtor_ES, 0.0).
corn_sold(produtor_ES, 0.0).
money_out(produtor_ES, 0.0).
money_in(produtor_ES, 0.0).
stock(produtor_ES, 0.0).
daily_production(produtor_ES, 0.0).
// --- Pará (PA) ---
corn_bought(produtor_PA, 0.0).
corn_sold(produtor_PA, 0.0).
money_out(produtor_PA, 0.0).
money_in(produtor_PA, 0.0).
stock(produtor_PA, 0.0).
daily_production(produtor_PA, 0.0).
// --- Paraíba (PB) ---
corn_bought(produtor_PB, 0.0).
corn_sold(produtor_PB, 0.0).
money_out(produtor_PB, 0.0).
money_in(produtor_PB, 0.0).
stock(produtor_PB, 0.0).
daily_production(produtor_PB, 0.0).
// --- Pernambuco (PE) ---
corn_bought(produtor_PE, 0.0).
corn_sold(produtor_PE, 0.0).
money_out(produtor_PE, 0.0).
money_in(produtor_PE, 0.0).
stock(produtor_PE, 0.0).
daily_production(produtor_PE, 0.0).
// --- Rio de Janeiro (RJ) ---
corn_bought(produtor_RJ, 0.0).
corn_sold(produtor_RJ, 0.0).
money_out(produtor_RJ, 0.0).
money_in(produtor_RJ, 0.0).
stock(produtor_RJ, 0.0).
daily_production(produtor_RJ, 0.0).
// --- Rio Grande do Norte (RN) ---
corn_bought(produtor_RN, 0.0).
corn_sold(produtor_RN, 0.0).
money_out(produtor_RN, 0.0).
money_in(produtor_RN, 0.0).
stock(produtor_RN, 0.0).
daily_production(produtor_RN, 0.0).
// --- Rondônia (RO) ---
corn_bought(produtor_RO, 0.0).
corn_sold(produtor_RO, 0.0).
money_out(produtor_RO, 0.0).
money_in(produtor_RO, 0.0).
stock(produtor_RO, 0.0).
daily_production(produtor_RO, 0.0).
// --- Roraima (RR) ---
corn_bought(produtor_RR, 0.0).
corn_sold(produtor_RR, 0.0).
money_out(produtor_RR, 0.0).
money_in(produtor_RR, 0.0).
stock(produtor_RR, 0.0).
daily_production(produtor_RR, 0.0).
// --- Sergipe (SE) ---
corn_bought(produtor_SE, 0.0).
corn_sold(produtor_SE, 0.0).
money_out(produtor_SE, 0.0).
money_in(produtor_SE, 0.0).
stock(produtor_SE, 0.0).
daily_production(produtor_SE, 0.0).

{ include("$jacamo/templates/common-cartago.asl") }
{ include("$jacamo/templates/common-moise.asl") }
