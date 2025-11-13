#!/usr/bin/env python3
"""
Script de Comparação de Relatórios

Compara dois relatórios CSV (report1.csv e report2.csv) para analisar o impacto
de adicionar um trader governamental. Foca em:
1. ROI (Return on Investment) e Lucro Líquido de cada trader
2. Receita de impostos (Tax Revenue)
3. Distribuição de vendas entre consumidores e portos
"""

import csv
from pathlib import Path
from typing import Dict, Optional


def read_report(filename: str) -> Optional[Dict[str, float]]:
    """
    Lê um arquivo de relatório CSV e extrai a linha TOTAL.
    
    Args:
        filename: Nome do arquivo CSV
        
    Returns:
        Dict com os valores da linha TOTAL ou None se não encontrado
    """
    filepath = Path(filename)
    
    if not filepath.exists():
        print(f"ERRO: Arquivo {filename} não encontrado")
        return None
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            header = reader.fieldnames
            
            if not header:
                print(f"ERRO: Arquivo {filename} está vazio ou sem cabeçalho")
                return None
            
            # Procurar linha TOTAL
            total_row = None
            for row in reader:
                if row.get('Year', '').strip().upper() == 'TOTAL':
                    total_row = row
                    break
            
            if not total_row:
                print(f"ERRO: Linha TOTAL não encontrada em {filename}")
                return None
            
            # Converter valores para float
            result = {}
            for key, value in total_row.items():
                try:
                    result[key] = float(value) if value else 0.0
                except (ValueError, TypeError):
                    result[key] = value  # Manter como string se não for numérico
            
            return result
            
    except Exception as e:
        print(f"ERRO: Não foi possível ler {filename}: {e}")
        return None


def compare_trader_roi(report1: Dict[str, float], report2: Dict[str, float], 
                        trader_names: list) -> None:
    """
    Compara o ROI e o lucro líquido de cada trader entre os dois relatórios.
    
    Args:
        report1: Dados do report1.csv
        report2: Dados do report2.csv
        trader_names: Lista de nomes dos traders (ex: ['trader_1', 'trader_2', 'trader_3', 'trader_4'])
    """
    print("\n" + "="*80)
    print("COMPARAÇÃO DE ROI E LUCRO LÍQUIDO POR TRADER")
    print("="*80)
    
    for trader_name in trader_names:
        roi_col = f'{trader_name}_ProfitPercentage'
        profit_col = f'{trader_name}_Profit'
        
        roi1 = report1.get(roi_col, 0.0)
        roi2 = report2.get(roi_col, 0.0)
        profit1 = report1.get(profit_col, 0.0)
        profit2 = report2.get(profit_col, 0.0)
        
        if roi1 == 0.0 and roi2 == 0.0 and profit1 == 0.0 and profit2 == 0.0:
            # Trader não ativo em nenhum relatório
            print(f"\n{trader_name}:")
            print(f"  Report 1: N/A (não ativo)")
            print(f"  Report 2: N/A (não ativo)")
            continue
        
        roi_difference = roi2 - roi1
        if roi1 != 0.0:
            roi_percent_change = (roi_difference / roi1) * 100
        else:
            roi_percent_change = float('inf') if roi2 > 0 else 0.0
        
        profit_difference = profit2 - profit1
        if profit1 != 0.0:
            profit_percent_change = (profit_difference / profit1) * 100
        else:
            profit_percent_change = float('inf') if profit2 > 0 else 0.0
        
        print(f"\n{trader_name}:")
        
        # ROI
        print(f"  ROI (Return on Investment):")
        print(f"    Report 1 (sem governo trader): {roi1:>8.2f}%")
        print(f"    Report 2 (com governo trader): {roi2:>8.2f}%")
        print(f"    Diferença:                     {roi_difference:>8.2f} pontos percentuais", end="")
        if roi1 != 0.0:
            change_indicator = "+" if roi_difference > 0 else "-" if roi_difference < 0 else "="
            print(f" ({change_indicator} {abs(roi_percent_change):.2f}%)")
        else:
            print()
        
        # Lucro Líquido
        print(f"  Lucro Líquido (Profit):")
        print(f"    Report 1 (sem governo trader): R$ {profit1:>15,.2f}")
        print(f"    Report 2 (com governo trader): R$ {profit2:>15,.2f}")
        print(f"    Diferença:                      R$ {profit_difference:>15,.2f}", end="")
        if profit1 != 0.0:
            change_indicator = "+" if profit_difference > 0 else "-" if profit_difference < 0 else "="
            print(f" ({change_indicator} {abs(profit_percent_change):.2f}%)")
        else:
            print()


def compare_tax_revenue(report1: Dict[str, float], report2: Dict[str, float]) -> None:
    """
    Compara a receita de impostos entre os dois relatórios.
    
    Args:
        report1: Dados do report1.csv
        report2: Dados do report2.csv
    """
    tax1 = report1.get('TotalTaxRevenue', 0.0)
    tax2 = report2.get('TotalTaxRevenue', 0.0)
    
    difference = tax2 - tax1
    if tax1 != 0.0:
        percent_change = (difference / tax1) * 100
    else:
        percent_change = float('inf') if tax2 > 0 else 0.0
    
    print("\n" + "="*80)
    print("COMPARAÇÃO DE RECEITA DE IMPOSTOS (TAX REVENUE)")
    print("="*80)
    print(f"  Report 1 (sem governo trader): R$ {tax1:>15,.2f}")
    print(f"  Report 2 (com governo trader): R$ {tax2:>15,.2f}")
    print(f"  Diferença:                      R$ {difference:>15,.2f}", end="")
    
    if tax1 != 0.0:
        change_indicator = "+" if difference > 0 else "-" if difference < 0 else "="
        print(f" ({change_indicator} {abs(percent_change):.2f}%)")
    else:
        print()


def compare_sales_distribution(report1: Dict[str, float], report2: Dict[str, float]) -> None:
    """
    Compara a distribuição de vendas entre consumidores e portos.
    
    Args:
        report1: Dados do report1.csv
        report2: Dados do report2.csv
    """
    # Report 1
    consumers1 = report1.get('TotalConsumerPurchases', 0.0)
    ports1 = report1.get('TotalPortPurchases', 0.0)
    total_sales1 = consumers1 + ports1
    
    if total_sales1 > 0:
        consumers_pct1 = (consumers1 / total_sales1) * 100
        ports_pct1 = (ports1 / total_sales1) * 100
    else:
        consumers_pct1 = 0.0
        ports_pct1 = 0.0
    
    # Report 2
    consumers2 = report2.get('TotalConsumerPurchases', 0.0)
    ports2 = report2.get('TotalPortPurchases', 0.0)
    total_sales2 = consumers2 + ports2
    
    if total_sales2 > 0:
        consumers_pct2 = (consumers2 / total_sales2) * 100
        ports_pct2 = (ports2 / total_sales2) * 100
    else:
        consumers_pct2 = 0.0
        ports_pct2 = 0.0
    
    # Diferenças
    consumers_diff = consumers2 - consumers1
    ports_diff = ports2 - ports1
    consumers_pct_diff = consumers_pct2 - consumers_pct1
    ports_pct_diff = ports_pct2 - ports_pct1
    
    print("\n" + "="*80)
    print("COMPARAÇÃO DE DISTRIBUIÇÃO DE VENDAS")
    print("="*80)
    
    print("\n  VENDAS PARA CONSUMIDORES (Mercado Interno):")
    print(f"    Report 1 (sem governo trader): {consumers1:>15,.2f} ({consumers_pct1:>5.2f}%)")
    print(f"    Report 2 (com governo trader): {consumers2:>15,.2f} ({consumers_pct2:>5.2f}%)")
    print(f"    Diferença:                      {consumers_diff:>15,.2f} ({consumers_pct_diff:>+6.2f} pontos percentuais)")
    
    print("\n  VENDAS PARA PORTOS (Exportação):")
    print(f"    Report 1 (sem governo trader): {ports1:>15,.2f} ({ports_pct1:>5.2f}%)")
    print(f"    Report 2 (com governo trader): {ports2:>15,.2f} ({ports_pct2:>5.2f}%)")
    print(f"    Diferença:                      {ports_diff:>15,.2f} ({ports_pct_diff:>+6.2f} pontos percentuais)")
    
    print("\n  TOTAL DE VENDAS:")
    print(f"    Report 1 (sem governo trader): {total_sales1:>15,.2f}")
    print(f"    Report 2 (com governo trader): {total_sales2:>15,.2f}")
    print(f"    Diferença:                      {total_sales2 - total_sales1:>15,.2f}")


def compare_average_prices(report1: Dict[str, float], report2: Dict[str, float]) -> None:
    """
    Compara os preços médios entre os dois relatórios.
    
    Args:
        report1: Dados do report1.csv
        report2: Dados do report2.csv
    """
    # Preço médio de venda dos produtores
    producer_price1 = report1.get('AvgProducerSalePrice', 0.0)
    producer_price2 = report2.get('AvgProducerSalePrice', 0.0)
    producer_diff = producer_price2 - producer_price1
    producer_pct_change = (producer_diff / producer_price1 * 100) if producer_price1 != 0.0 else (float('inf') if producer_price2 > 0 else 0.0)
    
    # Preço médio de compra dos portos
    port_price1 = report1.get('AvgPortPurchasePrice', 0.0)
    port_price2 = report2.get('AvgPortPurchasePrice', 0.0)
    port_diff = port_price2 - port_price1
    port_pct_change = (port_diff / port_price1 * 100) if port_price1 != 0.0 else (float('inf') if port_price2 > 0 else 0.0)
    
    # Preço médio de compra dos consumidores
    consumer_price1 = report1.get('AvgConsumerPurchasePrice', 0.0)
    consumer_price2 = report2.get('AvgConsumerPurchasePrice', 0.0)
    consumer_diff = consumer_price2 - consumer_price1
    consumer_pct_change = (consumer_diff / consumer_price1 * 100) if consumer_price1 != 0.0 else (float('inf') if consumer_price2 > 0 else 0.0)
    
    # Identificar traders (através das colunas _MoneyOut)
    trader_names = []
    for key in report1.keys():
        if key.endswith('_MoneyOut'):
            trader_name = key.replace('_MoneyOut', '')
            trader_names.append(trader_name)
    
    trader_names = sorted(set(trader_names))
    
    # Calcular total MoneyOut e MoneyIn dos traders para report1
    total_trader_money_out1 = 0.0
    total_trader_money_in1 = 0.0
    for trader_name in trader_names:
        total_trader_money_out1 += report1.get(f'{trader_name}_MoneyOut', 0.0)
        total_trader_money_in1 += report1.get(f'{trader_name}_MoneyIn', 0.0)
    
    # Calcular total MoneyOut e MoneyIn dos traders para report2
    total_trader_money_out2 = 0.0
    total_trader_money_in2 = 0.0
    for trader_name in trader_names:
        total_trader_money_out2 += report2.get(f'{trader_name}_MoneyOut', 0.0)
        total_trader_money_in2 += report2.get(f'{trader_name}_MoneyIn', 0.0)
    
    # Obter TotalProduction
    total_production1 = report1.get('TotalProduction', 0.0)
    total_production2 = report2.get('TotalProduction', 0.0)
    
    # Calcular preços médios dos traders
    # Preço médio de compra = total MoneyOut / total produção
    trader_buy_price1 = total_trader_money_out1 / total_production1 if total_production1 > 0 else 0.0
    trader_buy_price2 = total_trader_money_out2 / total_production2 if total_production2 > 0 else 0.0
    trader_buy_diff = trader_buy_price2 - trader_buy_price1
    trader_buy_pct_change = (trader_buy_diff / trader_buy_price1 * 100) if trader_buy_price1 != 0.0 else (float('inf') if trader_buy_price2 > 0 else 0.0)
    
    # Preço médio de venda = total MoneyIn / total produção
    trader_sell_price1 = total_trader_money_in1 / total_production1 if total_production1 > 0 else 0.0
    trader_sell_price2 = total_trader_money_in2 / total_production2 if total_production2 > 0 else 0.0
    trader_sell_diff = trader_sell_price2 - trader_sell_price1
    trader_sell_pct_change = (trader_sell_diff / trader_sell_price1 * 100) if trader_sell_price1 != 0.0 else (float('inf') if trader_sell_price2 > 0 else 0.0)
    
    print("\n" + "="*80)
    print("COMPARAÇÃO DE PREÇOS MÉDIOS")
    print("="*80)
    
    print("\n  PREÇO MÉDIO DE VENDA DOS PRODUTORES:")
    print(f"    Report 1 (sem governo trader): R$ {producer_price1:>15,.2f}")
    print(f"    Report 2 (com governo trader): R$ {producer_price2:>15,.2f}")
    print(f"    Diferença:                      R$ {producer_diff:>15,.2f}", end="")
    if producer_price1 != 0.0:
        change_indicator = "+" if producer_diff > 0 else "-" if producer_diff < 0 else "="
        print(f" ({change_indicator} {abs(producer_pct_change):.2f}%)")
    else:
        print()
    
    print("\n  PREÇO MÉDIO DE COMPRA DOS PORTOS:")
    print(f"    Report 1 (sem governo trader): R$ {port_price1:>15,.2f}")
    print(f"    Report 2 (com governo trader): R$ {port_price2:>15,.2f}")
    print(f"    Diferença:                      R$ {port_diff:>15,.2f}", end="")
    if port_price1 != 0.0:
        change_indicator = "+" if port_diff > 0 else "-" if port_diff < 0 else "="
        print(f" ({change_indicator} {abs(port_pct_change):.2f}%)")
    else:
        print()
    
    print("\n  PREÇO MÉDIO DE COMPRA DOS CONSUMIDORES:")
    print(f"    Report 1 (sem governo trader): R$ {consumer_price1:>15,.2f}")
    print(f"    Report 2 (com governo trader): R$ {consumer_price2:>15,.2f}")
    print(f"    Diferença:                      R$ {consumer_diff:>15,.2f}", end="")
    if consumer_price1 != 0.0:
        change_indicator = "+" if consumer_diff > 0 else "-" if consumer_diff < 0 else "="
        print(f" ({change_indicator} {abs(consumer_pct_change):.2f}%)")
    else:
        print()
    
    print("\n  PREÇO MÉDIO DE COMPRA DOS TRADERS (MoneyOut / TotalProduction):")
    print(f"    Report 1 (sem governo trader): R$ {trader_buy_price1:>15,.2f}")
    print(f"    Report 2 (com governo trader): R$ {trader_buy_price2:>15,.2f}")
    print(f"    Diferença:                      R$ {trader_buy_diff:>15,.2f}", end="")
    if trader_buy_price1 != 0.0:
        change_indicator = "+" if trader_buy_diff > 0 else "-" if trader_buy_diff < 0 else "="
        print(f" ({change_indicator} {abs(trader_buy_pct_change):.2f}%)")
    else:
        print()
    
    print("\n  PREÇO MÉDIO DE VENDA DOS TRADERS (MoneyIn / TotalProduction):")
    print(f"    Report 1 (sem governo trader): R$ {trader_sell_price1:>15,.2f}")
    print(f"    Report 2 (com governo trader): R$ {trader_sell_price2:>15,.2f}")
    print(f"    Diferença:                      R$ {trader_sell_diff:>15,.2f}", end="")
    if trader_sell_price1 != 0.0:
        change_indicator = "+" if trader_sell_diff > 0 else "-" if trader_sell_diff < 0 else "="
        print(f" ({change_indicator} {abs(trader_sell_pct_change):.2f}%)")
    else:
        print()


def analyze_government_revenue(report1: Dict[str, float], report2: Dict[str, float]) -> None:
    """
    Analisa a receita total do governo (impostos + lucro do trader governo) no report2.
    
    No report1, considera apenas impostos.
    No report2, considera impostos + lucro do trader_3 (assumido como trader governo).
    
    Args:
        report1: Dados do report1.csv
        report2: Dados do report2.csv
    """
    # Report 1: apenas impostos
    tax1 = report1.get('TotalTaxRevenue', 0.0)
    government_revenue1 = tax1
    
    # Report 2: impostos + lucro do trader_3 (trader governo)
    tax2 = report2.get('TotalTaxRevenue', 0.0)
    trader_3_profit = report2.get('trader_3_Profit', 0.0)
    government_revenue2 = tax2 + trader_3_profit
    
    difference = government_revenue2 - government_revenue1
    if government_revenue1 != 0.0:
        percent_change = (difference / government_revenue1) * 100
    else:
        percent_change = float('inf') if government_revenue2 > 0 else 0.0
    
    print("\n" + "="*80)
    print("ANÁLISE DE RECEITA TOTAL DO GOVERNO")
    print("="*80)
    
    print("\n  REPORT 1 (sem governo trader):")
    print(f"    Impostos arrecadados:              R$ {tax1:>15,.2f}")
    print(f"    Receita total do governo:         R$ {government_revenue1:>15,.2f}")
    
    print("\n  REPORT 2 (com governo trader):")
    print(f"    Impostos arrecadados:              R$ {tax2:>15,.2f}")
    print(f"    Lucro do trader governo (trader_3): R$ {trader_3_profit:>15,.2f}")
    print(f"    Receita total do governo:         R$ {government_revenue2:>15,.2f}")
    
    print("\n  COMPARAÇÃO:")
    print(f"    Diferença na receita total:       R$ {difference:>15,.2f}", end="")
    if government_revenue1 != 0.0:
        change_indicator = "+" if difference > 0 else "-" if difference < 0 else "="
        print(f" ({change_indicator} {abs(percent_change):.2f}%)")
    else:
        print()
    
    print(f"\n    Nota: A receita total do governo no Report 2 inclui tanto os")
    print(f"          impostos arrecadados quanto o lucro do trader governamental.")


def main():
    """Função principal."""
    print("Iniciando comparação de relatórios...")
    print("="*80)
    
    # Ler relatórios
    print("\nLendo report1.csv...")
    report1 = read_report("report1.csv")
    if not report1:
        return 1
    
    print("Lendo report2.csv...")
    report2 = read_report("report2.csv")
    if not report2:
        return 1
    
    # Identificar traders (assumindo formato trader_X)
    trader_names = []
    for key in report1.keys():
        if key.endswith('_ProfitPercentage'):
            trader_name = key.replace('_ProfitPercentage', '')
            trader_names.append(trader_name)
    
    trader_names = sorted(trader_names)
    
    if not trader_names:
        print("ERRO: Nenhum trader encontrado nos relatórios")
        return 1
    
    print(f"\nTraders identificados: {', '.join(trader_names)}")
    
    # Realizar comparações
    compare_trader_roi(report1, report2, trader_names)
    compare_tax_revenue(report1, report2)
    compare_sales_distribution(report1, report2)
    compare_average_prices(report1, report2)
    analyze_government_revenue(report1, report2)
    
    print("\n" + "="*80)
    print("Comparação concluída!")
    print("="*80)
    
    return 0


if __name__ == "__main__":
    exit(main())

