// porto.asl (genérico)
// Comportamento genérico de um porto que recebe milho de traders e exporta

!start.

// Inicialização do porto
+!start: true <-
    .my_name(N);
    //.print("Porto ", N, " iniciado");
    incrementAgentsReady.

+!start_day(Day): true <-
    !reset_daily_beliefs;
    .print("Dia ", Day, " - Porto iniciando o dia.");
    incrementAgentsReadyForPhase1.

+!reset_daily_beliefs: true <-
    -+corn_bought(0.0);
    -+money_out(0.0);
    -+total_trades(0).

// Handle focus request from trader
+!focus(ArtifactName): true <-
    lookupArtifact(ArtifactName, ArtifactId);
    focus(ArtifactId).

+task(D)[artifact_id(AId)] : running("yes")[artifact_id(AId)] &
    my_base_margin_percent(BaseMargin) &
    my_margin_variability(Variability) &
    p_intl_today(P_intl)
    <-
    .my_name(MyName);

    // 1. The "True Value" is the international benchmark. This is the "not hard" ceiling.
    V_true = P_intl;
    
    // 2. Calculate the random, auction-specific cost/margin
    .random(R); // R is 0.0 to 1.0
    // This creates a random value between -Variability and +Variability
    // e.g., -0.03 to +0.03
    Random_Margin_Swing = (R * 2 * Variability) - Variability;
    
    // 3. Calculate the total margin for THIS auction
    // e.g., 0.05 (base) + 0.02 (random) = 0.07 (7%)
    Total_Margin = BaseMargin + Random_Margin_Swing;
    
    // 4. Calculate the final bid
    // Bid = Value * (1 - Total_Margin_Percent)
    MyBid = V_true * (1 - Total_Margin);

    .print(MyName, " (Port) bidding: ", MyBid, " (Base V_true=", V_true, ", Margin=", Total_Margin, ")");
    bid(MyBid)[artifact_id(AId)].

// Watch for winner announcements from auction artifacts
@update_atomic[atomic]
+winner(W)[artifact_id(AId)] : .my_name(W) <-
    //.print("!!! Porto ganhou o leilão!");
    ?quantity(Quantity)[artifact_id(AId)];
    ?price(Price)[artifact_id(AId)];
    ?corn_bought(OldBought);
    NewBought = OldBought + Quantity;
    -corn_bought(OldBought);
    +corn_bought(NewBought);

    ?money_out(OldSpent);
    NewSpent = OldSpent + (Price * Quantity);
    -money_out(OldSpent);
    +money_out(NewSpent).


@log_day[atomic]
+!log_day: true <-
    ?current_day(CD);
    ?current_year(CY);
    ?corn_bought(CornBought);
    ?money_out(MoneyOut);
    logPort(CD, CY, CornBought, MoneyOut);
    incrementAgentsNextDay.    

// Finaliza simulação
+!end_simulation: true <-
    ?money(FinalMoney);
    ?corn_bought(FinalStock);
    .my_name(N).

// Crenças padrão (podem ser sobrescritas por cada instância de porto)
corn_bought(0.0).
money_out(0.0).
total_trades(0).

{ include("$jacamo/templates/common-cartago.asl") }
{ include("$jacamo/templates/common-moise.asl") }


