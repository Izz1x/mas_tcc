#!/usr/bin/env python3
"""
Government Trader Impact Analysis Script

Analyzes the impact of introducing a government trader (trader_4) in scenario 2.
The government trader maintains ~30 days of stock per state and bases behavior on international prices.

Key Metrics Analyzed:
1. Price Impact: Domestic consumer prices vs export/port prices
2. Market Availability: Consumer purchases vs port purchases (domestic vs export)
3. Producer Revenue: Comparison between scenarios
4. Trader Strategy Performance: Which traders are punished/rewarded by the government trader
5. Tax Revenue: Government tax collection differences
6. Government Trader Profit: Financial performance of the government trader
7. International Price Correlation: How government trader behavior relates to international prices
"""

import csv
import glob
from pathlib import Path
from collections import defaultdict
from typing import Dict, Tuple, DefaultDict, List
import statistics

# Configurações
CSV_OUTPUT_DIR_1 = "csv_output1"  # Scenario without government trader
CSV_OUTPUT_DIR_2 = "csv_output2"  # Scenario with government trader
INTERNATIONAL_PRICES_FILE = "csv/international_prices.csv"

# Output files
REPORTS_DIR = "analysis/reports"
MAIN_IMPACT_REPORT = f"{REPORTS_DIR}/government_trader_impact.csv"
TRADER_STRATEGY_REPORT = f"{REPORTS_DIR}/trader_strategy_comparison.csv"
PRICE_AVAILABILITY_REPORT = f"{REPORTS_DIR}/price_and_availability_analysis.csv"


def is_valid_value(value: str) -> bool:
    """Verifica se um valor é válido (não é um objeto Cartago ou vazio)."""
    if not value or not isinstance(value, str):
        return False
    value_lower = value.lower().strip()
    return not ('cartago' in value_lower or 'opfeedback' in value_lower or value_lower == '')


def load_international_prices() -> Dict[Tuple[int, int], float]:
    """
    Carrega preços internacionais por (year, day).
    
    Returns:
        Dict[(year, day), price]
    """
    prices = {}
    try:
        with open(INTERNATIONAL_PRICES_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    year = int(float(row['year']))
                    day = int(float(row['day']))
                    price = float(row['price'])
                    prices[(year, day)] = price
                except (ValueError, KeyError):
                    continue
    except FileNotFoundError:
        print(f"AVISO: Arquivo {INTERNATIONAL_PRICES_FILE} não encontrado")
    
    return prices


def calculate_yearly_avg_international_price(year: int, intl_prices: Dict[Tuple[int, int], float]) -> float:
    """Calcula preço médio internacional para um ano."""
    year_prices = [price for (y, d), price in intl_prices.items() if y == year]
    if year_prices:
        return statistics.mean(year_prices)
    return 0.0


def extract_producer_revenue(csv_dir: str) -> Dict[int, float]:
    """Extrai receita total dos produtores por ano."""
    revenue_by_year: DefaultDict[int, float] = defaultdict(float)
    producers_dir = Path(csv_dir) / "produtores"
    
    if not producers_dir.exists():
        return dict(revenue_by_year)
    
    csv_files = glob.glob(str(producers_dir / "*.csv"))
    
    for csv_file in csv_files:
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if not row or not row.get('Day'):
                        continue
                    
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
            print(f"ERRO processando {csv_file}: {e}")
            continue
    
    return dict(revenue_by_year)


def extract_market_prices_and_availability(csv_dir: str) -> Dict[int, Dict[str, float]]:
    """
    Extrai preços e disponibilidade no mercado (consumidores vs portos).
    
    Returns:
        Dict[year, Dict com: consumer_purchases, consumer_avg_price, port_purchases, 
                             port_avg_price, domestic_share, export_share]
    """
    data_by_year: DefaultDict[int, Dict[str, float]] = defaultdict(lambda: {
        'consumer_purchases': 0.0,
        'consumer_money_out': 0.0,
        'port_purchases': 0.0,
        'port_money_out': 0.0
    })
    
    # Consumidores
    consumers_dir = Path(csv_dir) / "consumidores"
    if consumers_dir.exists():
        csv_files = glob.glob(str(consumers_dir / "*.csv"))
        for csv_file in csv_files:
            try:
                with open(csv_file, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        if not row or not row.get('Day'):
                            continue
                        
                        year_str = row.get('Year', '')
                        if not year_str or not is_valid_value(str(year_str)):
                            continue
                        
                        try:
                            year = int(float(year_str))
                        except (ValueError, TypeError):
                            continue
                        
                        qt_bought = row.get('QtBought', '0')
                        money_out = row.get('MoneyOut', '0')
                        
                        if is_valid_value(str(qt_bought)):
                            try:
                                data_by_year[year]['consumer_purchases'] += float(qt_bought)
                            except:
                                pass
                        
                        if is_valid_value(str(money_out)):
                            try:
                                data_by_year[year]['consumer_money_out'] += float(money_out)
                            except:
                                pass
            except Exception as e:
                print(f"ERRO processando consumidores: {e}")
    
    # Portos
    ports_dir = Path(csv_dir) / "portos"
    if ports_dir.exists():
        csv_files = glob.glob(str(ports_dir / "*.csv"))
        for csv_file in csv_files:
            try:
                with open(csv_file, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        if not row or not row.get('Day'):
                            continue
                        
                        year_str = row.get('Year', '')
                        if not year_str or not is_valid_value(str(year_str)):
                            continue
                        
                        try:
                            year = int(float(year_str))
                        except (ValueError, TypeError):
                            continue
                        
                        qt_bought = row.get('QtBought', '0')
                        money_out = row.get('MoneyOut', '0')
                        
                        if is_valid_value(str(qt_bought)):
                            try:
                                data_by_year[year]['port_purchases'] += float(qt_bought)
                            except:
                                pass
                        
                        if is_valid_value(str(money_out)):
                            try:
                                data_by_year[year]['port_money_out'] += float(money_out)
                            except:
                                pass
            except Exception as e:
                print(f"ERRO processando portos: {e}")
    
    # Calcular métricas finais
    result = {}
    for year, data in data_by_year.items():
        total_market = data['consumer_purchases'] + data['port_purchases']
        
        consumer_avg_price = 0.0
        if data['consumer_purchases'] > 0:
            consumer_avg_price = data['consumer_money_out'] / data['consumer_purchases']
        
        port_avg_price = 0.0
        if data['port_purchases'] > 0:
            port_avg_price = data['port_money_out'] / data['port_purchases']
        
        domestic_share = (data['consumer_purchases'] / total_market * 100) if total_market > 0 else 0.0
        export_share = (data['port_purchases'] / total_market * 100) if total_market > 0 else 0.0
        
        result[year] = {
            'consumer_purchases': data['consumer_purchases'],
            'consumer_avg_price': consumer_avg_price,
            'port_purchases': data['port_purchases'],
            'port_avg_price': port_avg_price,
            'domestic_share': domestic_share,
            'export_share': export_share,
            'price_premium_export': port_avg_price - consumer_avg_price  # Premium de exportação
        }
    
    return result


def extract_trader_performance(csv_dir: str) -> Dict[str, Dict[int, Dict[str, float]]]:
    """
    Extrai performance detalhada de cada trader por ano.
    
    Returns:
        Dict[trader_name, Dict[year, Dict com: money_out, money_in, profit, profit_percentage,
                                qt_bought, qt_sold, market_share_bought, market_share_sold]]
    """
    trader_data: Dict[str, DefaultDict[int, Dict[str, any]]] = {}
    traders_dir = Path(csv_dir) / "traders"
    
    if not traders_dir.exists():
        return {}
    
    csv_files = glob.glob(str(traders_dir / "*.csv"))
    
    # Calcular totais de mercado para market share
    total_bought_by_year: DefaultDict[int, float] = defaultdict(float)
    total_sold_by_year: DefaultDict[int, float] = defaultdict(float)
    
    # Primeira passada: calcular totais
    for csv_file in csv_files:
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                header = reader.fieldnames
                if not header:
                    continue
                
                qt_bought_cols = [col for col in header if col.endswith('QtBought')]
                qt_sold_cols = [col for col in header if col.endswith('QtSold')]
                
                for row in reader:
                    if not row or not row.get('Day'):
                        continue
                    
                    year_str = row.get('Year', '')
                    if not year_str or not is_valid_value(str(year_str)):
                        continue
                    
                    try:
                        year = int(float(year_str))
                    except (ValueError, TypeError):
                        continue
                    
                    for col in qt_bought_cols:
                        value = row.get(col, '0')
                        if is_valid_value(str(value)):
                            try:
                                total_bought_by_year[year] += float(value)
                            except:
                                pass
                    
                    for col in qt_sold_cols:
                        value = row.get(col, '0')
                        if is_valid_value(str(value)):
                            try:
                                total_sold_by_year[year] += float(value)
                            except:
                                pass
        except:
            pass
    
    # Segunda passada: extrair dados dos traders
    for csv_file in csv_files:
        trader_name = Path(csv_file).stem
        
        if trader_name not in trader_data:
            trader_data[trader_name] = defaultdict(lambda: {
                'money_out': 0.0,
                'money_in': 0.0,
                'qt_bought': 0.0,
                'qt_sold': 0.0
            })
        
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                header = reader.fieldnames
                if not header:
                    continue
                
                money_in_cols = [col for col in header if col.endswith('MoneyIn')]
                money_out_cols = [col for col in header if col.endswith('MoneyOut')]
                qt_bought_cols = [col for col in header if col.endswith('QtBought')]
                qt_sold_cols = [col for col in header if col.endswith('QtSold')]
                
                for row in reader:
                    if not row or not row.get('Day'):
                        continue
                    
                    year_str = row.get('Year', '')
                    if not year_str or not is_valid_value(str(year_str)):
                        continue
                    
                    try:
                        year = int(float(year_str))
                    except (ValueError, TypeError):
                        continue
                    
                    for col in money_in_cols:
                        value = row.get(col, '0')
                        if is_valid_value(str(value)):
                            try:
                                trader_data[trader_name][year]['money_in'] += float(value)
                            except:
                                pass
                    
                    for col in money_out_cols:
                        value = row.get(col, '0')
                        if is_valid_value(str(value)):
                            try:
                                trader_data[trader_name][year]['money_out'] += float(value)
                            except:
                                pass
                    
                    for col in qt_bought_cols:
                        value = row.get(col, '0')
                        if is_valid_value(str(value)):
                            try:
                                trader_data[trader_name][year]['qt_bought'] += float(value)
                            except:
                                pass
                    
                    for col in qt_sold_cols:
                        value = row.get(col, '0')
                        if is_valid_value(str(value)):
                            try:
                                trader_data[trader_name][year]['qt_sold'] += float(value)
                            except:
                                pass
        except Exception as e:
            print(f"ERRO processando {csv_file}: {e}")
            continue
    
    # Calcular métricas finais
    result = {}
    for trader_name, years_dict in trader_data.items():
        result[trader_name] = {}
        for year, data in years_dict.items():
            profit = data['money_in'] - data['money_out']
            profit_percentage = (profit / data['money_out'] * 100) if data['money_out'] > 0 else 0.0
            
            market_share_bought = (data['qt_bought'] / total_bought_by_year[year] * 100) if total_bought_by_year[year] > 0 else 0.0
            market_share_sold = (data['qt_sold'] / total_sold_by_year[year] * 100) if total_sold_by_year[year] > 0 else 0.0
            
            result[trader_name][year] = {
                'money_out': data['money_out'],
                'money_in': data['money_in'],
                'profit': profit,
                'profit_percentage': profit_percentage,
                'qt_bought': data['qt_bought'],
                'qt_sold': data['qt_sold'],
                'market_share_bought': market_share_bought,
                'market_share_sold': market_share_sold
            }
    
    return result


def extract_tax_revenue(csv_dir: str) -> Dict[int, float]:
    """Extrai receita de impostos por ano."""
    tax_by_year: DefaultDict[int, float] = defaultdict(float)
    governo_file = Path(csv_dir) / "governo.csv"
    
    if not governo_file.exists():
        return dict(tax_by_year)
    
    try:
        with open(governo_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if not row or not row.get('Day'):
                    continue
                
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
                    except:
                        pass
    except Exception as e:
        print(f"ERRO lendo {governo_file}: {e}")
    
    return dict(tax_by_year)


def write_main_impact_report(producer_revenue_1: Dict, producer_revenue_2: Dict,
                             market_data_1: Dict, market_data_2: Dict,
                             tax_revenue_1: Dict, tax_revenue_2: Dict,
                             trader_perf_2: Dict, intl_prices: Dict,
                             filename: str):
    """Escreve relatório principal de impacto."""
    
    all_years = set(producer_revenue_1.keys()) | set(producer_revenue_2.keys())
    sorted_years = sorted(all_years)
    
    # Verificar se trader_4 existe no cenário 2
    gov_trader_data = trader_perf_2.get('trader_4', {})
    
    header = [
        'Year',
        'AvgInternationalPrice',
        # Producer Revenue
        'S1_ProducerRevenue', 'S2_ProducerRevenue', 'Diff_ProducerRevenue', 'PctChange_ProducerRevenue',
        # Market Prices
        'S1_ConsumerPrice', 'S2_ConsumerPrice', 'Diff_ConsumerPrice',
        'S1_PortPrice', 'S2_PortPrice', 'Diff_PortPrice',
        'S1_ExportPremium', 'S2_ExportPremium', 'Diff_ExportPremium',
        # Market Availability
        'S1_ConsumerPurchases', 'S2_ConsumerPurchases', 'Diff_ConsumerPurchases', 'PctChange_ConsumerPurchases',
        'S1_PortPurchases', 'S2_PortPurchases', 'Diff_PortPurchases', 'PctChange_PortPurchases',
        'S1_DomesticShare', 'S2_DomesticShare', 'Diff_DomesticShare',
        # Tax Revenue
        'S1_TaxRevenue', 'S2_TaxRevenue', 'Diff_TaxRevenue', 'PctChange_TaxRevenue',
        # Government Trader (Scenario 2 only)
        'GovTrader_MoneyOut', 'GovTrader_MoneyIn', 'GovTrader_Profit', 'GovTrader_ProfitPct',
        'GovTrader_QtBought', 'GovTrader_QtSold', 'GovTrader_MarketShareBought', 'GovTrader_MarketShareSold'
    ]
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        
        for year in sorted_years:
            avg_intl_price = calculate_yearly_avg_international_price(year, intl_prices)
            
            prod_rev_1 = producer_revenue_1.get(year, 0.0)
            prod_rev_2 = producer_revenue_2.get(year, 0.0)
            diff_prod_rev = prod_rev_2 - prod_rev_1
            pct_prod_rev = (diff_prod_rev / prod_rev_1 * 100) if prod_rev_1 > 0 else 0.0
            
            mkt_1 = market_data_1.get(year, {})
            mkt_2 = market_data_2.get(year, {})
            
            # Prices
            cons_price_1 = mkt_1.get('consumer_avg_price', 0.0)
            cons_price_2 = mkt_2.get('consumer_avg_price', 0.0)
            port_price_1 = mkt_1.get('port_avg_price', 0.0)
            port_price_2 = mkt_2.get('port_avg_price', 0.0)
            
            export_premium_1 = mkt_1.get('price_premium_export', 0.0)
            export_premium_2 = mkt_2.get('price_premium_export', 0.0)
            
            # Availability
            cons_purch_1 = mkt_1.get('consumer_purchases', 0.0)
            cons_purch_2 = mkt_2.get('consumer_purchases', 0.0)
            port_purch_1 = mkt_1.get('port_purchases', 0.0)
            port_purch_2 = mkt_2.get('port_purchases', 0.0)
            
            diff_cons_purch = cons_purch_2 - cons_purch_1
            pct_cons_purch = (diff_cons_purch / cons_purch_1 * 100) if cons_purch_1 > 0 else 0.0
            diff_port_purch = port_purch_2 - port_purch_1
            pct_port_purch = (diff_port_purch / port_purch_1 * 100) if port_purch_1 > 0 else 0.0
            
            # Tax
            tax_1 = tax_revenue_1.get(year, 0.0)
            tax_2 = tax_revenue_2.get(year, 0.0)
            diff_tax = tax_2 - tax_1
            pct_tax = (diff_tax / tax_1 * 100) if tax_1 > 0 else 0.0
            
            # Government Trader
            gov_trader = gov_trader_data.get(year, {})
            
            row = [
                year,
                avg_intl_price,
                # Producer Revenue
                prod_rev_1, prod_rev_2, diff_prod_rev, pct_prod_rev,
                # Prices
                cons_price_1, cons_price_2, cons_price_2 - cons_price_1,
                port_price_1, port_price_2, port_price_2 - port_price_1,
                export_premium_1, export_premium_2, export_premium_2 - export_premium_1,
                # Availability
                cons_purch_1, cons_purch_2, diff_cons_purch, pct_cons_purch,
                port_purch_1, port_purch_2, diff_port_purch, pct_port_purch,
                mkt_1.get('domestic_share', 0.0), mkt_2.get('domestic_share', 0.0),
                mkt_2.get('domestic_share', 0.0) - mkt_1.get('domestic_share', 0.0),
                # Tax
                tax_1, tax_2, diff_tax, pct_tax,
                # Government Trader
                gov_trader.get('money_out', 0.0),
                gov_trader.get('money_in', 0.0),
                gov_trader.get('profit', 0.0),
                gov_trader.get('profit_percentage', 0.0),
                gov_trader.get('qt_bought', 0.0),
                gov_trader.get('qt_sold', 0.0),
                gov_trader.get('market_share_bought', 0.0),
                gov_trader.get('market_share_sold', 0.0)
            ]
            
            writer.writerow(row)
        
        # Linha de totais
        total_row = ['TOTAL']
        # Calcular totais agregados
        total_prod_rev_1 = sum(producer_revenue_1.values())
        total_prod_rev_2 = sum(producer_revenue_2.values())
        total_tax_1 = sum(tax_revenue_1.values())
        total_tax_2 = sum(tax_revenue_2.values())
        
        # Totais de mercado
        total_cons_purch_1 = sum(m.get('consumer_purchases', 0.0) for m in market_data_1.values())
        total_cons_purch_2 = sum(m.get('consumer_purchases', 0.0) for m in market_data_2.values())
        total_port_purch_1 = sum(m.get('port_purchases', 0.0) for m in market_data_1.values())
        total_port_purch_2 = sum(m.get('port_purchases', 0.0) for m in market_data_2.values())
        
        # Government trader totals
        gov_trader_total = {
            'money_out': sum(d.get('money_out', 0.0) for d in gov_trader_data.values()),
            'money_in': sum(d.get('money_in', 0.0) for d in gov_trader_data.values()),
            'qt_bought': sum(d.get('qt_bought', 0.0) for d in gov_trader_data.values()),
            'qt_sold': sum(d.get('qt_sold', 0.0) for d in gov_trader_data.values())
        }
        gov_trader_total['profit'] = gov_trader_total['money_in'] - gov_trader_total['money_out']
        gov_trader_total['profit_pct'] = (gov_trader_total['profit'] / gov_trader_total['money_out'] * 100) if gov_trader_total['money_out'] > 0 else 0.0
        
        total_row.extend([
            0.0,  # Avg intl price (N/A for total)
            total_prod_rev_1, total_prod_rev_2, total_prod_rev_2 - total_prod_rev_1,
            ((total_prod_rev_2 - total_prod_rev_1) / total_prod_rev_1 * 100) if total_prod_rev_1 > 0 else 0.0,
            # Prices (weighted averages would be better, but using placeholders)
            0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
            # Availability
            total_cons_purch_1, total_cons_purch_2, total_cons_purch_2 - total_cons_purch_1,
            ((total_cons_purch_2 - total_cons_purch_1) / total_cons_purch_1 * 100) if total_cons_purch_1 > 0 else 0.0,
            total_port_purch_1, total_port_purch_2, total_port_purch_2 - total_port_purch_1,
            ((total_port_purch_2 - total_port_purch_1) / total_port_purch_1 * 100) if total_port_purch_1 > 0 else 0.0,
            0.0, 0.0, 0.0,  # Domestic share (N/A for total)
            # Tax
            total_tax_1, total_tax_2, total_tax_2 - total_tax_1,
            ((total_tax_2 - total_tax_1) / total_tax_1 * 100) if total_tax_1 > 0 else 0.0,
            # Government Trader
            gov_trader_total['money_out'], gov_trader_total['money_in'],
            gov_trader_total['profit'], gov_trader_total['profit_pct'],
            gov_trader_total['qt_bought'], gov_trader_total['qt_sold'],
            0.0, 0.0  # Market share (N/A for total)
        ])
        
        writer.writerow(total_row)
    
    print(f"\nRelatório principal de impacto gerado: {filename}")


def write_trader_strategy_report(trader_perf_1: Dict, trader_perf_2: Dict, filename: str):
    """Escreve relatório comparando estratégias dos traders."""
    
    all_traders = set(trader_perf_1.keys()) | set(trader_perf_2.keys())
    # Remover trader_4 do cenário 1 (não existe lá)
    all_traders.discard('trader_4')
    
    all_years = set()
    for trader_data in [trader_perf_1, trader_perf_2]:
        for trader_name, years_dict in trader_data.items():
            all_years.update(years_dict.keys())
    
    sorted_traders = sorted(all_traders)
    sorted_years = sorted(all_years)
    
    header = ['Trader', 'Year']
    
    metrics = ['MoneyOut', 'MoneyIn', 'Profit', 'ProfitPercentage', 
               'QtBought', 'QtSold', 'MarketShareBought', 'MarketShareSold']
    
    for metric in metrics:
        header.extend([f'S1_{metric}', f'S2_{metric}', f'Diff_{metric}', f'PctChange_{metric}'])
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        
        for trader_name in sorted_traders:
            trader_years_1 = trader_perf_1.get(trader_name, {})
            trader_years_2 = trader_perf_2.get(trader_name, {})
            
            for year in sorted_years:
                t1 = trader_years_1.get(year, {})
                t2 = trader_years_2.get(year, {})
                
                row = [trader_name, year]
                
                for metric in metrics:
                    metric_key = metric.lower()
                    val1 = t1.get(metric_key, 0.0)
                    val2 = t2.get(metric_key, 0.0)
                    diff = val2 - val1
                    pct_change = (diff / val1 * 100) if val1 != 0 else 0.0
                    
                    row.extend([val1, val2, diff, pct_change])
                
                writer.writerow(row)
    
    print(f"\nRelatório de estratégias dos traders gerado: {filename}")


def write_price_availability_report(market_data_1: Dict, market_data_2: Dict,
                                     intl_prices: Dict, filename: str):
    """Escreve relatório focado em preços e disponibilidade."""
    
    all_years = set(market_data_1.keys()) | set(market_data_2.keys())
    sorted_years = sorted(all_years)
    
    header = [
        'Year',
        'AvgInternationalPrice',
        # Consumer Market
        'S1_ConsumerPrice', 'S2_ConsumerPrice', 'PriceChange_Consumer', 'PctChange_ConsumerPrice',
        'S1_ConsumerPurchases', 'S2_ConsumerPurchases', 'AvailabilityChange_Consumer', 'PctChange_ConsumerPurchases',
        # Export Market
        'S1_PortPrice', 'S2_PortPrice', 'PriceChange_Port', 'PctChange_PortPrice',
        'S1_PortPurchases', 'S2_PortPurchases', 'AvailabilityChange_Port', 'PctChange_PortPurchases',
        # Market Structure
        'S1_DomesticShare', 'S2_DomesticShare', 'Change_DomesticShare',
        'S1_ExportPremium', 'S2_ExportPremium', 'Change_ExportPremium',
        'PriceRatio_ConsumerToIntl_S1', 'PriceRatio_ConsumerToIntl_S2',
        'PriceRatio_PortToIntl_S1', 'PriceRatio_PortToIntl_S2'
    ]
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        
        for year in sorted_years:
            avg_intl_price = calculate_yearly_avg_international_price(year, intl_prices)
            
            mkt_1 = market_data_1.get(year, {})
            mkt_2 = market_data_2.get(year, {})
            
            cons_price_1 = mkt_1.get('consumer_avg_price', 0.0)
            cons_price_2 = mkt_2.get('consumer_avg_price', 0.0)
            port_price_1 = mkt_1.get('port_avg_price', 0.0)
            port_price_2 = mkt_2.get('port_avg_price', 0.0)
            
            cons_purch_1 = mkt_1.get('consumer_purchases', 0.0)
            cons_purch_2 = mkt_2.get('consumer_purchases', 0.0)
            port_purch_1 = mkt_1.get('port_purchases', 0.0)
            port_purch_2 = mkt_2.get('port_purchases', 0.0)
            
            row = [
                year,
                avg_intl_price,
                # Consumer
                cons_price_1, cons_price_2, cons_price_2 - cons_price_1,
                ((cons_price_2 - cons_price_1) / cons_price_1 * 100) if cons_price_1 > 0 else 0.0,
                cons_purch_1, cons_purch_2, cons_purch_2 - cons_purch_1,
                ((cons_purch_2 - cons_purch_1) / cons_purch_1 * 100) if cons_purch_1 > 0 else 0.0,
                # Port
                port_price_1, port_price_2, port_price_2 - port_price_1,
                ((port_price_2 - port_price_1) / port_price_1 * 100) if port_price_1 > 0 else 0.0,
                port_purch_1, port_purch_2, port_purch_2 - port_purch_1,
                ((port_purch_2 - port_purch_1) / port_purch_1 * 100) if port_purch_1 > 0 else 0.0,
                # Market Structure
                mkt_1.get('domestic_share', 0.0), mkt_2.get('domestic_share', 0.0),
                mkt_2.get('domestic_share', 0.0) - mkt_1.get('domestic_share', 0.0),
                mkt_1.get('price_premium_export', 0.0), mkt_2.get('price_premium_export', 0.0),
                mkt_2.get('price_premium_export', 0.0) - mkt_1.get('price_premium_export', 0.0),
                # Price ratios to international
                (cons_price_1 / avg_intl_price) if avg_intl_price > 0 else 0.0,
                (cons_price_2 / avg_intl_price) if avg_intl_price > 0 else 0.0,
                (port_price_1 / avg_intl_price) if avg_intl_price > 0 else 0.0,
                (port_price_2 / avg_intl_price) if avg_intl_price > 0 else 0.0
            ]
            
            writer.writerow(row)
    
    print(f"\nRelatório de preços e disponibilidade gerado: {filename}")


def main():
    """Função principal."""
    print("="*80)
    print("Análise de Impacto do Trader Governamental")
    print("Cenário 1: Sem trader governamental")
    print("Cenário 2: Com trader governamental (trader_4)")
    print("="*80)
    
    # Carregar preços internacionais
    print("\n[1/9] Carregando preços internacionais...")
    intl_prices = load_international_prices()
    print(f"  {len(intl_prices)} registros de preços carregados")
    
    # Cenário 1 (sem governo trader)
    print("\n[2/9] Extraindo receita dos produtores - Cenário 1...")
    producer_revenue_1 = extract_producer_revenue(CSV_OUTPUT_DIR_1)
    print(f"  {len(producer_revenue_1)} ano(s) processado(s)")
    
    print("\n[3/9] Extraindo dados de mercado - Cenário 1...")
    market_data_1 = extract_market_prices_and_availability(CSV_OUTPUT_DIR_1)
    print(f"  {len(market_data_1)} ano(s) processado(s)")
    
    print("\n[4/9] Extraindo performance dos traders - Cenário 1...")
    trader_perf_1 = extract_trader_performance(CSV_OUTPUT_DIR_1)
    print(f"  {len(trader_perf_1)} trader(s) encontrado(s): {', '.join(sorted(trader_perf_1.keys()))}")
    
    print("\n[5/9] Extraindo receita de impostos - Cenário 1...")
    tax_revenue_1 = extract_tax_revenue(CSV_OUTPUT_DIR_1)
    print(f"  {len(tax_revenue_1)} ano(s) processado(s)")
    
    # Cenário 2 (com governo trader)
    print("\n[6/9] Extraindo receita dos produtores - Cenário 2...")
    producer_revenue_2 = extract_producer_revenue(CSV_OUTPUT_DIR_2)
    print(f"  {len(producer_revenue_2)} ano(s) processado(s)")
    
    print("\n[7/9] Extraindo dados de mercado - Cenário 2...")
    market_data_2 = extract_market_prices_and_availability(CSV_OUTPUT_DIR_2)
    print(f"  {len(market_data_2)} ano(s) processado(s)")
    
    print("\n[8/9] Extraindo performance dos traders - Cenário 2...")
    trader_perf_2 = extract_trader_performance(CSV_OUTPUT_DIR_2)
    print(f"  {len(trader_perf_2)} trader(s) encontrado(s): {', '.join(sorted(trader_perf_2.keys()))}")
    if 'trader_4' in trader_perf_2:
        print("  ✓ Trader governamental (trader_4) encontrado!")
    
    print("\n[9/9] Extraindo receita de impostos - Cenário 2...")
    tax_revenue_2 = extract_tax_revenue(CSV_OUTPUT_DIR_2)
    print(f"  {len(tax_revenue_2)} ano(s) processado(s)")
    
    # Garantir que o diretório de relatórios existe
    Path(REPORTS_DIR).mkdir(parents=True, exist_ok=True)
    
    # Gerar relatórios
    print("\n" + "="*80)
    print("Gerando relatórios...")
    print("="*80)
    
    write_main_impact_report(
        producer_revenue_1, producer_revenue_2,
        market_data_1, market_data_2,
        tax_revenue_1, tax_revenue_2,
        trader_perf_2, intl_prices,
        MAIN_IMPACT_REPORT
    )
    
    write_trader_strategy_report(
        trader_perf_1, trader_perf_2,
        TRADER_STRATEGY_REPORT
    )
    
    write_price_availability_report(
        market_data_1, market_data_2,
        intl_prices,
        PRICE_AVAILABILITY_REPORT
    )
    
    print("\n" + "="*80)
    print("Análise concluída!")
    print("="*80)
    print(f"\nRelatórios gerados:")
    print(f"  1. {MAIN_IMPACT_REPORT} - Impacto geral do trader governamental")
    print(f"  2. {TRADER_STRATEGY_REPORT} - Comparação de estratégias dos traders")
    print(f"  3. {PRICE_AVAILABILITY_REPORT} - Análise de preços e disponibilidade")
    print("\nMétricas principais analisadas:")
    print("  • Receita dos produtores")
    print("  • Preços (consumidor vs exportação)")
    print("  • Disponibilidade (mercado doméstico vs exportação)")
    print("  • Performance dos traders (quais estratégias são punidas/recompensadas)")
    print("  • Receita de impostos")
    print("  • Lucro do trader governamental")
    print("  • Correlação com preços internacionais")
    print("="*80)
    
    return 0


if __name__ == "__main__":
    exit(main())