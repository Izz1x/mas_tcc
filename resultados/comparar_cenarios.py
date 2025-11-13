#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para comparar dois cenários de simulação de mercado de milho.
Agrega métricas de mercado e métricas totais por trader.
Gera 3 relatórios separados por cenário: produtores, traders, consumidores/portos/governo.
"""

import pandas as pd
import numpy as np
import glob
import os
from pathlib import Path

# Obter o diretório do script para resolver caminhos relativos corretamente
SCRIPT_DIR = Path(__file__).parent.resolve()
BASE_DIR = SCRIPT_DIR.parent  # Diretório pai (raiz do projeto)

# --- CONFIGURAÇÃO ---
# Lista dos arquivos dos traders privados
TRADER_FILES_PRIVADOS = ['trader_1.csv', 'trader_2.csv', 'trader_3.csv']

# Arquivo do trader governamental
TRADER_FILE_GOVERNO = 'trader_4.csv'

PASTA_CENARIO_1 = str(BASE_DIR / 'csv_output1')
PASTA_CENARIO_2 = str(BASE_DIR / 'csv_output2')
# --- FIM DA CONFIGURAÇÃO ---


def agregar_consumidores(pasta_path):
    """
    Agrega todos os arquivos de consumidores por Day e Year.
    
    Returns:
        DataFrame com colunas: Day, Year, QtBought, MoneyOut
    """
    consumidores_dir = Path(pasta_path) / "consumidores"
    
    if not consumidores_dir.exists():
        print(f"Aviso: Diretório {consumidores_dir} não encontrado. Retornando DataFrame vazio.")
        return pd.DataFrame(columns=['Day', 'Year', 'QtBought', 'MoneyOut'])
    
    csv_files = glob.glob(str(consumidores_dir / "*.csv"))
    
    if not csv_files:
        print(f"Aviso: Nenhum arquivo CSV encontrado em {consumidores_dir}. Retornando DataFrame vazio.")
        return pd.DataFrame(columns=['Day', 'Year', 'QtBought', 'MoneyOut'])
    
    dfs = []
    for csv_file in csv_files:
        try:
            df = pd.read_csv(csv_file)
            if 'Day' in df.columns and 'Year' in df.columns:
                dfs.append(df[['Day', 'Year', 'QtBought', 'MoneyOut']])
        except Exception as e:
            print(f"Erro ao ler {csv_file}: {e}")
            continue
    
    if not dfs:
        return pd.DataFrame(columns=['Day', 'Year', 'QtBought', 'MoneyOut'])
    
    # Concatenar e agrupar por Day e Year
    df_combined = pd.concat(dfs, ignore_index=True)
    
    # Preservar ordem original: adicionar índice de ordem
    df_combined['_ordem_original'] = range(len(df_combined))
    
    # Agrupar por Day e Year (isso pode reordenar)
    df_agg = df_combined.groupby(['Day', 'Year'], as_index=False, sort=False).agg({
        'QtBought': 'sum',
        'MoneyOut': 'sum',
        '_ordem_original': 'min'  # Pegar a primeira ocorrência para manter ordem
    })
    
    # Restaurar ordem original baseada na primeira ocorrência de cada grupo
    df_agg = df_agg.sort_values('_ordem_original').drop(columns=['_ordem_original'])
    df_agg = df_agg.reset_index(drop=True)
    
    return df_agg


def agregar_portos(pasta_path):
    """
    Agrega todos os arquivos de portos por Day e Year.
    
    Returns:
        DataFrame com colunas: Day, Year, QtBought, MoneyOut
    """
    portos_dir = Path(pasta_path) / "portos"
    
    if not portos_dir.exists():
        print(f"Aviso: Diretório {portos_dir} não encontrado. Retornando DataFrame vazio.")
        return pd.DataFrame(columns=['Day', 'Year', 'QtBought', 'MoneyOut'])
    
    csv_files = glob.glob(str(portos_dir / "*.csv"))
    
    if not csv_files:
        print(f"Aviso: Nenhum arquivo CSV encontrado em {portos_dir}. Retornando DataFrame vazio.")
        return pd.DataFrame(columns=['Day', 'Year', 'QtBought', 'MoneyOut'])
    
    dfs = []
    for csv_file in csv_files:
        try:
            df = pd.read_csv(csv_file)
            if 'Day' in df.columns and 'Year' in df.columns:
                dfs.append(df[['Day', 'Year', 'QtBought', 'MoneyOut']])
        except Exception as e:
            print(f"Erro ao ler {csv_file}: {e}")
            continue
    
    if not dfs:
        return pd.DataFrame(columns=['Day', 'Year', 'QtBought', 'MoneyOut'])
    
    # Concatenar e agrupar por Day e Year
    df_combined = pd.concat(dfs, ignore_index=True)
    
    # Preservar ordem original: adicionar índice de ordem
    df_combined['_ordem_original'] = range(len(df_combined))
    
    # Agrupar por Day e Year (isso pode reordenar)
    df_agg = df_combined.groupby(['Day', 'Year'], as_index=False, sort=False).agg({
        'QtBought': 'sum',
        'MoneyOut': 'sum',
        '_ordem_original': 'min'  # Pegar a primeira ocorrência para manter ordem
    })
    
    # Restaurar ordem original baseada na primeira ocorrência de cada grupo
    df_agg = df_agg.sort_values('_ordem_original').drop(columns=['_ordem_original'])
    df_agg = df_agg.reset_index(drop=True)
    
    return df_agg


def agregar_produtores(pasta_path):
    """
    Agrega todos os arquivos de produtores por Day e Year.
    
    Returns:
        DataFrame com colunas: Day, Year, Stock, QtProduced, QtSold, MoneyIn
    """
    produtores_dir = Path(pasta_path) / "produtores"
    
    if not produtores_dir.exists():
        print(f"Aviso: Diretório {produtores_dir} não encontrado. Retornando DataFrame vazio.")
        return pd.DataFrame(columns=['Day', 'Year', 'Stock', 'QtProduced', 'QtSold', 'MoneyIn'])
    
    csv_files = glob.glob(str(produtores_dir / "produtor_*.csv"))
    
    if not csv_files:
        print(f"Aviso: Nenhum arquivo produtor_*.csv encontrado em {produtores_dir}. Retornando DataFrame vazio.")
        return pd.DataFrame(columns=['Day', 'Year', 'Stock', 'QtProduced', 'QtSold', 'MoneyIn'])
    
    dfs = []
    for csv_file in csv_files:
        try:
            df = pd.read_csv(csv_file)
            if 'Day' in df.columns and 'Year' in df.columns:
                required_cols = ['Day', 'Year', 'Stock', 'QtProduced', 'QtSold', 'MoneyIn']
                if all(col in df.columns for col in required_cols):
                    dfs.append(df[required_cols])
        except Exception as e:
            print(f"Erro ao ler {csv_file}: {e}")
            continue
    
    if not dfs:
        return pd.DataFrame(columns=['Day', 'Year', 'Stock', 'QtProduced', 'QtSold', 'MoneyIn'])
    
    # Concatenar e agrupar por Day e Year
    df_combined = pd.concat(dfs, ignore_index=True)
    
    # Preservar ordem original: adicionar índice de ordem
    df_combined['_ordem_original'] = range(len(df_combined))
    
    # Agrupar por Day e Year (isso pode reordenar)
    df_agg = df_combined.groupby(['Day', 'Year'], as_index=False, sort=False).agg({
        'Stock': 'sum',
        'QtProduced': 'sum',
        'QtSold': 'sum',
        'MoneyIn': 'sum',
        '_ordem_original': 'min'  # Pegar a primeira ocorrência para manter ordem
    })
    
    # Restaurar ordem original baseada na primeira ocorrência de cada grupo
    df_agg = df_agg.sort_values('_ordem_original').drop(columns=['_ordem_original'])
    df_agg = df_agg.reset_index(drop=True)
    
    return df_agg


def carregar_dados_governo(pasta_path):
    """
    Carrega os dados do governo (impostos) do arquivo governo.csv.
    
    Args:
        pasta_path: Caminho da pasta do cenário
    
    Returns:
        DataFrame com colunas: Day, Year, TaxRevenue
    """
    governo_file = Path(pasta_path) / "governo.csv"
    
    if not governo_file.exists():
        print(f"Aviso: Arquivo {governo_file} não encontrado. Retornando DataFrame vazio.")
        return pd.DataFrame(columns=['Day', 'Year', 'TaxRevenue'])
    
    try:
        df_governo = pd.read_csv(governo_file)
        
        # Verificar se tem as colunas necessárias
        if 'Day' not in df_governo.columns or 'Year' not in df_governo.columns:
            print(f"Erro: Arquivo {governo_file} não tem colunas Day e Year.")
            return pd.DataFrame(columns=['Day', 'Year', 'TaxRevenue'])
        
        # Verificar se tem TaxRevenue
        if 'TaxRevenue' not in df_governo.columns:
            print(f"Aviso: Arquivo {governo_file} não tem coluna TaxRevenue. Retornando DataFrame vazio.")
            return pd.DataFrame(columns=['Day', 'Year', 'TaxRevenue'])
        
        # Garantir que Day e Year sejam inteiros
        df_governo['Day'] = df_governo['Day'].astype(int)
        df_governo['Year'] = df_governo['Year'].astype(int)
        
        return df_governo[['Day', 'Year', 'TaxRevenue']]
        
    except Exception as e:
        print(f"Erro ao carregar dados do governo de {governo_file}: {e}")
        return pd.DataFrame(columns=['Day', 'Year', 'TaxRevenue'])


def carregar_precos_internacionais():
    """
    Carrega os preços internacionais de benchmark do arquivo CSV.
    
    Returns:
        DataFrame com colunas: Day, Year, Preco_Internacional
    """
    precos_file = BASE_DIR / 'csv' / 'international_prices.csv'
    
    if not precos_file.exists():
        print(f"Aviso: Arquivo {precos_file} não encontrado. Retornando DataFrame vazio.")
        return pd.DataFrame(columns=['Day', 'Year', 'Preco_Internacional'])
    
    try:
        df_precos = pd.read_csv(precos_file)
        
        # Normalizar nomes das colunas (day -> Day, year -> Year)
        if 'day' in df_precos.columns:
            df_precos = df_precos.rename(columns={'day': 'Day'})
        if 'year' in df_precos.columns:
            df_precos = df_precos.rename(columns={'year': 'Year'})
        if 'price' in df_precos.columns:
            df_precos = df_precos.rename(columns={'price': 'Preco_Internacional'})
        
        # Garantir que Day e Year sejam inteiros
        if 'Day' in df_precos.columns and 'Year' in df_precos.columns:
            df_precos['Day'] = df_precos['Day'].astype(int)
            df_precos['Year'] = df_precos['Year'].astype(int)
            return df_precos[['Day', 'Year', 'Preco_Internacional']]
        else:
            print(f"Erro: Arquivo {precos_file} não tem as colunas esperadas (day/year/price).")
            return pd.DataFrame(columns=['Day', 'Year', 'Preco_Internacional'])
            
    except Exception as e:
        print(f"Erro ao carregar preços internacionais de {precos_file}: {e}")
        return pd.DataFrame(columns=['Day', 'Year', 'Preco_Internacional'])


def criar_dataframe_base(df_consumidores, df_portos, df_produtores, cenario_nome):
    """
    Cria DataFrame base com Day, Year, datetime, Cenario e Preco_Internacional.
    
    Returns:
        DataFrame base com colunas: Day, Year, datetime, Cenario, Preco_Internacional
    """
    # Determinar qual DataFrame usar como base
    if not df_consumidores.empty:
        df_base = df_consumidores[['Day', 'Year']].copy()
    elif not df_portos.empty:
        df_base = df_portos[['Day', 'Year']].copy()
    elif not df_produtores.empty:
        df_base = df_produtores[['Day', 'Year']].copy()
    else:
        print(f"  Erro: Nenhum dado encontrado para criar DataFrame base.")
        return pd.DataFrame()
    
    # Adicionar coluna Cenario
    df_base['Cenario'] = cenario_nome
    
    # Adicionar coluna datetime a partir de Year e Day (dia juliano)
    df_base['datetime_temp'] = pd.to_datetime(
        df_base['Year'].astype(str) + '-' + df_base['Day'].astype(str), 
        format='%Y-%j', 
        errors='coerce'
    )
    
    # Remover linhas que falharam na conversão (ex: dia 366 em ano não bissexto)
    linhas_antes = len(df_base)
    df_base = df_base.dropna(subset=['datetime_temp'])
    linhas_removidas = linhas_antes - len(df_base)
    if linhas_removidas > 0:
        print(f"  Aviso: {linhas_removidas} linhas removidas devido a datas inválidas (ex: dia 366 em ano não bissexto)")
    
    # Formatar como string no formato DD-MM-YYYY para manter ordem na planilha
    df_base['datetime'] = df_base['datetime_temp'].dt.strftime('%d-%m-%Y')
    df_base = df_base.drop(columns=['datetime_temp'])
    
    # Carregar preços internacionais
    df_precos_internacionais = carregar_precos_internacionais()
    if not df_precos_internacionais.empty:
        df_base = df_base.merge(df_precos_internacionais, on=['Day', 'Year'], how='left')
        df_base['Preco_Internacional'] = df_base['Preco_Internacional'].fillna(0)
    else:
        df_base['Preco_Internacional'] = 0
    
    # Reordenar colunas: Day, Year, datetime, Cenario, Preco_Internacional
    colunas = df_base.columns.tolist()
    colunas.remove('Day')
    colunas.remove('Year')
    colunas.remove('datetime')
    colunas.remove('Cenario')
    colunas.remove('Preco_Internacional')
    colunas = ['Day', 'Year', 'datetime', 'Cenario', 'Preco_Internacional'] + colunas
    df_base = df_base[colunas]
    
    return df_base


def gerar_relatorio_produtores(df_base, df_produtores):
    """
    Gera relatório de produtores.
    
    Returns:
        DataFrame com colunas: Day, Year, datetime, Cenario, Preco_Internacional,
        Volume_Total_Produzido, Volume_Total_Vendido, Dinheiro_Total_Recebido, Preco_Medio_Recebido
    """
    df_relatorio = df_base[['Day', 'Year', 'datetime', 'Cenario', 'Preco_Internacional']].copy()
    
    if not df_produtores.empty:
        # Fazer merge com dados de produtores
        df_relatorio = df_relatorio.merge(
            df_produtores[['Day', 'Year', 'QtProduced', 'QtSold', 'MoneyIn']], 
            on=['Day', 'Year'], 
            how='left'
        )
        
        # Renomear colunas
        df_relatorio = df_relatorio.rename(columns={
            'QtProduced': 'Volume_Total_Produzido',
            'QtSold': 'Volume_Total_Vendido',
            'MoneyIn': 'Dinheiro_Total_Recebido'
        })
        
        # Calcular preço médio recebido
        df_relatorio['Preco_Medio_Recebido'] = np.where(
            df_relatorio['Volume_Total_Vendido'] > 0,
            df_relatorio['Dinheiro_Total_Recebido'] / df_relatorio['Volume_Total_Vendido'],
            0
        )
    else:
        df_relatorio['Volume_Total_Produzido'] = 0
        df_relatorio['Volume_Total_Vendido'] = 0
        df_relatorio['Dinheiro_Total_Recebido'] = 0
        df_relatorio['Preco_Medio_Recebido'] = 0
    
    # Preencher NaN com 0
    df_relatorio = df_relatorio.fillna(0)
    
    # Substituir np.inf e -np.inf por 0
    df_relatorio = df_relatorio.replace([np.inf, -np.inf], 0)
    
    return df_relatorio


def processar_trader_para_relatorio(pasta_path, nome_arquivo, df_base):
    """
    Processa um arquivo de trader e retorna DataFrame com métricas para o relatório de traders.
    
    Returns:
        DataFrame com colunas: Day, Year, e métricas do trader renomeadas
    """
    traders_dir = Path(pasta_path) / "traders"
    arquivo_path = traders_dir / nome_arquivo
    
    # Extrair nome do trader (ex: 'trader_1' de 'trader_1.csv')
    nome_trader = nome_arquivo.split('.')[0]
    
    # Criar DataFrame base com Day e Year
    df_trader_metrics = df_base[['Day', 'Year']].copy()
    
    # Verificar se o arquivo existe
    if not arquivo_path.exists():
        print(f"    Aviso: Arquivo {arquivo_path} não encontrado. Preenchendo métricas com 0.")
        # Adicionar todas as colunas do trader preenchidas com 0
        df_trader_metrics[f'Volume_Total_Adquirido_{nome_trader}'] = 0
        df_trader_metrics[f'Total_Preco_Pago_{nome_trader}'] = 0
        df_trader_metrics[f'Volume_Total_Vendido_{nome_trader}'] = 0
        df_trader_metrics[f'Total_Dinheiro_Recebido_{nome_trader}'] = 0
        df_trader_metrics[f'Estoque_Total_{nome_trader}'] = 0
        df_trader_metrics[f'Preco_Medio_Compra_{nome_trader}'] = 0
        df_trader_metrics[f'Preco_Medio_Venda_{nome_trader}'] = 0
        df_trader_metrics[f'Lucro_Liquido_{nome_trader}'] = 0
        df_trader_metrics[f'ROI_{nome_trader}'] = 0
        return df_trader_metrics
    
    try:
        # Carregar CSV do trader
        df_trader = pd.read_csv(arquivo_path)
        
        # Verificar se tem colunas Day e Year
        if 'Day' not in df_trader.columns or 'Year' not in df_trader.columns:
            print(f"    Erro: Arquivo {arquivo_path} não tem colunas Day e Year.")
            df_trader_metrics[f'Volume_Total_Adquirido_{nome_trader}'] = 0
            df_trader_metrics[f'Total_Preco_Pago_{nome_trader}'] = 0
            df_trader_metrics[f'Volume_Total_Vendido_{nome_trader}'] = 0
            df_trader_metrics[f'Total_Dinheiro_Recebido_{nome_trader}'] = 0
            df_trader_metrics[f'Estoque_Total_{nome_trader}'] = 0
            df_trader_metrics[f'Preco_Medio_Compra_{nome_trader}'] = 0
            df_trader_metrics[f'Preco_Medio_Venda_{nome_trader}'] = 0
            df_trader_metrics[f'Lucro_Liquido_{nome_trader}'] = 0
            df_trader_metrics[f'ROI_{nome_trader}'] = 0
            return df_trader_metrics
        
        # Agregar colunas por padrão
        df_trader['Volume_Total_Adquirido'] = df_trader.filter(like='QtBought').sum(axis=1)
        df_trader['Total_Preco_Pago'] = df_trader.filter(like='MoneyOut').sum(axis=1)
        df_trader['Volume_Total_Vendido'] = df_trader.filter(like='QtSold').sum(axis=1)
        df_trader['Total_Dinheiro_Recebido'] = df_trader.filter(like='MoneyIn').sum(axis=1)
        df_trader['Estoque_Total'] = df_trader.filter(like='Stock').sum(axis=1)
        
        # Calcular métricas derivadas (com proteção divisão por zero)
        df_trader['Preco_Medio_Compra'] = np.where(
            df_trader['Volume_Total_Adquirido'] > 0,
            df_trader['Total_Preco_Pago'] / df_trader['Volume_Total_Adquirido'],
            0
        )
        df_trader['Preco_Medio_Venda'] = np.where(
            df_trader['Volume_Total_Vendido'] > 0,
            df_trader['Total_Dinheiro_Recebido'] / df_trader['Volume_Total_Vendido'],
            0
        )
        df_trader['Lucro_Liquido'] = df_trader['Total_Dinheiro_Recebido'] - df_trader['Total_Preco_Pago']
        
        # Calcular ROI (Lucro_Liquido / Total_Preco_Pago * 100)
        df_trader['ROI'] = np.where(
            df_trader['Total_Preco_Pago'] > 0,
            (df_trader['Lucro_Liquido'] / df_trader['Total_Preco_Pago']) * 100,
            0
        )
        
        # Criar DataFrame com Day, Year e métricas do trader
        df_trader_metrics_temp = df_trader[['Day', 'Year', 'Volume_Total_Adquirido', 
                                            'Total_Preco_Pago', 'Volume_Total_Vendido',
                                            'Total_Dinheiro_Recebido', 'Estoque_Total',
                                            'Preco_Medio_Compra', 'Preco_Medio_Venda',
                                            'Lucro_Liquido', 'ROI']].copy()
        
        # Renomear colunas com prefixo do trader
        df_trader_metrics_temp = df_trader_metrics_temp.rename(columns={
            'Volume_Total_Adquirido': f'Volume_Total_Adquirido_{nome_trader}',
            'Total_Preco_Pago': f'Total_Preco_Pago_{nome_trader}',
            'Volume_Total_Vendido': f'Volume_Total_Vendido_{nome_trader}',
            'Total_Dinheiro_Recebido': f'Total_Dinheiro_Recebido_{nome_trader}',
            'Estoque_Total': f'Estoque_Total_{nome_trader}',
            'Preco_Medio_Compra': f'Preco_Medio_Compra_{nome_trader}',
            'Preco_Medio_Venda': f'Preco_Medio_Venda_{nome_trader}',
            'Lucro_Liquido': f'Lucro_Liquido_{nome_trader}',
            'ROI': f'ROI_{nome_trader}'
        })
        
        # Fazer merge com df_base usando Day e Year
        df_trader_metrics = df_trader_metrics.merge(df_trader_metrics_temp, on=['Day', 'Year'], how='left')
        
        # Preencher NaN com 0
        colunas_trader = [col for col in df_trader_metrics.columns if nome_trader in col]
        df_trader_metrics[colunas_trader] = df_trader_metrics[colunas_trader].fillna(0)
        
    except Exception as e:
        print(f"    Erro ao processar trader {arquivo_path}: {e}")
        # Preencher com 0 em caso de erro
        df_trader_metrics[f'Volume_Total_Adquirido_{nome_trader}'] = 0
        df_trader_metrics[f'Total_Preco_Pago_{nome_trader}'] = 0
        df_trader_metrics[f'Volume_Total_Vendido_{nome_trader}'] = 0
        df_trader_metrics[f'Total_Dinheiro_Recebido_{nome_trader}'] = 0
        df_trader_metrics[f'Estoque_Total_{nome_trader}'] = 0
        df_trader_metrics[f'Preco_Medio_Compra_{nome_trader}'] = 0
        df_trader_metrics[f'Preco_Medio_Venda_{nome_trader}'] = 0
        df_trader_metrics[f'Lucro_Liquido_{nome_trader}'] = 0
        df_trader_metrics[f'ROI_{nome_trader}'] = 0
    
    return df_trader_metrics


def gerar_relatorio_traders(df_base, pasta_path, todos_os_arquivos_traders):
    """
    Gera relatório de traders.
    
    Returns:
        DataFrame com colunas: Day, Year, datetime, Cenario, Preco_Internacional,
        e métricas de cada trader
    """
    df_relatorio = df_base[['Day', 'Year', 'datetime', 'Cenario', 'Preco_Internacional']].copy()
    
    print("  Processando traders...")
    for nome_arquivo in todos_os_arquivos_traders:
        print(f"    Processando {nome_arquivo}...")
        df_trader_metrics = processar_trader_para_relatorio(pasta_path, nome_arquivo, df_base)
        
        # Fazer merge com df_relatorio
        colunas_trader = [col for col in df_trader_metrics.columns if col not in ['Day', 'Year']]
        df_relatorio = df_relatorio.merge(df_trader_metrics[['Day', 'Year'] + colunas_trader], 
                                         on=['Day', 'Year'], how='left')
        
        # Preencher NaN com 0
        df_relatorio[colunas_trader] = df_relatorio[colunas_trader].fillna(0)
    
    # Substituir np.inf e -np.inf por 0
    df_relatorio = df_relatorio.replace([np.inf, -np.inf], 0)
    df_relatorio = df_relatorio.fillna(0)
    
    return df_relatorio


def gerar_relatorio_consumidores_portos_governo(df_base, df_consumidores, df_portos, pasta_path):
    """
    Gera relatório de consumidores, portos e governo.
    
    Returns:
        DataFrame com colunas: Day, Year, datetime, Cenario, Preco_Internacional,
        métricas de consumidores, portos e governo
    """
    df_relatorio = df_base[['Day', 'Year', 'datetime', 'Cenario', 'Preco_Internacional']].copy()
    
    # Consumidores
    if not df_consumidores.empty:
        df_relatorio['Volume_Total_Consumido'] = df_consumidores['QtBought']
        df_relatorio['Valor_Total_Pago_Consumidores'] = df_consumidores['MoneyOut']
        df_relatorio['Preco_Medio_Consumidor'] = np.where(
            df_consumidores['QtBought'] > 0,
            df_consumidores['MoneyOut'] / df_consumidores['QtBought'],
            0
        )
    else:
        df_relatorio['Volume_Total_Consumido'] = 0
        df_relatorio['Valor_Total_Pago_Consumidores'] = 0
        df_relatorio['Preco_Medio_Consumidor'] = 0
    
    # Portos
    if not df_portos.empty:
        df_relatorio['Volume_Total_Exportado'] = df_portos['QtBought']
        df_relatorio['Valor_Total_Pago_Portos'] = df_portos['MoneyOut']
        df_relatorio['Preco_Medio_Exportacao'] = np.where(
            df_portos['QtBought'] > 0,
            df_portos['MoneyOut'] / df_portos['QtBought'],
            0
        )
    else:
        df_relatorio['Volume_Total_Exportado'] = 0
        df_relatorio['Valor_Total_Pago_Portos'] = 0
        df_relatorio['Preco_Medio_Exportacao'] = 0
    
    # Governo
    df_governo = carregar_dados_governo(pasta_path)
    if not df_governo.empty:
        df_relatorio = df_relatorio.merge(df_governo[['Day', 'Year', 'TaxRevenue']], 
                                         on=['Day', 'Year'], how='left')
        df_relatorio['TaxRevenue'] = df_relatorio['TaxRevenue'].fillna(0)
    else:
        df_relatorio['TaxRevenue'] = 0
    
    # Substituir np.inf e -np.inf por 0
    df_relatorio = df_relatorio.replace([np.inf, -np.inf], 0)
    df_relatorio = df_relatorio.fillna(0)
    
    return df_relatorio


def processar_cenario(pasta_path, cenario_nome, todos_os_arquivos_traders):
    """
    Processa um cenário completo e retorna 3 DataFrames: produtores, traders, consumidores/portos/governo.
    
    Returns:
        Tupla com (df_produtores, df_traders, df_consumidores_portos_governo)
    """
    print(f"\nProcessando {cenario_nome}...")
    
    # Agregar dados
    print("  Agregando consumidores...")
    df_consumidores = agregar_consumidores(pasta_path)
    
    print("  Agregando portos...")
    df_portos = agregar_portos(pasta_path)
    
    print("  Agregando produtores...")
    df_produtores = agregar_produtores(pasta_path)
    
    # Criar DataFrame base
    print("  Criando DataFrame base...")
    df_base = criar_dataframe_base(df_consumidores, df_portos, df_produtores, cenario_nome)
    
    if df_base.empty:
        print(f"  Erro: Não foi possível criar DataFrame base.")
        return (pd.DataFrame(), pd.DataFrame(), pd.DataFrame())
    
    # Gerar relatórios
    print("  Gerando relatório de produtores...")
    df_relatorio_produtores = gerar_relatorio_produtores(df_base, df_produtores)
    
    print("  Gerando relatório de traders...")
    df_relatorio_traders = gerar_relatorio_traders(df_base, pasta_path, todos_os_arquivos_traders)
    
    print("  Gerando relatório de consumidores/portos/governo...")
    df_relatorio_consumidores_portos_governo = gerar_relatorio_consumidores_portos_governo(
        df_base, df_consumidores, df_portos, pasta_path
    )
    
    print(f"  {cenario_nome} processado com sucesso.")
    print(f"    Produtores: {len(df_relatorio_produtores)} linhas")
    print(f"    Traders: {len(df_relatorio_traders)} linhas")
    print(f"    Consumidores/Portos/Governo: {len(df_relatorio_consumidores_portos_governo)} linhas")
    
    return (df_relatorio_produtores, df_relatorio_traders, df_relatorio_consumidores_portos_governo)


def main():
    """
    Função principal que orquestra o processamento dos dois cenários.
    """
    print("=" * 60)
    print("Script de Comparação de Cenários - Mercado de Milho")
    print("=" * 60)
    
    # Combinar listas de traders
    lista_completa = TRADER_FILES_PRIVADOS + [TRADER_FILE_GOVERNO]
    print(f"\nTraders a processar: {lista_completa}")
    
    # Processar cenário 1
    df_produtores_1, df_traders_1, df_consumidores_portos_governo_1 = processar_cenario(
        PASTA_CENARIO_1, 'Cenario_1', lista_completa
    )
    
    # Processar cenário 2
    df_produtores_2, df_traders_2, df_consumidores_portos_governo_2 = processar_cenario(
        PASTA_CENARIO_2, 'Cenario_2', lista_completa
    )
    
    # Salvar relatórios
    print("\nSalvando relatórios...")
    
    # Cenário 1
    if not df_produtores_1.empty:
        arquivo = str(SCRIPT_DIR / 'relatorio_Cenario_1_produtores.csv')
        df_produtores_1.to_csv(arquivo, index=False)
        print(f"  Relatório Produtores - Cenário 1 salvo em: {arquivo}")
    
    if not df_traders_1.empty:
        arquivo = str(SCRIPT_DIR / 'relatorio_Cenario_1_traders.csv')
        df_traders_1.to_csv(arquivo, index=False)
        print(f"  Relatório Traders - Cenário 1 salvo em: {arquivo}")
    
    if not df_consumidores_portos_governo_1.empty:
        arquivo = str(SCRIPT_DIR / 'relatorio_Cenario_1_consumidores_portos_governo.csv')
        df_consumidores_portos_governo_1.to_csv(arquivo, index=False)
        print(f"  Relatório Consumidores/Portos/Governo - Cenário 1 salvo em: {arquivo}")
    
    # Cenário 2
    if not df_produtores_2.empty:
        arquivo = str(SCRIPT_DIR / 'relatorio_Cenario_2_produtores.csv')
        df_produtores_2.to_csv(arquivo, index=False)
        print(f"  Relatório Produtores - Cenário 2 salvo em: {arquivo}")
    
    if not df_traders_2.empty:
        arquivo = str(SCRIPT_DIR / 'relatorio_Cenario_2_traders.csv')
        df_traders_2.to_csv(arquivo, index=False)
        print(f"  Relatório Traders - Cenário 2 salvo em: {arquivo}")
    
    if not df_consumidores_portos_governo_2.empty:
        arquivo = str(SCRIPT_DIR / 'relatorio_Cenario_2_consumidores_portos_governo.csv')
        df_consumidores_portos_governo_2.to_csv(arquivo, index=False)
        print(f"  Relatório Consumidores/Portos/Governo - Cenário 2 salvo em: {arquivo}")
    
    print("\n" + "=" * 60)
    print("Processamento concluído!")
    print("=" * 60)


if __name__ == "__main__":
    main()
