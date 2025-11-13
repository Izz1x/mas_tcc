#!/usr/bin/env python3
"""
Script de Geração de Relatório Econômico Anual

Gera relatório CSV agregado por ano contendo:
1. Produção total por ano
2. Compras de consumidores (mercado interno) por ano
3. Compras de portos (exportação) por ano
4. Receita dos produtores por ano
5. Impostos arrecadados pelo governo por ano
6. Informações financeiras de cada trader por ano (money_out, money_in, profit)

O relatório é gerado como um CSV com uma linha por ano, permitindo melhor visualização
dos dados ao longo do tempo, especialmente útil para datasets com milhares de registros.
"""

import csv
import glob
from pathlib import Path
from collections import defaultdict
from typing import Dict, Tuple, DefaultDict

# Configurações
CSV_OUTPUT_DIR_1 = "csv_output1"
CSV_OUTPUT_DIR_2 = "csv_output2"
REPORT_CSV_FILENAME_1 = "report1.csv"
REPORT_CSV_FILENAME_2 = "report2.csv"


def is_valid_value(value: str) -> bool:
    """Verifica se um valor é válido (não é um objeto Cartago ou vazio)."""
    if not value or not isinstance(value, str):
        return False
    value_lower = value.lower().strip()
    return not ('cartago' in value_lower or 'opfeedback' in value_lower or value_lower == '')


def calculate_total_producer_revenue(csv_dir: str) -> Dict[int, float]:
    """
    Calcula o total de dinheiro arrecadado por todos os produtores, agregado por ano.
    
    Soma todos os valores de MoneyIn de todos os dias de todos os produtores, agrupando por ano.
    
    Returns:
        Dict com chave = ano (int) e valor = total de dinheiro arrecadado no ano
    """
    revenue_by_year: DefaultDict[int, float] = defaultdict(float)
    producers_dir = Path(csv_dir) / "produtores"
    
    if not producers_dir.exists():
        print(f"AVISO: Diretório {producers_dir} não encontrado")
        return dict(revenue_by_year)
    
    csv_files = glob.glob(str(producers_dir / "*.csv"))
    
    if not csv_files:
        print(f"AVISO: Nenhum arquivo CSV encontrado em {producers_dir}")
        return dict(revenue_by_year)
    
    for csv_file in csv_files:
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                
                # Somar todos os valores de MoneyIn agrupando por ano
                for row in reader:
                    if not row or not row.get('Day'):
                        continue
                    
                    # Obter ano
                    year_str = row.get('Year', '')
                    if not year_str or not is_valid_value(str(year_str)):
                        continue
                    
                    try:
                        year = int(float(year_str))
                    except (ValueError, TypeError):
                        continue
                    
                    money_in = row.get('MoneyIn', '0')
                    if is_valid_value(str(money_in)):
                        try:
                            revenue_by_year[year] += float(money_in)
                        except (ValueError, TypeError):
                            pass
                
        except Exception as e:
            print(f"ERRO: Não foi possível processar {csv_file}: {e}")
            continue
    
    return dict(revenue_by_year)


def calculate_trader_financials(csv_dir: str) -> Dict[str, Dict[int, Dict[str, float]]]:
    """
    Calcula informações financeiras de cada trader, agregadas por ano.
    
    Para cada trader, soma todos os valores de MoneyIn e MoneyOut de todos os estados
    agrupando por ano.
    
    Returns:
        Dict com chave = nome do trader, valor = Dict[ano, Dict com]:
        - 'money_out': total gasto no ano
        - 'money_in': total recuperado no ano
        - 'profit': lucro no ano (money_in - money_out)
        - 'profit_percentage': percentual de retorno (profit / money_out * 100) ou 0.0 se money_out == 0
    """
    trader_data: Dict[str, DefaultDict[int, Dict[str, float]]] = {}
    traders_dir = Path(csv_dir) / "traders"
    
    if not traders_dir.exists():
        print(f"AVISO: Diretório {traders_dir} não encontrado")
        return {}
    
    csv_files = glob.glob(str(traders_dir / "*.csv"))
    
    if not csv_files:
        print(f"AVISO: Nenhum arquivo CSV encontrado em {traders_dir}")
        return {}
    
    for csv_file in csv_files:
        trader_name = Path(csv_file).stem  # Nome sem extensão
        
        # Inicializar estrutura para este trader
        if trader_name not in trader_data:
            trader_data[trader_name] = defaultdict(lambda: {'money_in': 0.0, 'money_out': 0.0, 'profit': 0.0, 'profit_percentage': 0.0})
        
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                header = reader.fieldnames
                if not header:
                    continue
                
                # Identificar colunas MoneyIn e MoneyOut por estado
                money_in_cols = [col for col in header if col.endswith('MoneyIn')]
                money_out_cols = [col for col in header if col.endswith('MoneyOut')]
                
                # Agregar MoneyIn e MoneyOut por ano
                for row in reader:
                    # Pular linhas vazias
                    if not row or not row.get('Day'):
                        continue
                    
                    # Obter ano
                    year_str = row.get('Year', '')
                    if not year_str or not is_valid_value(str(year_str)):
                        continue
                    
                    try:
                        year = int(float(year_str))
                    except (ValueError, TypeError):
                        continue
                    
                    # Somar MoneyIn de todos os estados neste dia
                    for col in money_in_cols:
                        value = row.get(col, '0')
                        if is_valid_value(str(value)):
                            try:
                                trader_data[trader_name][year]['money_in'] += float(value)
                            except (ValueError, TypeError):
                                pass
                    
                    # Somar MoneyOut de todos os estados neste dia
                    for col in money_out_cols:
                        value = row.get(col, '0')
                        if is_valid_value(str(value)):
                            try:
                                trader_data[trader_name][year]['money_out'] += float(value)
                            except (ValueError, TypeError):
                                pass
                
                # Calcular profit e profit_percentage para cada ano
                for year in trader_data[trader_name]:
                    money_in = trader_data[trader_name][year]['money_in']
                    money_out = trader_data[trader_name][year]['money_out']
                    profit = money_in - money_out
                    trader_data[trader_name][year]['profit'] = profit
                    
                    # Calcular profit_percentage (ROI): (profit / money_out) * 100
                    # Se money_out == 0, definir como 0.0 (sem investimento, sem ROI definido)
                    if money_out > 0:
                        trader_data[trader_name][year]['profit_percentage'] = (profit / money_out) * 100
                    else:
                        trader_data[trader_name][year]['profit_percentage'] = 0.0
                
        except Exception as e:
            print(f"ERRO: Não foi possível processar {csv_file}: {e}")
            continue
    
    # Converter defaultdict para dict normal
    result = {}
    for trader_name, years_dict in trader_data.items():
        result[trader_name] = {year: dict(metrics) for year, metrics in years_dict.items()}
    
    return result


def calculate_total_tax_revenue(csv_dir: str) -> Dict[int, float]:
    """
    Calcula o imposto total arrecadado pelo governo, agregado por ano.
    
    Soma todos os valores da coluna TaxRevenue no arquivo governo.csv, agrupando por ano.
    
    Returns:
        Dict com chave = ano (int) e valor = total de impostos arrecadados no ano
    """
    tax_by_year: DefaultDict[int, float] = defaultdict(float)
    governo_file = Path(csv_dir) / "governo.csv"
    
    if not governo_file.exists():
        print(f"AVISO: Arquivo {governo_file} não encontrado")
        return dict(tax_by_year)
    
    try:
        with open(governo_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            for row in reader:
                # Pular linhas vazias
                if not row or not row.get('Day'):
                    continue
                
                # Obter ano
                year_str = row.get('Year', '')
                if not year_str or not is_valid_value(str(year_str)):
                    continue
                
                try:
                    year = int(float(year_str))
                except (ValueError, TypeError):
                    continue
                
                tax_revenue = row.get('TaxRevenue', '0')
                if is_valid_value(str(tax_revenue)):
                    try:
                        tax_by_year[year] += float(tax_revenue)
                    except (ValueError, TypeError):
                        pass
                        
    except Exception as e:
        print(f"ERRO: Não foi possível ler {governo_file}: {e}")
    
    return dict(tax_by_year)


def calculate_total_production(csv_dir: str) -> Dict[int, float]:
    """
    Calcula a produção total de todos os produtores, agregada por ano.
    
    Soma todos os valores de QtProduced de todos os dias de cada produtor, agrupando por ano.
    
    Returns:
        Dict com chave = ano (int) e valor = produção total do ano
    """
    production_by_year: DefaultDict[int, float] = defaultdict(float)
    producers_dir = Path(csv_dir) / "produtores"
    
    if not producers_dir.exists():
        print(f"AVISO: Diretório {producers_dir} não encontrado")
        return dict(production_by_year)
    
    csv_files = glob.glob(str(producers_dir / "*.csv"))
    
    if not csv_files:
        print(f"AVISO: Nenhum arquivo CSV encontrado em {producers_dir}")
        return dict(production_by_year)
    
    for csv_file in csv_files:
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                
                # Somar todos os valores de QtProduced agrupando por ano
                for row in reader:
                    if not row or not row.get('Day'):
                        continue
                    
                    # Obter ano
                    year_str = row.get('Year', '')
                    if not year_str or not is_valid_value(str(year_str)):
                        continue
                    
                    try:
                        year = int(float(year_str))
                    except (ValueError, TypeError):
                        continue
                    
                    qt_produced = row.get('QtProduced', '0')
                    if is_valid_value(str(qt_produced)):
                        try:
                            production_by_year[year] += float(qt_produced)
                        except (ValueError, TypeError):
                            pass
                
        except Exception as e:
            print(f"ERRO: Não foi possível processar {csv_file}: {e}")
            continue
    
    return dict(production_by_year)


def calculate_total_consumer_purchases(csv_dir: str) -> Dict[int, float]:
    """
    Calcula o total comprado por consumidores (mercado interno), agregado por ano.
    
    Soma todos os valores de QtBought de todos os arquivos de consumidores, agrupando por ano.
    
    Returns:
        Dict com chave = ano (int) e valor = total comprado por consumidores no ano
    """
    purchases_by_year: DefaultDict[int, float] = defaultdict(float)
    consumers_dir = Path(csv_dir) / "consumidores"
    
    if not consumers_dir.exists():
        print(f"AVISO: Diretório {consumers_dir} não encontrado")
        return dict(purchases_by_year)
    
    csv_files = glob.glob(str(consumers_dir / "*.csv"))
    
    if not csv_files:
        print(f"AVISO: Nenhum arquivo CSV encontrado em {consumers_dir}")
        return dict(purchases_by_year)
    
    for csv_file in csv_files:
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                
                for row in reader:
                    if not row or not row.get('Day'):
                        continue
                    
                    # Obter ano
                    year_str = row.get('Year', '')
                    if not year_str or not is_valid_value(str(year_str)):
                        continue
                    
                    try:
                        year = int(float(year_str))
                    except (ValueError, TypeError):
                        continue
                    
                    qt_bought = row.get('QtBought', '0')
                    if is_valid_value(str(qt_bought)):
                        try:
                            purchases_by_year[year] += float(qt_bought)
                        except (ValueError, TypeError):
                            pass
                            
        except Exception as e:
            print(f"ERRO: Não foi possível processar {csv_file}: {e}")
            continue
    
    return dict(purchases_by_year)


def calculate_total_port_purchases(csv_dir: str) -> Dict[int, float]:
    """
    Calcula o total comprado por portos (exportação), agregado por ano.
    
    Soma todos os valores de QtBought de todos os arquivos de portos, agrupando por ano.
    
    Returns:
        Dict com chave = ano (int) e valor = total comprado por portos no ano (exportado)
    """
    purchases_by_year: DefaultDict[int, float] = defaultdict(float)
    ports_dir = Path(csv_dir) / "portos"
    
    if not ports_dir.exists():
        print(f"AVISO: Diretório {ports_dir} não encontrado")
        return dict(purchases_by_year)
    
    csv_files = glob.glob(str(ports_dir / "*.csv"))
    
    if not csv_files:
        print(f"AVISO: Nenhum arquivo CSV encontrado em {ports_dir}")
        return dict(purchases_by_year)
    
    for csv_file in csv_files:
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                
                for row in reader:
                    if not row or not row.get('Day'):
                        continue
                    
                    # Obter ano
                    year_str = row.get('Year', '')
                    if not year_str or not is_valid_value(str(year_str)):
                        continue
                    
                    try:
                        year = int(float(year_str))
                    except (ValueError, TypeError):
                        continue
                    
                    qt_bought = row.get('QtBought', '0')
                    if is_valid_value(str(qt_bought)):
                        try:
                            purchases_by_year[year] += float(qt_bought)
                        except (ValueError, TypeError):
                            pass
                            
        except Exception as e:
            print(f"ERRO: Não foi possível processar {csv_file}: {e}")
            continue
    
    return dict(purchases_by_year)


def calculate_avg_producer_sale_price(csv_dir: str) -> Dict[int, float]:
    """
    Calcula o preço médio de venda dos produtores, agregado por ano.
    
    Fórmula: Total MoneyIn / Total QtSold por ano (agregado de todos os produtores).
    
    Returns:
        Dict com chave = ano (int) e valor = preço médio de venda no ano
    """
    money_in_by_year: DefaultDict[int, float] = defaultdict(float)
    qt_sold_by_year: DefaultDict[int, float] = defaultdict(float)
    producers_dir = Path(csv_dir) / "produtores"
    
    if not producers_dir.exists():
        print(f"AVISO: Diretório {producers_dir} não encontrado")
        return {}
    
    csv_files = glob.glob(str(producers_dir / "*.csv"))
    
    if not csv_files:
        print(f"AVISO: Nenhum arquivo CSV encontrado em {producers_dir}")
        return {}
    
    for csv_file in csv_files:
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                
                for row in reader:
                    if not row or not row.get('Day'):
                        continue
                    
                    # Obter ano
                    year_str = row.get('Year', '')
                    if not year_str or not is_valid_value(str(year_str)):
                        continue
                    
                    try:
                        year = int(float(year_str))
                    except (ValueError, TypeError):
                        continue
                    
                    # Somar MoneyIn
                    money_in = row.get('MoneyIn', '0')
                    if is_valid_value(str(money_in)):
                        try:
                            money_in_by_year[year] += float(money_in)
                        except (ValueError, TypeError):
                            pass
                    
                    # Somar QtSold
                    qt_sold = row.get('QtSold', '0')
                    if is_valid_value(str(qt_sold)):
                        try:
                            qt_sold_by_year[year] += float(qt_sold)
                        except (ValueError, TypeError):
                            pass
                
        except Exception as e:
            print(f"ERRO: Não foi possível processar {csv_file}: {e}")
            continue
    
    # Calcular preço médio por ano
    avg_price_by_year = {}
    for year in set(money_in_by_year.keys()) | set(qt_sold_by_year.keys()):
        total_money_in = money_in_by_year.get(year, 0.0)
        total_qt_sold = qt_sold_by_year.get(year, 0.0)
        
        if total_qt_sold > 0:
            avg_price_by_year[year] = total_money_in / total_qt_sold
        else:
            avg_price_by_year[year] = 0.0
    
    return avg_price_by_year


def calculate_avg_port_purchase_price(csv_dir: str) -> Dict[int, float]:
    """
    Calcula o preço médio de compra dos portos, agregado por ano.
    
    Fórmula: Total MoneyOut / Total QtBought por ano (agregado de todos os portos).
    
    Returns:
        Dict com chave = ano (int) e valor = preço médio de compra no ano
    """
    money_out_by_year: DefaultDict[int, float] = defaultdict(float)
    qt_bought_by_year: DefaultDict[int, float] = defaultdict(float)
    ports_dir = Path(csv_dir) / "portos"
    
    if not ports_dir.exists():
        print(f"AVISO: Diretório {ports_dir} não encontrado")
        return {}
    
    csv_files = glob.glob(str(ports_dir / "*.csv"))
    
    if not csv_files:
        print(f"AVISO: Nenhum arquivo CSV encontrado em {ports_dir}")
        return {}
    
    for csv_file in csv_files:
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                
                for row in reader:
                    if not row or not row.get('Day'):
                        continue
                    
                    # Obter ano
                    year_str = row.get('Year', '')
                    if not year_str or not is_valid_value(str(year_str)):
                        continue
                    
                    try:
                        year = int(float(year_str))
                    except (ValueError, TypeError):
                        continue
                    
                    # Somar MoneyOut
                    money_out = row.get('MoneyOut', '0')
                    if is_valid_value(str(money_out)):
                        try:
                            money_out_by_year[year] += float(money_out)
                        except (ValueError, TypeError):
                            pass
                    
                    # Somar QtBought
                    qt_bought = row.get('QtBought', '0')
                    if is_valid_value(str(qt_bought)):
                        try:
                            qt_bought_by_year[year] += float(qt_bought)
                        except (ValueError, TypeError):
                            pass
                
        except Exception as e:
            print(f"ERRO: Não foi possível processar {csv_file}: {e}")
            continue
    
    # Calcular preço médio por ano
    avg_price_by_year = {}
    for year in set(money_out_by_year.keys()) | set(qt_bought_by_year.keys()):
        total_money_out = money_out_by_year.get(year, 0.0)
        total_qt_bought = qt_bought_by_year.get(year, 0.0)
        
        if total_qt_bought > 0:
            avg_price_by_year[year] = total_money_out / total_qt_bought
        else:
            avg_price_by_year[year] = 0.0
    
    return avg_price_by_year


def calculate_avg_consumer_purchase_price(csv_dir: str) -> Dict[int, float]:
    """
    Calcula o preço médio de compra dos consumidores, agregado por ano.
    
    Fórmula: Total MoneyOut / Total QtBought por ano (agregado de todos os consumidores).
    
    Returns:
        Dict com chave = ano (int) e valor = preço médio de compra no ano
    """
    money_out_by_year: DefaultDict[int, float] = defaultdict(float)
    qt_bought_by_year: DefaultDict[int, float] = defaultdict(float)
    consumers_dir = Path(csv_dir) / "consumidores"
    
    if not consumers_dir.exists():
        print(f"AVISO: Diretório {consumers_dir} não encontrado")
        return {}
    
    csv_files = glob.glob(str(consumers_dir / "*.csv"))
    
    if not csv_files:
        print(f"AVISO: Nenhum arquivo CSV encontrado em {consumers_dir}")
        return {}
    
    for csv_file in csv_files:
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                
                for row in reader:
                    if not row or not row.get('Day'):
                        continue
                    
                    # Obter ano
                    year_str = row.get('Year', '')
                    if not year_str or not is_valid_value(str(year_str)):
                        continue
                    
                    try:
                        year = int(float(year_str))
                    except (ValueError, TypeError):
                        continue
                    
                    # Somar MoneyOut
                    money_out = row.get('MoneyOut', '0')
                    if is_valid_value(str(money_out)):
                        try:
                            money_out_by_year[year] += float(money_out)
                        except (ValueError, TypeError):
                            pass
                    
                    # Somar QtBought
                    qt_bought = row.get('QtBought', '0')
                    if is_valid_value(str(qt_bought)):
                        try:
                            qt_bought_by_year[year] += float(qt_bought)
                        except (ValueError, TypeError):
                            pass
                
        except Exception as e:
            print(f"ERRO: Não foi possível processar {csv_file}: {e}")
            continue
    
    # Calcular preço médio por ano
    avg_price_by_year = {}
    for year in set(money_out_by_year.keys()) | set(qt_bought_by_year.keys()):
        total_money_out = money_out_by_year.get(year, 0.0)
        total_qt_bought = qt_bought_by_year.get(year, 0.0)
        
        if total_qt_bought > 0:
            avg_price_by_year[year] = total_money_out / total_qt_bought
        else:
            avg_price_by_year[year] = 0.0
    
    return avg_price_by_year


def print_console_report(trader_data: Dict[str, Dict[str, float]], 
                         total_tax: float,
                         total_production: float,
                         total_consumers: float,
                         total_ports: float,
                         total_producer_revenue: float):
    """Imprime relatório formatado no console."""
    print("\n" + "="*80)
    print("RELATÓRIO ECONÔMICO")
    print("="*80)
    
    # Produção e distribuição
    print("\n1. PRODUÇÃO E DISTRIBUIÇÃO:")
    print("-" * 80)
    print(f"   Total Produzido: {total_production:>20,.2f}")
    print(f"   Total Vendido Internamente: {total_consumers:>15,.2f}")
    print(f"   Total Exportado: {total_ports:>20,.2f}")
    print(f"   Total Dinheiro Arrecadado pelos Produtores: R$ {total_producer_revenue:>15,.2f}")
    
    # Informações financeiras dos traders
    print("\n2. FINANÇAS DOS TRADERS:")
    print("-" * 80)
    if trader_data:
        total_money_out = 0.0
        total_money_in = 0.0
        total_profit = 0.0
        
        for trader_name in sorted(trader_data.keys()):
            data = trader_data[trader_name]
            money_out = data['money_out']
            money_in = data['money_in']
            profit = data['profit']
            
            print(f"\n   {trader_name}:")
            print(f"      Dinheiro Gasto:        R$ {money_out:>15,.2f}")
            print(f"      Dinheiro Recuperado:    R$ {money_in:>15,.2f}")
            print(f"      Lucro:                 R$ {profit:>15,.2f}")
            
            total_money_out += money_out
            total_money_in += money_in
            total_profit += profit
        
        print("\n   " + "-" * 76)
        print(f"   {'TOTAL':30s}")
        print(f"      Dinheiro Gasto:        R$ {total_money_out:>15,.2f}")
        print(f"      Dinheiro Recuperado:    R$ {total_money_in:>15,.2f}")
        print(f"      Lucro:                 R$ {total_profit:>15,.2f}")
    else:
        print("   Nenhum trader encontrado.")
    
    # Imposto total
    print("\n3. IMPOSTO TOTAL ARRECADADO PELO GOVERNO:")
    print("-" * 80)
    print(f"   R$ {total_tax:>15,.2f}")
    
    print("\n" + "="*80)


def write_yearly_csv_report(trader_data: Dict[str, Dict[int, Dict[str, float]]],
                            tax_by_year: Dict[int, float],
                            production_by_year: Dict[int, float],
                            consumers_by_year: Dict[int, float],
                            ports_by_year: Dict[int, float],
                            producer_revenue_by_year: Dict[int, float],
                            avg_producer_sale_price_by_year: Dict[int, float],
                            avg_port_purchase_price_by_year: Dict[int, float],
                            avg_consumer_purchase_price_by_year: Dict[int, float],
                            filename: str):
    """
    Escreve relatório em arquivo CSV com uma linha por ano contendo todas as métricas agregadas.
    
    Args:
        trader_data: Dict[trader_name, Dict[year, Dict[money_in, money_out, profit, profit_percentage]]]
        tax_by_year: Dict[year, total_tax]
        production_by_year: Dict[year, total_production]
        consumers_by_year: Dict[year, total_consumers]
        ports_by_year: Dict[year, total_ports]
        producer_revenue_by_year: Dict[year, total_revenue]
        avg_producer_sale_price_by_year: Dict[year, avg_price]
        avg_port_purchase_price_by_year: Dict[year, avg_price]
        avg_consumer_purchase_price_by_year: Dict[year, avg_price]
        filename: Nome do arquivo CSV de saída
    """
    try:
        # Coletar todos os anos únicos de todas as fontes
        all_years = set()
        all_years.update(tax_by_year.keys())
        all_years.update(production_by_year.keys())
        all_years.update(consumers_by_year.keys())
        all_years.update(ports_by_year.keys())
        all_years.update(producer_revenue_by_year.keys())
        all_years.update(avg_producer_sale_price_by_year.keys())
        all_years.update(avg_port_purchase_price_by_year.keys())
        all_years.update(avg_consumer_purchase_price_by_year.keys())
        
        # Adicionar anos dos traders
        for trader_name, years_dict in trader_data.items():
            all_years.update(years_dict.keys())
        
        if not all_years:
            print("AVISO: Nenhum dado encontrado para gerar relatório")
            return
        
        # Ordenar anos
        sorted_years = sorted(all_years)
        
        # Obter nomes dos traders ordenados
        trader_names = sorted(trader_data.keys())
        
        # Construir cabeçalho
        header = ['Year']
        header.append('TotalProduction')
        header.append('TotalConsumerPurchases')
        header.append('TotalPortPurchases')
        header.append('TotalProducerRevenue')
        header.append('TotalTaxRevenue')
        header.append('AvgProducerSalePrice')
        header.append('AvgPortPurchasePrice')
        header.append('AvgConsumerPurchasePrice')
        
        # Adicionar colunas para cada trader
        for trader_name in trader_names:
            header.append(f'{trader_name}_MoneyOut')
            header.append(f'{trader_name}_MoneyIn')
            header.append(f'{trader_name}_Profit')
            header.append(f'{trader_name}_ProfitPercentage')
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            
            # Escrever cabeçalho
            writer.writerow(header)
            
            # Escrever uma linha para cada ano
            for year in sorted_years:
                row = [year]
                
                # Adicionar métricas básicas
                row.append(production_by_year.get(year, 0.0))
                row.append(consumers_by_year.get(year, 0.0))
                row.append(ports_by_year.get(year, 0.0))
                row.append(producer_revenue_by_year.get(year, 0.0))
                row.append(tax_by_year.get(year, 0.0))
                row.append(avg_producer_sale_price_by_year.get(year, 0.0))
                row.append(avg_port_purchase_price_by_year.get(year, 0.0))
                row.append(avg_consumer_purchase_price_by_year.get(year, 0.0))
                
                # Adicionar dados de cada trader
                for trader_name in trader_names:
                    trader_year_data = trader_data.get(trader_name, {}).get(year, {})
                    row.append(trader_year_data.get('money_out', 0.0))
                    row.append(trader_year_data.get('money_in', 0.0))
                    row.append(trader_year_data.get('profit', 0.0))
                    row.append(trader_year_data.get('profit_percentage', 0.0))
                
                writer.writerow(row)
            
            # Calcular e escrever linha de totais
            total_row = ['TOTAL']
            
            # Totais das métricas básicas
            total_production = sum(production_by_year.values())
            total_consumers = sum(consumers_by_year.values())
            total_ports = sum(ports_by_year.values())
            total_producer_revenue = sum(producer_revenue_by_year.values())
            total_tax = sum(tax_by_year.values())
            
            # Calcular médias ponderadas para preços (total revenue / total quantity)
            total_producer_money_in = sum(producer_revenue_by_year.values())
            total_producer_qt_sold = sum(production_by_year.values())  # Assumindo que toda produção foi vendida
            avg_producer_price_total = total_producer_money_in / total_producer_qt_sold if total_producer_qt_sold > 0 else 0.0
            
            # Para portos: precisamos calcular total MoneyOut e total QtBought
            # Como não temos esses totais diretamente, vamos usar a média das médias anuais ponderada
            # ou calcular a partir dos dados existentes se possível
            # Por simplicidade, vamos calcular média ponderada dos preços médios anuais
            total_port_money_out = 0.0
            total_port_qt_bought = 0.0
            for year in sorted_years:
                port_price = avg_port_purchase_price_by_year.get(year, 0.0)
                port_qt = ports_by_year.get(year, 0.0)
                if port_price > 0 and port_qt > 0:
                    total_port_money_out += port_price * port_qt
                    total_port_qt_bought += port_qt
            avg_port_price_total = total_port_money_out / total_port_qt_bought if total_port_qt_bought > 0 else 0.0
            
            # Para consumidores: similar
            total_consumer_money_out = 0.0
            total_consumer_qt_bought = 0.0
            for year in sorted_years:
                consumer_price = avg_consumer_purchase_price_by_year.get(year, 0.0)
                consumer_qt = consumers_by_year.get(year, 0.0)
                if consumer_price > 0 and consumer_qt > 0:
                    total_consumer_money_out += consumer_price * consumer_qt
                    total_consumer_qt_bought += consumer_qt
            avg_consumer_price_total = total_consumer_money_out / total_consumer_qt_bought if total_consumer_qt_bought > 0 else 0.0
            
            total_row.append(total_production)
            total_row.append(total_consumers)
            total_row.append(total_ports)
            total_row.append(total_producer_revenue)
            total_row.append(total_tax)
            total_row.append(avg_producer_price_total)
            total_row.append(avg_port_price_total)
            total_row.append(avg_consumer_price_total)
            
            # Totais e ROI recalculado para cada trader
            for trader_name in trader_names:
                total_money_out = 0.0
                total_money_in = 0.0
                total_profit = 0.0
                
                # Somar todos os anos para este trader
                for year in sorted_years:
                    trader_year_data = trader_data.get(trader_name, {}).get(year, {})
                    total_money_out += trader_year_data.get('money_out', 0.0)
                    total_money_in += trader_year_data.get('money_in', 0.0)
                    total_profit += trader_year_data.get('profit', 0.0)
                
                # Recalcular ROI baseado nos totais
                if total_money_out > 0:
                    total_profit_percentage = (total_profit / total_money_out) * 100
                else:
                    total_profit_percentage = 0.0
                
                total_row.append(total_money_out)
                total_row.append(total_money_in)
                total_row.append(total_profit)
                total_row.append(total_profit_percentage)
            
            writer.writerow(total_row)
        
        print(f"\nRelatório CSV anual gerado: {filename}")
        print(f"  {len(sorted_years)} ano(s) processado(s)")
        
    except Exception as e:
        print(f"ERRO: Não foi possível escrever arquivo {filename}: {e}")


def process_dataset(csv_dir: str, report_filename: str, dataset_name: str):
    """
    Processa um conjunto de dados e gera um relatório CSV.
    
    Args:
        csv_dir: Diretório contendo os CSVs de entrada
        report_filename: Nome do arquivo CSV de saída
        dataset_name: Nome descritivo do conjunto de dados (para logs)
    """
    print(f"\n{'='*80}")
    print(f"Processando conjunto de dados: {dataset_name}")
    print(f"Diretório de dados: {csv_dir}")
    print(f"{'='*80}")
    
    # Calcular métricas agregadas por ano
    print("\nCalculando produção total por ano...")
    production_by_year = calculate_total_production(csv_dir)
    total_years = len(production_by_year)
    print(f"  {total_years} ano(s) encontrado(s) com dados de produção")
    
    print("\nCalculando compras de consumidores (mercado interno) por ano...")
    consumers_by_year = calculate_total_consumer_purchases(csv_dir)
    print(f"  {len(consumers_by_year)} ano(s) encontrado(s) com dados de consumidores")
    
    print("\nCalculando compras de portos (exportação) por ano...")
    ports_by_year = calculate_total_port_purchases(csv_dir)
    print(f"  {len(ports_by_year)} ano(s) encontrado(s) com dados de portos")
    
    print("\nCalculando dinheiro arrecadado pelos produtores por ano...")
    producer_revenue_by_year = calculate_total_producer_revenue(csv_dir)
    print(f"  {len(producer_revenue_by_year)} ano(s) encontrado(s) com dados de receita")
    
    print("\nCalculando informações financeiras dos traders por ano...")
    trader_data = calculate_trader_financials(csv_dir)
    print(f"  {len(trader_data)} trader(s) processado(s)")
    
    print("\nCalculando imposto total arrecadado por ano...")
    tax_by_year = calculate_total_tax_revenue(csv_dir)
    print(f"  {len(tax_by_year)} ano(s) encontrado(s) com dados de impostos")
    
    print("\nCalculando preço médio de venda dos produtores por ano...")
    avg_producer_sale_price_by_year = calculate_avg_producer_sale_price(csv_dir)
    print(f"  {len(avg_producer_sale_price_by_year)} ano(s) encontrado(s) com dados de preço médio de venda")
    
    print("\nCalculando preço médio de compra dos portos por ano...")
    avg_port_purchase_price_by_year = calculate_avg_port_purchase_price(csv_dir)
    print(f"  {len(avg_port_purchase_price_by_year)} ano(s) encontrado(s) com dados de preço médio de compra dos portos")
    
    print("\nCalculando preço médio de compra dos consumidores por ano...")
    avg_consumer_purchase_price_by_year = calculate_avg_consumer_purchase_price(csv_dir)
    print(f"  {len(avg_consumer_purchase_price_by_year)} ano(s) encontrado(s) com dados de preço médio de compra dos consumidores")
    
    # Gerar relatório CSV anual
    write_yearly_csv_report(trader_data, tax_by_year, production_by_year,
                           consumers_by_year, ports_by_year, producer_revenue_by_year,
                           avg_producer_sale_price_by_year, avg_port_purchase_price_by_year,
                           avg_consumer_purchase_price_by_year, report_filename)
    
    print(f"\nRelatório '{report_filename}' gerado com sucesso para {dataset_name}!")


def main():
    """Função principal."""
    print("="*80)
    print("Iniciando geração de relatórios econômicos anuais")
    print("Processando dois conjuntos de dados simultaneamente")
    print("="*80)
    
    # Processar primeiro conjunto de dados (csv_output1 -> report1.csv)
    process_dataset(CSV_OUTPUT_DIR_1, REPORT_CSV_FILENAME_1, "Conjunto 1 (csv_output1)")
    
    # Processar segundo conjunto de dados (csv_output2 -> report2.csv)
    process_dataset(CSV_OUTPUT_DIR_2, REPORT_CSV_FILENAME_2, "Conjunto 2 (csv_output2)")
    
    print("\n" + "="*80)
    print("Todos os relatórios foram gerados com sucesso!")
    print(f"  - {REPORT_CSV_FILENAME_1} (a partir de {CSV_OUTPUT_DIR_1})")
    print(f"  - {REPORT_CSV_FILENAME_2} (a partir de {CSV_OUTPUT_DIR_2})")
    print("="*80)
    return 0


if __name__ == "__main__":
    exit(main())

