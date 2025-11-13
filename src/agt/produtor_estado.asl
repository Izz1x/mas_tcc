// produtor_estado.asl
// Agente produtor de milho genérico para qualquer estado

!start.

// Inicialização do produtor do estado
+!start: true <-
    +seasonal_factor(1.0); // Fator sazonal inicial
    !create_auction_artifact;
    incrementAgentsReady.

// Create auction artifact once at startup
+!create_auction_artifact: true <-
    .wait(10);
    .my_name(MyName);
    ?simulation_scenario(Scenario);
    .concat("auction_", MyName, ArtifactName);
    makeArtifact(ArtifactName, "example.AuctionArtifact", [Scenario], ArtId);
    MyName::focus(ArtId);
    if (Scenario == 1) {
        TraderList = [trader_1, trader_2, trader_3];
    } else {
        TraderList = [trader_1, trader_2, trader_3, trader_4];
    }  
    .send(TraderList, achieve, focus(ArtifactName)).

// Inicia produção somente quando o governo sinaliza início do dia
+!start_day(Day): true <-
    // Se o dia do ano é 1, devemos redefinir a produção anual
    !reset_daily_beliefs;
    ?current_day(Day);
    ?current_year(Year);
    if (Day == 1) {
        ?current_year(Year);
        getYearlyProduction(Year, YearlyProd);
        -+yearly_prod(YearlyProd);
    }
    .my_name(MyName);
    MyName::reset;
    !calculate_daily_production;
    incrementAgentsReadyForPhase1.


+!reset_daily_beliefs: true<-
    -+quantity_produced(0.0);
    -+quantity_sold(0.0);
    -+money_received(0.0).

// Calcula a produção diária baseada em fatores sazonais
+!calculate_daily_production: true <-
    ?yearly_prod(YearlyProd);
    ?current_day(DayOfYear);
    ?current_year(Year);
    getProductionForTheDay(YearlyProd,DayOfYear,Year,DailyProd);

    ?stock(OldStock);
    NewStock = OldStock + DailyProd;
    -+stock(NewStock);

    ?quantity_produced(OldProduced);
    NewProduced = OldProduced + DailyProd;
    -+quantity_produced(NewProduced).


// Reactive plan for phase 1
+current_phase(1): true <-
    !start_auction.

// Start auction for stock
+!start_auction: stock(Stock) & Stock > 0.0 <-
    ?simulation_scenario(Scenario);
    if (Scenario == 1) {
        TraderList = [trader_1, trader_2, trader_3];
    } else {
        TraderList = [trader_1, trader_2, trader_3, trader_4];
    }
    BasePrice = 50.0;
    .my_name(MyName);
    .concat("auction_", MyName, ArtifactName);
    lookupArtifact(ArtifactName, ArtifactId);
    .wait(5);
    startProducerAuction(MyName, Stock, BasePrice)[artifact_id(ArtifactId)].

+!start_auction: stock(Stock) & Stock <= 0.0 <-
    incrementAgentsDoneWithPhase1.

// Reactive plan: trigger when all expected bids are received
+NS::bids_finished("yes")[artifact_id(AId)]: .my_name(NS) <-
    .my_name(MyName);
    NS::stop[artifact_id(AId)];
    !check_winner_with_artifact(MyName, AId).

// Check if we have a winner (using artifact_id)
+!check_winner_with_artifact(MyName, ArtifactId): true <-
    ?NS::winner(Winner)[artifact_id(ArtifactId)];
    ?NS::price(Price)[artifact_id(ArtifactId)];
    ?NS::quantity(Quantity)[artifact_id(ArtifactId)];
    ?current_day(Day);
    if (Winner == no_winner) {
        .print("No winner found for ", MyName, " on day ", Day);
    } else {
        !complete_trade(Winner, Price, Quantity);
    };
    incrementAgentsDoneWithPhase1;
    incrementAgentsToLog.

+!check_winner(MyName): true <-
    .my_name(MyName);
    .concat("auction_", MyName, ArtifactName);
    lookupArtifact(ArtifactName, ArtifactId);
    !check_winner_with_artifact(MyName, ArtifactId).

// Complete trade
+!complete_trade(Winner, Price, Quantity): true <-

    ?quantity_sold(OldSold);
    NewSold = OldSold + Quantity;
    -+quantity_sold(NewSold);

    ?money_received(OldMoney);
    NewMoney = OldMoney + (Price * Quantity);
    -+money_received(NewMoney);

    ?stock(OldStock);
    NewStock = OldStock - Quantity;
    -+stock(NewStock);

    .send(Winner, tell, corn_delivered(Quantity)).

@log_day[atomic]
+!log_day: true <-
    ?current_day(CD);
    ?current_year(CY);
    ?stock(St);
    ?quantity_produced(QP);
    ?quantity_sold(QS);
    ?money_received(MR);
    logProducer(CD, CY, St, QP, QS, MR);
    
    // Clear all bid-related beliefs for next day
    .abolish(bid(_,_));
    .abolish(payment_received(_));
    // call for artifact reset?

    .my_name(MyName);
    .concat("auction_", MyName, ArtifactName);
    MyName::reset[artifact_id(ArtifactName)];
    
    incrementAgentsNextDay.


// Finaliza simulação
+!end_simulation: true <-
    .stopMAS.

// Crenças iniciais
quantity_produced(0.0).
quantity_sold(0.0).
money_received(0.0).
stock(0.0).

{ include("$jacamo/templates/common-cartago.asl") }
{ include("$jacamo/templates/common-moise.asl") }
{ include("$moise/asl/org-obedient.asl") }