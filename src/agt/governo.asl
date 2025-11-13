// NOME DO AGENTE: governo.asl
// Agente governo que coordena a simulação e define políticas

// CRENÇAS INICIAIS
// O agente "sabe" qual é o cenário atual. 
// Para mudar o cenário, basta alterar esta crença inicial antes de rodar a simulação.
cenario("base"). // Implementando apenas Abordagem A (sem cooperativa) // 4 portos, 3 consumidores, 3 traders e 26 estados
simulation_status(running).
daily_tax_revenue(0.0).
money_in(0.0).
money_out(0.0).

// OBJETIVOS INICIAIS
// No momento em que o agente é criado, ele adota o objetivo de configurar o ambiente e coordenar a simulação.
!start.

// PLANOS

/*
 * Plano principal de inicialização do governo/coordenador
 */
+!start: true <-
    ?current_day(D1);
    ?current_year(Y1);
    incrementAgentsReady.

+!start_day(Day): true <-
    .print("Dia ", Day, " - Governo resetou receita de impostos diária").

+agents_ready_start_count(R): total_agents(R) <-
    !start_simulation.

/*
 * Recebe pagamento de impostos dos traders
 */
@taxes[atomic]
+!tax_payment(Amount)[source(Trader)]: true <-
    ?daily_tax_revenue(Current);
    New = Current + Amount;
    -+daily_tax_revenue(New).

/*
 * Inicia a simulação
 */
+!start_simulation: true <-
    -+daily_tax_revenue(0.0);
    ?current_year(Year);
    // se o ano for 2025, a simulação deve acabar
    if (Year == 2025){
        !end_simulation;
    } else {
        ?current_day(Day);
        ?current_year(Year);
        // Sinaliza início do dia para todos iniciarem seus ciclos
        .broadcast(achieve, start_day(Day));
        incrementAgentsReadyForPhase1;
    }.
    
+agents_ready_for_phase_1(R): total_agents(R) <-
    .print("(02) AGENTES PRONTOS PARA INICIAR PHASE 1 (", R,")" );
    !start_phase1.    

/*
 * Start Phase 1 - Producer to Trader auctions
 */
+!start_phase1: true <-
    startPhase1.

+agents_done_with_phase_1(R): total_producers(R) <-
    .wait(1);
    .print("(03) AGENTES PRONTOS PARA INICIAR PHASE 2 (", R,")" );
    !start_phase2.

/*
 * Start Phase 2 - Trader to Consumer/Port auctions  
 */
+!start_phase2: true <-
    startPhase2.

+total_trader_auctions_completed(A): total_trader_auctions(A) <-
    .wait(1);
    !log_and_advance.

/*
 * Log day and advance to next day
 */
+!log_and_advance: true <-
    .broadcast(achieve, log_day);
    !log_day.

+agents_ready_next_day_count(R): total_agents(R) <-
    incrementDay;

    !start_simulation.

@log_day[atomic]
+!log_day: true <-
    ?current_day(CD);
    ?current_year(CY);
    ?daily_tax_revenue(Tax);
    ?money_in(MI);
    ?money_out(MO);
    logGovernment(CD, CY, Tax, MI, MO);
    incrementAgentsNextDay.
    
/*
 * Finaliza a simulação
 */
+!end_simulation: true <-
    .stopMAS.



{ include("$jacamo/templates/common-cartago.asl") }
{ include("$jacamo/templates/common-moise.asl") }