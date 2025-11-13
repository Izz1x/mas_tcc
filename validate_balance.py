#!/usr/bin/env python3
"""
Script de Validação de Balanço de Milho Diário

Valida o fluxo completo de milho comparando:
1. Total produzido no dia (produtores)
2. Total comprado por traders no dia
3. Total revendido por traders no dia
4. Total adquirido por consumidores + portos no dia

Divergências indicam que leilões não terminaram a tempo.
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
REPORT_FILENAME = "validation_report.csv"


def read_producers_data(csv_dir: str) -> Tuple[Dict[Tuple[int, int], float], Dict[Tuple[int, int], float], Dict[Tuple[int, int], float]]:
    """
    Lê todos os CSVs de produtores e agrega QtProduced, QtSold e Stock por (Day, Year).
    
    Returns:
        Tupla (totals_produced, totals_sold, totals_stock) onde:
        - totals_produced: soma de QtProduced de todos os produtores por (Day, Year)
        - totals_sold: soma de QtSold de todos os produtores por (Day, Year)
        - totals_stock: soma de Stock final de todos os produtores por (Day, Year)
    """
    totals_produced = defaultdict(float)
    totals_sold = defaultdict(float)
    totals_stock = defaultdict(float)
    producer_dir = Path(csv_dir) / "produtores"
    
    if not producer_dir.exists():
        print(f"AVISO: Diretório {producer_dir} não encontrado")
        return totals_produced, totals_sold, totals_stock
    
    csv_files = glob.glob(str(producer_dir / "*.csv"))
    
    if not csv_files:
        print(f"AVISO: Nenhum arquivo CSV encontrado em {producer_dir}")
        return totals_produced, totals_sold, totals_stock
    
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
                        qt_produced = float(row['QtProduced'])
                        qt_sold = float(row['QtSold'])
                        stock = float(row['Stock'])
                        
                        totals_produced[(day, year)] += qt_produced
                        totals_sold[(day, year)] += qt_sold
                        totals_stock[(day, year)] += stock
                    except (ValueError, KeyError) as e:
                        print(f"AVISO: Erro ao processar linha em {csv_file}: {e}")
                        continue
        except Exception as e:
            print(f"ERRO: Não foi possível ler {csv_file}: {e}")
    
    return totals_produced, totals_sold, totals_stock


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


def read_traders_data(csv_dir: str) -> Tuple[Dict[Tuple[int, int], float], Dict[Tuple[int, int], float], Dict[Tuple[int, int], float]]:
    """
    Lê todos os CSVs de traders e agrega QtBought, QtSold e Stock por (Day, Year).
    
    Os traders têm colunas para cada estado no formato: {ESTADO}QtBought, {ESTADO}QtSold, {ESTADO}Stock
    
    Returns:
        Tupla (totals_bought, totals_sold, totals_stock) onde:
        - totals_bought: soma de todas as compras de todos os traders e estados por (Day, Year)
        - totals_sold: soma de todas as vendas de todos os traders e estados por (Day, Year)
        - totals_stock: soma de Stock final de todos os traders/estados por (Day, Year)
    """
    totals_bought = defaultdict(float)
    totals_sold = defaultdict(float)
    totals_stock = defaultdict(float)
    traders_dir = Path(csv_dir) / "traders"
    
    if not traders_dir.exists():
        print(f"AVISO: Diretório {traders_dir} não encontrado")
        return totals_bought, totals_sold, totals_stock
    
    csv_files = glob.glob(str(traders_dir / "*.csv"))
    
    if not csv_files:
        print(f"AVISO: Nenhum arquivo CSV encontrado em {traders_dir}")
        return totals_bought, totals_sold, totals_stock
    
    for csv_file in csv_files:
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                # Obter header para identificar colunas QtBought, QtSold e Stock
                header = reader.fieldnames
                if not header:
                    continue
                
                # Identificar estados e suas colunas
                # Formato: {ESTADO}QtBought, {ESTADO}QtSold, {ESTADO}Stock
                state_codes = set()
                for col in header:
                    if col.endswith('QtBought'):
                        state_code = col.replace('QtBought', '')
                        state_codes.add(state_code)
                
                for row in reader:
                    # Pular linhas vazias
                    if not row or not row.get('Day') or not row.get('Year'):
                        continue
                    
                    try:
                        day = int(row['Day'])
                        year = int(row['Year'])
                        
                        for state_code in state_codes:
                            bought_col = f"{state_code}QtBought"
                            sold_col = f"{state_code}QtSold"
                            stock_col = f"{state_code}Stock"
                            
                            try:
                                value_bought = row.get(bought_col, '0')
                                value_sold = row.get(sold_col, '0')
                                value_stock = row.get(stock_col, '0')
                                
                                # Ignorar valores inválidos
                                if isinstance(value_bought, str) and ('cartago' in value_bought.lower() or 'opfeedback' in value_bought.lower()):
                                    continue
                                if isinstance(value_sold, str) and ('cartago' in value_sold.lower() or 'opfeedback' in value_sold.lower()):
                                    continue
                                if isinstance(value_stock, str) and ('cartago' in value_stock.lower() or 'opfeedback' in value_stock.lower()):
                                    continue
                                
                                qt_bought = float(value_bought)
                                qt_sold = float(value_sold)
                                stock = float(value_stock)
                                
                                totals_bought[(day, year)] += qt_bought
                                totals_sold[(day, year)] += qt_sold
                                totals_stock[(day, year)] += stock
                            except (ValueError, TypeError):
                                continue
                    except (ValueError, KeyError) as e:
                        print(f"AVISO: Erro ao processar linha em {csv_file}: {e}")
                        continue
        except Exception as e:
            print(f"ERRO: Não foi possível ler {csv_file}: {e}")
    
    return totals_bought, totals_sold, totals_stock


def validate_balance(produced: Dict[Tuple[int, int], float],
                    sold_producers: Dict[Tuple[int, int], float],
                    stock_producers: Dict[Tuple[int, int], float],
                    traders_bought: Dict[Tuple[int, int], float],
                    traders_sold: Dict[Tuple[int, int], float],
                    stock_traders: Dict[Tuple[int, int], float],
                    consumers: Dict[Tuple[int, int], float],
                    ports: Dict[Tuple[int, int], float],
                    tolerance: float) -> list:
    """
    Valida o balanço usando 4 critérios sequenciais.
    
    Critério 1: Produção = Estoque Final + Vendas (produtores)
    Critério 2: Vendas Produtores = Compras Traders
    Critério 3: Compras Traders = Vendas Traders + Estoque Final Traders
    Critério 4: Vendas Traders = Compras Consumidores + Compras Portos
    
    Args:
        produced: Dict com produção total por (Day, Year)
        sold_producers: Dict com vendas totais de produtores por (Day, Year)
        stock_producers: Dict com estoque final total de produtores por (Day, Year)
        traders_bought: Dict com compras de traders por (Day, Year)
        traders_sold: Dict com vendas de traders por (Day, Year)
        stock_traders: Dict com estoque final total de traders por (Day, Year)
        consumers: Dict com compras de consumidores por (Day, Year)
        ports: Dict com compras de portos por (Day, Year)
        tolerance: Tolerância para diferenças numéricas
    
    Returns:
        Lista de tuplas com todos os valores e status de cada critério
    """
    results = []
    
    # Obter todos os dias únicos de todas as fontes
    all_days = set(produced.keys()) | set(sold_producers.keys()) | set(stock_producers.keys()) | \
               set(traders_bought.keys()) | set(traders_sold.keys()) | set(stock_traders.keys()) | \
               set(consumers.keys()) | set(ports.keys())
    
    if not all_days:
        print("ERRO: Nenhum dado encontrado para validação")
        return results
    
    # Ordenar por (year, day) para relatório consistente
    sorted_days = sorted(all_days, key=lambda x: (x[1], x[0]))
    
    for day, year in sorted_days:
        total_produced = produced.get((day, year), 0.0)
        total_sold_producers = sold_producers.get((day, year), 0.0)
        total_stock_producers = stock_producers.get((day, year), 0.0)
        total_traders_bought = traders_bought.get((day, year), 0.0)
        total_traders_sold = traders_sold.get((day, year), 0.0)
        total_stock_traders = stock_traders.get((day, year), 0.0)
        total_consumers = consumers.get((day, year), 0.0)
        total_ports = ports.get((day, year), 0.0)
        total_final_received = total_consumers + total_ports
        
        # Critério 1: Produção = Estoque Final + Vendas (produtores)
        criterio1_left = total_produced
        criterio1_right = total_stock_producers + total_sold_producers
        diff_criterio1 = abs(criterio1_left - criterio1_right)
        criterio1_ok = diff_criterio1 <= tolerance
        
        # Critério 2: Vendas Produtores = Compras Traders
        criterio2_left = total_sold_producers
        criterio2_right = total_traders_bought
        diff_criterio2 = abs(criterio2_left - criterio2_right)
        criterio2_ok = diff_criterio2 <= tolerance
        
        # Critério 3: Compras Traders = Vendas Traders + Estoque Final Traders
        criterio3_left = total_traders_bought
        criterio3_right = total_traders_sold + total_stock_traders
        diff_criterio3 = abs(criterio3_left - criterio3_right)
        criterio3_ok = diff_criterio3 <= tolerance
        
        # Critério 4: Vendas Traders = Compras Consumidores + Compras Portos
        criterio4_left = total_traders_sold
        criterio4_right = total_final_received
        diff_criterio4 = abs(criterio4_left - criterio4_right)
        criterio4_ok = diff_criterio4 <= tolerance
        
        # Determinar status: OK se todos os critérios passaram, senão marcar qual falhou primeiro
        if criterio1_ok and criterio2_ok and criterio3_ok and criterio4_ok:
            status = "OK"
        elif not criterio1_ok:
            status = "CRITERIO_1_FAIL"
        elif not criterio2_ok:
            status = "CRITERIO_2_FAIL"
        elif not criterio3_ok:
            status = "CRITERIO_3_FAIL"
        else:  # criterio4_ok == False
            status = "CRITERIO_4_FAIL"
        
        results.append((day, year, total_produced, total_sold_producers, total_stock_producers,
                       total_traders_bought, total_traders_sold, total_stock_traders,
                       total_consumers, total_ports,
                       criterio1_ok, criterio2_ok, criterio3_ok, criterio4_ok, status,
                       diff_criterio1, diff_criterio2, diff_criterio3, diff_criterio4))
    
    return results


def print_console_report(results: list):
    """Imprime relatório formatado no console."""
    if not results:
        print("Nenhum resultado para exibir.")
        return
    
    ok_days = [r for r in results if r[14] == "OK"]
    problematic_days = [r for r in results if r[14] != "OK"]
    
    # Contar falhas por critério (todos os dias onde cada critério falhou, não apenas os que falharam primeiro)
    criterio1_fails = len([r for r in results if not r[10]])  # c1_ok está na posição 10
    criterio2_fails = len([r for r in results if not r[11]])  # c2_ok está na posição 11
    criterio3_fails = len([r for r in results if not r[12]])  # c3_ok está na posição 12
    criterio4_fails = len([r for r in results if not r[13]])  # c4_ok está na posição 13
    
    print("\n" + "="*140)
    print("RELATÓRIO DE VALIDAÇÃO DE BALANÇO DE MILHO")
    print("="*140)
    print(f"\nTotal de dias validados: {len(results)}")
    print(f"Dias OK: {len(ok_days)}")
    print(f"Dias problemáticos: {len(problematic_days)}")
    print(f"\nFalhas por critério:")
    print(f"  - Critério 1 (Produção = Estoque + Vendas): {criterio1_fails}")
    print(f"  - Critério 2 (Vendas Produtores = Compras Traders): {criterio2_fails}")
    print(f"  - Critério 3 (Compras Traders = Vendas + Estoque Traders): {criterio3_fails}")
    print(f"  - Critério 4 (Vendas Traders = Compras Consumidores + Portos): {criterio4_fails}")
    print(f"\nTolerância utilizada: {TOLERANCE}")
    
    if problematic_days:
        print("\n" + "-"*200)
        print("DIAS PROBLEMÁTICOS:")
        print("-"*200)
        print(f"{'Day':<6} {'Year':<6} {'Status':<18} {'Prod':<12} {'SoldProd':<12} {'StockProd':<12} {'C1':<4} "
              f"{'SoldProd':<12} {'BoughtTraders':<14} {'C2':<4} "
              f"{'BoughtTraders':<14} {'SoldTraders':<14} {'StockTraders':<14} {'C3':<4} "
              f"{'SoldTraders':<14} {'BoughtConsumers':<16} {'BoughtPorts':<14} {'C4':<4}")
        print("-"*200)
        
        for (day, year, produced, sold_prod, stock_prod, traders_bought, traders_sold, 
             stock_trad, consumers, ports, c1_ok, c2_ok, c3_ok, c4_ok, status,
             diff_c1, diff_c2, diff_c3, diff_c4) in problematic_days:
            c1_str = "OK" if c1_ok else "FAIL"
            c2_str = "OK" if c2_ok else "FAIL"
            c3_str = "OK" if c3_ok else "FAIL"
            c4_str = "OK" if c4_ok else "FAIL"
            print(f"{day:<6} {year:<6} {status:<18} "
                  f"{produced:<12.6f} {sold_prod:<12.6f} {stock_prod:<12.6f} {c1_str:<4} "
                  f"{sold_prod:<12.6f} {traders_bought:<14.6f} {c2_str:<4} "
                  f"{traders_bought:<14.6f} {traders_sold:<14.6f} {stock_trad:<14.6f} {c3_str:<4} "
                  f"{traders_sold:<14.6f} {consumers:<16.6f} {ports:<14.6f} {c4_str:<4}")
        
        print("\n" + "-"*140)
        print("RESUMO DOS CRITÉRIOS:")
        print("-"*140)
        print("Critério 1: Produção = Estoque Final + Vendas (produtores)")
        print("Critério 2: Vendas Produtores = Compras Traders (verifica leilão em tempo hábil)")
        print("Critério 3: Compras Traders = Vendas Traders + Estoque Final Traders")
        print("Critério 4: Vendas Traders = Compras Consumidores + Compras Portos")
    else:
        print("\n✓ Nenhuma divergência encontrada! Todos os dias estão OK.")
    
    print("\n" + "="*140)


def write_csv_report(results: list, filename: str):
    """
    Escreve relatório completo em arquivo CSV.
    
    Organiza as colunas mostrando os valores de cada equação antes do status de cada critério:
    - Critério 1: Production, SoldProd, StockProd, Criterio1_OK
    - Critério 2: SoldProd, BoughtTraders, Criterio2_OK
    - Critério 3: BoughtTraders, SoldTraders, StockTraders, Criterio3_OK
    - Critério 4: SoldTraders, BoughtConsumers, BoughtPorts, Criterio4_OK
    """
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([
                'Day', 'Year', 'Status',
                # Critério 1: Production = Stock + Sold
                'Production', 'SoldProd', 'StockProd', 'Criterio1_OK', 'DiffCriterio1',
                # Critério 2: SoldProd = BoughtTraders
                'SoldProd', 'BoughtTraders', 'Criterio2_OK', 'DiffCriterio2',
                # Critério 3: BoughtTraders = SoldTraders + StockTraders
                'BoughtTraders', 'SoldTraders', 'StockTraders', 'Criterio3_OK', 'DiffCriterio3',
                # Critério 4: SoldTraders = BoughtConsumers + BoughtPorts
                'SoldTraders', 'BoughtConsumers', 'BoughtPorts', 'Criterio4_OK', 'DiffCriterio4'
            ])
            
            for (day, year, produced, sold_prod, stock_prod, traders_bought, traders_sold,
                 stock_trad, consumers, ports, c1_ok, c2_ok, c3_ok, c4_ok, status,
                 diff_c1, diff_c2, diff_c3, diff_c4) in results:
                writer.writerow([
                    day, year, status,
                    # Critério 1
                    f"{produced:.10f}",
                    f"{sold_prod:.10f}",
                    f"{stock_prod:.10f}",
                    'OK' if c1_ok else 'FAIL',
                    f"{diff_c1:.10f}",
                    # Critério 2
                    f"{sold_prod:.10f}",
                    f"{traders_bought:.10f}",
                    'OK' if c2_ok else 'FAIL',
                    f"{diff_c2:.10f}",
                    # Critério 3
                    f"{traders_bought:.10f}",
                    f"{traders_sold:.10f}",
                    f"{stock_trad:.10f}",
                    'OK' if c3_ok else 'FAIL',
                    f"{diff_c3:.10f}",
                    # Critério 4
                    f"{traders_sold:.10f}",
                    f"{consumers:.10f}",
                    f"{ports:.10f}",
                    'OK' if c4_ok else 'FAIL',
                    f"{diff_c4:.10f}"
                ])
        
        print(f"\nRelatório CSV gerado: {filename}")
    except Exception as e:
        print(f"ERRO: Não foi possível escrever arquivo {filename}: {e}")


def main():
    """Função principal."""
    print("Iniciando validação de balanço de milho diário...")
    print(f"Diretório de dados: {CSV_OUTPUT_DIR}")
    
    # Ler dados
    print("\nLendo dados de produtores...")
    produced, sold_producers, stock_producers = read_producers_data(CSV_OUTPUT_DIR)
    print(f"  Total de registros de produção: {len(produced)}")
    print(f"  Total de registros de vendas: {len(sold_producers)}")
    print(f"  Total de registros de estoque: {len(stock_producers)}")
    
    print("\nLendo dados de traders...")
    traders_bought, traders_sold, stock_traders = read_traders_data(CSV_OUTPUT_DIR)
    print(f"  Total de registros de compras por traders: {len(traders_bought)}")
    print(f"  Total de registros de vendas por traders: {len(traders_sold)}")
    print(f"  Total de registros de estoque por traders: {len(stock_traders)}")
    
    print("\nLendo dados de consumidores...")
    consumers = read_consumers_data(CSV_OUTPUT_DIR)
    print(f"  Total de registros de consumidores: {len(consumers)}")
    
    print("\nLendo dados de portos...")
    ports = read_ports_data(CSV_OUTPUT_DIR)
    print(f"  Total de registros de portos: {len(ports)}")
    
    # Validar
    print("\nValidando balanço com 4 critérios...")
    results = validate_balance(produced, sold_producers, stock_producers,
                               traders_bought, traders_sold, stock_traders,
                               consumers, ports, TOLERANCE)
    
    # Gerar relatórios
    print_console_report(results)
    write_csv_report(results, REPORT_FILENAME)
    
    # Retornar código de saída apropriado
    problematic_days = [r for r in results if r[14] != "OK"]
    if problematic_days:
        print(f"\nAVISO: {len(problematic_days)} dia(s) problemático(s) encontrado(s). Verifique o relatório.")
        return 1
    else:
        print("\n✓ Validação concluída com sucesso!")
        return 0


if __name__ == "__main__":
    exit(main())

