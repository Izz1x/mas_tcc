#!/usr/bin/env python3
"""
Script de Validação de Balanço Total de Milho com Estoque

Valida o balanço completo de milho comparando:
- Total produzido em todos os dias (soma de todos os produtores)
- Estoque final de produtores (último dia registrado)
- Estoque final de traders (último dia registrado, soma de todos os estados)
- Total comprado por consumidores (soma de todos os dias)
- Total comprado por portos (soma de todos os dias)

Equação validada:
Total Produzido = Estoque Final Produtores + Estoque Final Traders + Total Comprado Consumidores + Total Comprado Portos
"""
from __future__ import annotations

import csv
import glob
from pathlib import Path
from collections import defaultdict
from typing import Dict, Tuple

# Configurações
TOLERANCE = 0.0001
CSV_OUTPUT_DIR = "csv_output"
REPORT_FILENAME = "validation_balance_with_stock_report.csv"


def read_producers_data(csv_dir: str) -> Tuple[Dict[Tuple[int, int], float], Dict[str, Dict[Tuple[int, int], float]]]:
    """
    Lê todos os CSVs de produtores e retorna dados agregados e por produtor.
    
    Returns:
        Tupla (totals_produced, producer_stocks) onde:
        - totals_produced: soma de QtProduced de todos os produtores por (Day, Year)
        - producer_stocks: dict {producer_name: {(day, year): stock}} - estoques por produtor e dia
    """
    totals_produced = defaultdict(float)
    producer_stocks = defaultdict(lambda: defaultdict(float))
    producer_dir = Path(csv_dir) / "produtores"
    
    if not producer_dir.exists():
        print(f"AVISO: Diretório {producer_dir} não encontrado")
        return totals_produced, producer_stocks
    
    csv_files = glob.glob(str(producer_dir / "*.csv"))
    
    if not csv_files:
        print(f"AVISO: Nenhum arquivo CSV encontrado em {producer_dir}")
        return totals_produced, producer_stocks
    
    for csv_file in csv_files:
        producer_name = Path(csv_file).stem
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    # Pular linhas vazias
                    if not row or not row.get('Day') or not row.get('Year'):
                        continue
                    
                    try:
                        day = int(row['Day'])
                        year = int(row['Year'])
                        qt_produced = float(row['QtProduced'])
                        stock = float(row['Stock'])
                        
                        totals_produced[(day, year)] += qt_produced
                        producer_stocks[producer_name][(day, year)] = stock
                    except (ValueError, KeyError) as e:
                        print(f"AVISO: Erro ao processar linha em {csv_file}: {e}")
                        continue
        except Exception as e:
            print(f"ERRO: Não foi possível ler {csv_file}: {e}")
    
    return totals_produced, producer_stocks


def read_consumers_data(csv_dir: str) -> Dict[Tuple[int, int], float]:
    """
    Lê todos os CSVs de consumidores e agrega QtBought por (Day, Year).
    
    Returns:
        Dict com chave (Day, Year) e valor = soma de QtBought de todos os consumidores
    """
    totals = defaultdict(float)
    consumer_dir = Path(csv_dir) / "consumidores"
    
    if not consumer_dir.exists():
        print(f"AVISO: Diretório {consumer_dir} não encontrado")
        return totals
    
    csv_files = glob.glob(str(consumer_dir / "*.csv"))
    
    if not csv_files:
        print(f"AVISO: Nenhum arquivo CSV encontrado em {consumer_dir}")
        return totals
    
    for csv_file in csv_files:
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    # Pular linhas vazias
                    if not row or not row.get('Day') or not row.get('Year'):
                        continue
                    
                    try:
                        day = int(row['Day'])
                        year = int(row['Year'])
                        qt_bought = float(row['QtBought'])
                        
                        totals[(day, year)] += qt_bought
                    except (ValueError, KeyError) as e:
                        print(f"AVISO: Erro ao processar linha em {csv_file}: {e}")
                        continue
        except Exception as e:
            print(f"ERRO: Não foi possível ler {csv_file}: {e}")
    
    return totals


def read_ports_data(csv_dir: str) -> Dict[Tuple[int, int], float]:
    """
    Lê todos os CSVs de portos e agrega QtBought por (Day, Year).
    
    Returns:
        Dict com chave (Day, Year) e valor = soma de QtBought de todos os portos
    """
    totals = defaultdict(float)
    ports_dir = Path(csv_dir) / "portos"
    
    if not ports_dir.exists():
        print(f"AVISO: Diretório {ports_dir} não encontrado")
        return totals
    
    csv_files = glob.glob(str(ports_dir / "*.csv"))
    
    if not csv_files:
        print(f"AVISO: Nenhum arquivo CSV encontrado em {ports_dir}")
        return totals
    
    for csv_file in csv_files:
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    # Pular linhas vazias
                    if not row or not row.get('Day') or not row.get('Year'):
                        continue
                    
                    try:
                        day = int(row['Day'])
                        year = int(row['Year'])
                        qt_bought = float(row['QtBought'])
                        
                        totals[(day, year)] += qt_bought
                    except (ValueError, KeyError) as e:
                        print(f"AVISO: Erro ao processar linha em {csv_file}: {e}")
                        continue
        except Exception as e:
            print(f"ERRO: Não foi possível ler {csv_file}: {e}")
    
    return totals


def read_traders_data(csv_dir: str) -> Dict[str, Dict[Tuple[int, int], float]]:
    """
    Lê todos os CSVs de traders e retorna estoques por trader/estado/dia.
    
    Os traders têm colunas para cada estado no formato: {ESTADO}Stock
    
    Returns:
        Dict {trader_name: {(day, year, state): stock}} - estoques por trader, estado e dia
    """
    trader_stocks = defaultdict(lambda: defaultdict(float))
    traders_dir = Path(csv_dir) / "traders"
    
    if not traders_dir.exists():
        print(f"AVISO: Diretório {traders_dir} não encontrado")
        return trader_stocks
    
    csv_files = glob.glob(str(traders_dir / "*.csv"))
    
    if not csv_files:
        print(f"AVISO: Nenhum arquivo CSV encontrado em {traders_dir}")
        return trader_stocks
    
    for csv_file in csv_files:
        trader_name = Path(csv_file).stem
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                header = reader.fieldnames
                if not header:
                    continue
                
                # Identificar estados e suas colunas
                # Formato: {ESTADO}Stock
                state_codes = set()
                for col in header:
                    if col.endswith('Stock'):
                        state_code = col.replace('Stock', '')
                        state_codes.add(state_code)
                
                for row in reader:
                    # Pular linhas vazias
                    if not row or not row.get('Day') or not row.get('Year'):
                        continue
                    
                    try:
                        day = int(row['Day'])
                        year = int(row['Year'])
                        
                        for state_code in state_codes:
                            stock_col = f"{state_code}Stock"
                            
                            try:
                                value_stock = row.get(stock_col, '0')
                                
                                # Ignorar valores inválidos
                                if isinstance(value_stock, str) and ('cartago' in value_stock.lower() or 'opfeedback' in value_stock.lower()):
                                    continue
                                
                                stock = float(value_stock)
                                trader_stocks[trader_name][(day, year, state_code)] = stock
                            except (ValueError, TypeError):
                                continue
                    except (ValueError, KeyError) as e:
                        print(f"AVISO: Erro ao processar linha em {csv_file}: {e}")
                        continue
        except Exception as e:
            print(f"ERRO: Não foi possível ler {csv_file}: {e}")
    
    return trader_stocks


def get_total_produced(totals_produced: Dict[Tuple[int, int], float]) -> float:
    """
    Calcula o total produzido somando todos os dias.
    
    Args:
        totals_produced: Dict com produção total por (Day, Year)
    
    Returns:
        Soma total de toda produção
    """
    return sum(totals_produced.values())


def get_final_producer_stocks(producer_stocks: Dict[str, Dict[Tuple[int, int], float]]) -> float:
    """
    Calcula a soma dos estoques finais de todos os produtores.
    
    Para cada produtor, pega o estoque do último dia registrado.
    
    Args:
        producer_stocks: Dict {producer_name: {(day, year): stock}}
    
    Returns:
        Soma dos estoques finais de todos os produtores
    """
    total_final_stock = 0.0
    
    for producer_name, stocks_by_day in producer_stocks.items():
        if not stocks_by_day:
            continue
        
        # Encontrar o último dia registrado para este produtor
        # Ordenar por (year, day) para encontrar o último
        sorted_days = sorted(stocks_by_day.keys(), key=lambda x: (x[1], x[0]))
        if sorted_days:
            last_day = sorted_days[-1]
            final_stock = stocks_by_day[last_day]
            total_final_stock += final_stock
    
    return total_final_stock


def get_final_trader_stocks(trader_stocks: Dict[str, Dict[Tuple[int, int, str], float]]) -> float:
    """
    Calcula a soma dos estoques finais de todos os traders para todos os estados.
    
    Para cada trader, para cada estado, pega o estoque do último dia registrado.
    
    Args:
        trader_stocks: Dict {trader_name: {(day, year, state): stock}}
    
    Returns:
        Soma dos estoques finais de todos os traders e estados
    """
    total_final_stock = 0.0
    
    # Agrupar por trader e estado para encontrar o último dia de cada combinação
    for trader_name, stocks_by_day_state in trader_stocks.items():
        if not stocks_by_day_state:
            continue
        
        # Agrupar por estado para encontrar último dia de cada estado
        by_state = defaultdict(dict)
        for (day, year, state), stock in stocks_by_day_state.items():
            by_state[state][(day, year)] = stock
        
        # Para cada estado, pegar o último dia
        for state, stocks_by_day in by_state.items():
            if not stocks_by_day:
                continue
            
            sorted_days = sorted(stocks_by_day.keys(), key=lambda x: (x[1], x[0]))
            if sorted_days:
                last_day = sorted_days[-1]
                final_stock = stocks_by_day[last_day]
                total_final_stock += final_stock
    
    return total_final_stock


def get_total_consumers_bought(consumers: Dict[Tuple[int, int], float]) -> float:
    """
    Calcula o total comprado por consumidores somando todos os dias.
    
    Args:
        consumers: Dict com compras por (Day, Year)
    
    Returns:
        Soma total de todas as compras de consumidores
    """
    return sum(consumers.values())


def get_total_ports_bought(ports: Dict[Tuple[int, int], float]) -> float:
    """
    Calcula o total comprado por portos somando todos os dias.
    
    Args:
        ports: Dict com compras por (Day, Year)
    
    Returns:
        Soma total de todas as compras de portos
    """
    return sum(ports.values())


def validate_total_balance(total_produced: float,
                          final_producer_stocks: float,
                          final_trader_stocks: float,
                          total_consumers_bought: float,
                          total_ports_bought: float,
                          tolerance: float) -> Tuple[bool, float]:
    """
    Valida o balanço total: Total Produzido = Estoque Final Produtores + Estoque Final Traders + Total Comprado Consumidores + Total Comprado Portos
    
    Args:
        total_produced: Total produzido em todos os dias
        final_producer_stocks: Soma dos estoques finais de produtores
        final_trader_stocks: Soma dos estoques finais de traders
        total_consumers_bought: Total comprado por consumidores
        total_ports_bought: Total comprado por portos
        tolerance: Tolerância para diferenças numéricas
    
    Returns:
        Tupla (is_valid, difference) onde is_valid indica se o balanço está correto
    """
    left_side = total_produced
    right_side = final_producer_stocks + final_trader_stocks + total_consumers_bought + total_ports_bought
    difference = abs(left_side - right_side)
    is_valid = difference <= tolerance
    
    return is_valid, difference


def print_console_report(total_produced: float,
                        final_producer_stocks: float,
                        final_trader_stocks: float,
                        total_consumers_bought: float,
                        total_ports_bought: float,
                        is_valid: bool,
                        difference: float):
    """Imprime relatório formatado no console."""
    print("\n" + "="*100)
    print("RELATÓRIO DE VALIDAÇÃO DE BALANÇO TOTAL DE MILHO COM ESTOQUE")
    print("="*100)
    
    print("\nTOTAIS ACUMULADOS:")
    print(f"  Total Produzido (todos os dias):                    {total_produced:>20.10f}")
    print(f"  Estoque Final Produtores (último dia):                {final_producer_stocks:>20.10f}")
    print(f"  Estoque Final Traders (último dia, todos estados):   {final_trader_stocks:>20.10f}")
    print(f"  Total Comprado por Consumidores (todos os dias):    {total_consumers_bought:>20.10f}")
    print(f"  Total Comprado por Portos (todos os dias):          {total_ports_bought:>20.10f}")
    
    print("\n" + "-"*100)
    print("EQUAÇÃO VALIDADA:")
    print(f"  Total Produzido = Estoque Final Produtores + Estoque Final Traders + Total Consumidores + Total Portos")
    print(f"  {total_produced:.10f} = {final_producer_stocks:.10f} + {final_trader_stocks:.10f} + {total_consumers_bought:.10f} + {total_ports_bought:.10f}")
    
    right_side = final_producer_stocks + final_trader_stocks + total_consumers_bought + total_ports_bought
    print(f"\n  Lado esquerdo (Total Produzido):     {total_produced:>20.10f}")
    print(f"  Lado direito (Estoques + Compras):    {right_side:>20.10f}")
    print(f"  Diferença:                            {difference:>20.10f}")
    print(f"  Tolerância:                           {TOLERANCE:>20.10f}")
    
    print("\n" + "-"*100)
    if is_valid:
        print("✓ VALIDAÇÃO: OK - O balanço está correto!")
    else:
        print("✗ VALIDAÇÃO: FALHA - O balanço não está correto!")
        print(f"  Diferença encontrada: {difference:.10f}")
    
    print("="*100)


def write_csv_report(total_produced: float,
                    final_producer_stocks: float,
                    final_trader_stocks: float,
                    total_consumers_bought: float,
                    total_ports_bought: float,
                    is_valid: bool,
                    difference: float,
                    filename: str):
    """Escreve relatório em arquivo CSV."""
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([
                'Metric', 'Value', 'Unit'
            ])
            
            right_side = final_producer_stocks + final_trader_stocks + total_consumers_bought + total_ports_bought
            
            writer.writerow(['Total Produced', f"{total_produced:.10f}", 'tons'])
            writer.writerow(['Final Producer Stocks', f"{final_producer_stocks:.10f}", 'tons'])
            writer.writerow(['Final Trader Stocks', f"{final_trader_stocks:.10f}", 'tons'])
            writer.writerow(['Total Consumers Bought', f"{total_consumers_bought:.10f}", 'tons'])
            writer.writerow(['Total Ports Bought', f"{total_ports_bought:.10f}", 'tons'])
            writer.writerow(['Right Side (Stocks + Purchases)', f"{right_side:.10f}", 'tons'])
            writer.writerow(['Difference', f"{difference:.10f}", 'tons'])
            writer.writerow(['Tolerance', f"{TOLERANCE:.10f}", 'tons'])
            writer.writerow(['Validation Status', 'OK' if is_valid else 'FAIL', ''])
        
        print(f"\nRelatório CSV gerado: {filename}")
    except Exception as e:
        print(f"ERRO: Não foi possível escrever arquivo {filename}: {e}")


def main():
    """Função principal."""
    print("Iniciando validação de balanço total de milho com estoque...")
    print(f"Diretório de dados: {CSV_OUTPUT_DIR}")
    
    # Ler dados
    print("\nLendo dados de produtores...")
    totals_produced, producer_stocks = read_producers_data(CSV_OUTPUT_DIR)
    print(f"  Total de registros de produção: {len(totals_produced)}")
    print(f"  Total de produtores encontrados: {len(producer_stocks)}")
    
    print("\nLendo dados de traders...")
    trader_stocks = read_traders_data(CSV_OUTPUT_DIR)
    print(f"  Total de traders encontrados: {len(trader_stocks)}")
    
    print("\nLendo dados de consumidores...")
    consumers = read_consumers_data(CSV_OUTPUT_DIR)
    print(f"  Total de registros de consumidores: {len(consumers)}")
    
    print("\nLendo dados de portos...")
    ports = read_ports_data(CSV_OUTPUT_DIR)
    print(f"  Total de registros de portos: {len(ports)}")
    
    # Calcular totais
    print("\nCalculando totais...")
    total_produced = get_total_produced(totals_produced)
    final_producer_stocks = get_final_producer_stocks(producer_stocks)
    final_trader_stocks = get_final_trader_stocks(trader_stocks)
    total_consumers_bought = get_total_consumers_bought(consumers)
    total_ports_bought = get_total_ports_bought(ports)
    
    print(f"  Total produzido: {total_produced:.10f}")
    print(f"  Estoque final produtores: {final_producer_stocks:.10f}")
    print(f"  Estoque final traders: {final_trader_stocks:.10f}")
    print(f"  Total comprado por consumidores: {total_consumers_bought:.10f}")
    print(f"  Total comprado por portos: {total_ports_bought:.10f}")
    
    # Validar
    print("\nValidando balanço total...")
    is_valid, difference = validate_total_balance(
        total_produced,
        final_producer_stocks,
        final_trader_stocks,
        total_consumers_bought,
        total_ports_bought,
        TOLERANCE
    )
    
    # Gerar relatórios
    print_console_report(
        total_produced,
        final_producer_stocks,
        final_trader_stocks,
        total_consumers_bought,
        total_ports_bought,
        is_valid,
        difference
    )
    write_csv_report(
        total_produced,
        final_producer_stocks,
        final_trader_stocks,
        total_consumers_bought,
        total_ports_bought,
        is_valid,
        difference,
        REPORT_FILENAME
    )
    
    # Retornar código de saída apropriado
    if is_valid:
        print("\n✓ Validação concluída com sucesso!")
        return 0
    else:
        print(f"\nAVISO: Validação falhou com diferença de {difference:.10f}")
        return 1


if __name__ == "__main__":
    exit(main())

