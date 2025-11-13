// consumidor_industria_1.asl
// Agente consumidor industrial (indústria de ração animal)

!start.

// Inicialização do consumidor industrial
+!start: true <-
    incrementAgentsReady.

+!start_day(Day): true <-
    !reset_daily_beliefs;
    .print("Dia ", Day, " - Consumidor Industria 1 começou o dia.");
    incrementAgentsReadyForPhase1.

+!reset_daily_beliefs: true <-
    -+corn_bought(0.0);
    -+money_spent(0.0).

// Handle focus request from trader
+!focus(ArtifactName): true <-
    lookupArtifact(ArtifactName, ArtifactId);
    focus(ArtifactId).

// Handle focus request from trader
+!focus(ArtifactName): true <-
    lookupArtifact(ArtifactName, ArtifactId);
    // .print("Consumidor recebeu focus request para ", ArtifactName, " com ArtifactId: ", ArtifactId);
    focus(ArtifactId).

+task(D)[artifact_id(AId)] : running("yes")[artifact_id(AId)] &
    my_max_price(P_max) &
    my_base_aggressiveness(BaseAggro) &
    my_aggressiveness_variability(Variability)
    <-
    .my_name(MyName);
    V_true = P_max;
    .random(R);
    Random_Aggro_Swing = (R * 2 * Variability) - Variability; 
    Total_Aggro = BaseAggro + Random_Aggro_Swing;
    MyBid = V_true * Total_Aggro;

    FinalBid = math.min(MyBid, P_max);

    .print(MyName, " (Consumer) bidding: ", FinalBid, " (Base V_true=", V_true, ")");
    bid(FinalBid)[artifact_id(AId)].

// Watch for winner announcements from auction artifacts
@update_atomic[atomic]
+winner(W)[artifact_id(AId)] : .my_name(W) <-
    //.print("Consumidor ganhou o leilão!");
    ?quantity(Quantity)[artifact_id(AId)];
    ?price(Price)[artifact_id(AId)];
    ?corn_bought(OldBought);
    NewBought = OldBought + Quantity;
    -corn_bought(OldBought);
    .print("Limpei o corn_bought");
    +corn_bought(NewBought);
    .print("Adicionei o corn_bought");
    ?money_spent(OldSpent);
    NewSpent = OldSpent + (Price * Quantity);
    -money_spent(OldSpent);
    +money_spent(NewSpent).

@log_day[atomic]
+!log_day: true <-
    ?current_day(CD);
    ?current_year(CY);
    .print("Quero saber o corn_bought");
    ?corn_bought(CornBought);
    .print("Descobri o corn_bought: ", CornBought);
    ?money_spent(MoneySpent);
    logConsumer(CD, CY, CornBought, MoneySpent);
    incrementAgentsNextDay.

+!end_simulation: true <-
    ?money_spent(FinalMoney);
    ?corn_bought(FinalStock).

// Crenças iniciais
corn_bought(0.0).
money_spent(0.0).

{ include("$jacamo/templates/common-cartago.asl") }
{ include("$jacamo/templates/common-moise.asl") }
