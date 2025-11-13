#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para gerar gráficos comparativos entre dois cenários de simulação de mercado de milho.
Foco inicial: Análise de dados de produtores.
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from pathlib import Path
import numpy as np

# Configuração do estilo seaborn
sns.set_style("whitegrid")
sns.set_palette("husl")

# Obter o diretório do script para resolver caminhos relativos
SCRIPT_DIR = Path(__file__).parent.resolve()

# Diretório de saída para os gráficos (mesma pasta do script)
OUTPUT_DIR = SCRIPT_DIR


def formatar_valor_br(valor, casas_decimais=0):
    """
    Formata valor numérico no formato brasileiro (ponto para milhares, vírgula para decimais).
    
    Args:
        valor: Valor numérico a formatar
        casas_decimais: Número de casas decimais (padrão: 0)
    
    Returns:
        String formatada no padrão brasileiro
    """
    if casas_decimais == 0:
        valor_str = f"{valor:,.0f}".replace(',', '.')
    else:
        # Formatar com decimais: converter vírgula para ponto temporariamente, depois trocar
        valor_str = f"{valor:,.{casas_decimais}f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    return f"R$ {valor_str}"


def carregar_dados_produtores():
    """
    Carrega os dois relatórios CSV de produtores e concatena em um único DataFrame.
    
    Returns:
        DataFrame com todos os dados de produtores concatenados
    """
    arquivo_cenario1 = SCRIPT_DIR / 'relatorio_Cenario_1_produtores.csv'
    arquivo_cenario2 = SCRIPT_DIR / 'relatorio_Cenario_2_produtores.csv'
    
    if not arquivo_cenario1.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {arquivo_cenario1}")
    if not arquivo_cenario2.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {arquivo_cenario2}")
    
    print("Carregando dados de produtores...")
    df_cenario1 = pd.read_csv(arquivo_cenario1)
    df_cenario2 = pd.read_csv(arquivo_cenario2)
    
    df_total = pd.concat([df_cenario1, df_cenario2], ignore_index=True)
    
    # Converter coluna datetime de string para objeto datetime para ordenação temporal
    print("Convertendo coluna datetime...")
    df_total['datetime'] = pd.to_datetime(df_total['datetime'], format='%d-%m-%Y', errors='coerce')
    
    # Remover linhas com datetime inválido
    linhas_antes = len(df_total)
    df_total = df_total.dropna(subset=['datetime'])
    linhas_removidas = linhas_antes - len(df_total)
    if linhas_removidas > 0:
        print(f"  Aviso: {linhas_removidas} linhas removidas devido a datas inválidas")
    
    # Ordenar por datetime e cenário
    df_total = df_total.sort_values(by=['Cenario', 'datetime'])
    print("Dados ordenados por datetime.")
    
    print(f"  Total de linhas carregadas: {len(df_total)}")
    print(f"  Cenário 1: {len(df_cenario1)} linhas")
    print(f"  Cenário 2: {len(df_cenario2)} linhas")
    
    return df_total


def carregar_dados_consumidores_portos_governo():
    """
    Carrega os dois relatórios CSV de consumidores/portos/governo e concatena em um único DataFrame.
    
    Returns:
        DataFrame com todos os dados de consumidores/portos/governo concatenados
    """
    arquivo_cenario1 = SCRIPT_DIR / 'relatorio_Cenario_1_consumidores_portos_governo.csv'
    arquivo_cenario2 = SCRIPT_DIR / 'relatorio_Cenario_2_consumidores_portos_governo.csv'
    
    if not arquivo_cenario1.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {arquivo_cenario1}")
    if not arquivo_cenario2.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {arquivo_cenario2}")
    
    print("Carregando dados de consumidores/portos/governo...")
    df_cenario1 = pd.read_csv(arquivo_cenario1)
    df_cenario2 = pd.read_csv(arquivo_cenario2)
    
    df_total = pd.concat([df_cenario1, df_cenario2], ignore_index=True)
    
    # Converter coluna datetime de string para objeto datetime para ordenação temporal
    print("Convertendo coluna datetime...")
    df_total['datetime'] = pd.to_datetime(df_total['datetime'], format='%d-%m-%Y', errors='coerce')
    
    # Remover linhas com datetime inválido
    linhas_antes = len(df_total)
    df_total = df_total.dropna(subset=['datetime'])
    linhas_removidas = linhas_antes - len(df_total)
    if linhas_removidas > 0:
        print(f"  Aviso: {linhas_removidas} linhas removidas devido a datas inválidas")
    
    # Ordenar por datetime e cenário
    df_total = df_total.sort_values(by=['Cenario', 'datetime'])
    print("Dados ordenados por datetime.")
    
    print(f"  Total de linhas carregadas: {len(df_total)}")
    print(f"  Cenário 1: {len(df_cenario1)} linhas")
    print(f"  Cenário 2: {len(df_cenario2)} linhas")
    
    return df_total


def carregar_dados_traders():
    """
    Carrega os dois relatórios CSV de traders e concatena em um único DataFrame.
    
    Returns:
        DataFrame com todos os dados de traders concatenados
    """
    arquivo_cenario1 = SCRIPT_DIR / 'relatorio_Cenario_1_traders.csv'
    arquivo_cenario2 = SCRIPT_DIR / 'relatorio_Cenario_2_traders.csv'
    
    if not arquivo_cenario1.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {arquivo_cenario1}")
    if not arquivo_cenario2.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {arquivo_cenario2}")
    
    print("Carregando dados de traders...")
    df_cenario1 = pd.read_csv(arquivo_cenario1)
    df_cenario2 = pd.read_csv(arquivo_cenario2)
    
    df_total = pd.concat([df_cenario1, df_cenario2], ignore_index=True)
    
    # Converter coluna datetime de string para objeto datetime para ordenação temporal
    print("Convertendo coluna datetime...")
    df_total['datetime'] = pd.to_datetime(df_total['datetime'], format='%d-%m-%Y', errors='coerce')
    
    # Remover linhas com datetime inválido
    linhas_antes = len(df_total)
    df_total = df_total.dropna(subset=['datetime'])
    linhas_removidas = linhas_antes - len(df_total)
    if linhas_removidas > 0:
        print(f"  Aviso: {linhas_removidas} linhas removidas devido a datas inválidas")
    
    # Ordenar por datetime e cenário
    df_total = df_total.sort_values(by=['Cenario', 'datetime'])
    print("Dados ordenados por datetime.")
    
    print(f"  Total de linhas carregadas: {len(df_total)}")
    print(f"  Cenário 1: {len(df_cenario1)} linhas")
    print(f"  Cenário 2: {len(df_cenario2)} linhas")
    
    return df_total


def agregar_por_periodo(df, periodo='semestre'):
    """
    Agrega dados temporais por semana, mês, trimestre ou semestre para reduzir o número de pontos no gráfico.
    
    Args:
        df: DataFrame com coluna 'datetime' (datetime object)
        periodo: 'semana', 'mes', 'trimestre' ou 'semestre' (padrão: 'semestre')
    
    Returns:
        DataFrame agregado com médias calculadas por período
    """
    df_agregado = df.copy()
    
    # Criar coluna de período baseado na escolha
    if periodo == 'semana':
        # Agrupar por ano-semana
        df_agregado['periodo'] = df_agregado['datetime'].dt.to_period('W')
        periodo_label = 'Semana'
    elif periodo == 'mes':
        # Agrupar por ano-mês
        df_agregado['periodo'] = df_agregado['datetime'].dt.to_period('M')
        periodo_label = 'Mês'
    elif periodo == 'trimestre':
        # Agrupar por trimestre
        df_agregado['periodo'] = df_agregado['datetime'].dt.to_period('Q')
        periodo_label = 'Trimestre'
    elif periodo == 'semestre':
        # Agrupar por semestre (primeiro semestre: meses 1-6, segundo semestre: meses 7-12)
        df_agregado['ano'] = df_agregado['datetime'].dt.year
        df_agregado['semestre'] = ((df_agregado['datetime'].dt.month - 1) // 6) + 1
        df_agregado['periodo'] = df_agregado['ano'].astype(str) + '-S' + df_agregado['semestre'].astype(str)
        periodo_label = 'Semestre'
    else:
        raise ValueError(f"Período '{periodo}' não suportado. Use 'semana', 'mes', 'trimestre' ou 'semestre'.")
    
    # Agregar por período e cenário
    if periodo == 'semestre':
        # Para semestre, agrupar pela string criada
        df_agregado = df_agregado.groupby(['periodo', 'Cenario']).agg({
            'Preco_Medio_Recebido': 'mean',
            'Preco_Internacional': 'mean',
            'datetime': 'min'  # Usar a primeira data do semestre como referência
        }).reset_index()
        # Converter período de volta para datetime (usando a primeira data do semestre)
        df_agregado['datetime'] = pd.to_datetime(df_agregado['datetime'])
        df_agregado = df_agregado.drop(columns=['periodo'])
    else:
        # Para outros períodos, usar o método original
        df_agregado = df_agregado.groupby(['periodo', 'Cenario']).agg({
            'Preco_Medio_Recebido': 'mean',
            'Preco_Internacional': 'mean'
        }).reset_index()
        # Converter período de volta para datetime (usando o início do período)
        df_agregado['datetime'] = df_agregado['periodo'].dt.start_time
        df_agregado = df_agregado.drop(columns=['periodo'])
    
    # Ordenar por datetime e cenário
    df_agregado = df_agregado.sort_values(by=['Cenario', 'datetime'])
    
    print(f"  Dados agregados por {periodo_label.lower()}: {len(df_agregado)} pontos (antes: {len(df)} pontos)")
    
    return df_agregado


def aplicar_rolling_average(df, janela=180, colunas=['Preco_Medio_Recebido', 'Preco_Internacional'], min_periods=None):
    """
    Aplica média móvel (rolling average) aos dados para suavizar as linhas.
    Mantém todos os pontos originais, mas suaviza as variações.
    
    Args:
        df: DataFrame com coluna 'datetime' (datetime object) e colunas numéricas
        janela: Número de dias para a janela da média móvel (padrão: 180, equivalente a um semestre)
        colunas: Lista de colunas para aplicar a média móvel (padrão: preços)
        min_periods: Número mínimo de períodos para calcular média (padrão: metade da janela)
    
    Returns:
        DataFrame com colunas adicionais contendo as médias móveis
    """
    df_rolling = df.copy()
    
    # Se min_periods não especificado, usar metade da janela para evitar efeitos de borda
    if min_periods is None:
        min_periods = max(1, janela // 2)
    
    # Ordenar por cenário e datetime para garantir ordem correta
    df_rolling = df_rolling.sort_values(by=['Cenario', 'datetime'])
    
    # Aplicar rolling average para cada cenário separadamente
    for cenario in df_rolling['Cenario'].unique():
        mask = df_rolling['Cenario'] == cenario
        for coluna in colunas:
            if coluna in df_rolling.columns:
                # Criar nome da coluna com média móvel
                coluna_rolling = f'{coluna}_Rolling'
                # Aplicar rolling average apenas dentro do cenário
                df_rolling.loc[mask, coluna_rolling] = (
                    df_rolling.loc[mask, coluna]
                    .rolling(window=janela, min_periods=min_periods)
                    .mean()
                    .values
                )
    
    print(f"  Média móvel aplicada (janela={janela} dias, min_periods={min_periods}): {len(df_rolling)} pontos mantidos")
    
    return df_rolling


def aplicar_rolling_stats(df, janela=180, colunas=['Preco_Medio_Recebido'], min_periods=None):
    """
    Aplica média móvel e estatísticas (desvio padrão) aos dados para criar bandas de confiança.
    
    Args:
        df: DataFrame com coluna 'datetime' (datetime object) e colunas numéricas
        janela: Número de dias para a janela da média móvel (padrão: 180)
        colunas: Lista de colunas para aplicar estatísticas (padrão: preços)
        min_periods: Número mínimo de períodos para calcular estatísticas (padrão: metade da janela)
    
    Returns:
        DataFrame com colunas: {coluna}_Rolling, {coluna}_Std, {coluna}_Upper, {coluna}_Lower
    """
    df_stats = df.copy()
    
    # Se min_periods não especificado, usar metade da janela para evitar efeitos de borda
    if min_periods is None:
        min_periods = max(1, janela // 2)
    
    df_stats = df_stats.sort_values(by=['Cenario', 'datetime'])
    
    for cenario in df_stats['Cenario'].unique():
        mask = df_stats['Cenario'] == cenario
        for coluna in colunas:
            if coluna in df_stats.columns:
                coluna_rolling = f'{coluna}_Rolling'
                coluna_std = f'{coluna}_Std'
                coluna_upper = f'{coluna}_Upper'
                coluna_lower = f'{coluna}_Lower'
                
                # Calcular média e desvio padrão
                rolling_mean = df_stats.loc[mask, coluna].rolling(window=janela, min_periods=min_periods).mean()
                rolling_std = df_stats.loc[mask, coluna].rolling(window=janela, min_periods=min_periods).std()
                
                df_stats.loc[mask, coluna_rolling] = rolling_mean.values
                df_stats.loc[mask, coluna_std] = rolling_std.values
                
                # Calcular bandas (média ± 1 desvio padrão)
                df_stats.loc[mask, coluna_upper] = (rolling_mean + rolling_std).values
                df_stats.loc[mask, coluna_lower] = (rolling_mean - rolling_std).values
    
    return df_stats


def grafico_1_preco_medio_vs_internacional(df_total, periodo='semestre', usar_rolling=True, janela_rolling=180):
    """
    Gráfico 1: Preço Médio Recebido pelo Produtor vs. Preço Internacional
    Compara os dois cenários mostrando o preço médio recebido e o preço internacional.
    
    Args:
        df_total: DataFrame com dados completos
        periodo: 'semana', 'mes', 'trimestre' ou 'semestre' para agregação temporal (padrão: 'semestre')
        usar_rolling: Se True, usa média móvel ao invés de agregação por período (padrão: True)
        janela_rolling: Número de dias para janela da média móvel se usar_rolling=True (padrão: 180, equivalente a um semestre)
    """
    print("Gerando Gráfico 1: Preço Médio Recebido vs. Preço Internacional...")
    
    # Filtrar dados: preço médio recebido só quando há volume vendido > 0
    df_filtrado = df_total[df_total['Volume_Total_Vendido'] > 0].copy()
    
    if usar_rolling:
        # Aplicar estatísticas (média + desvio padrão) ao preço recebido (apenas nos dados filtrados)
        df_plot = aplicar_rolling_stats(df_filtrado, janela=janela_rolling, colunas=['Preco_Medio_Recebido'])
        
        # Aplicar média móvel ao preço internacional usando dados completos (não filtrados)
        # pois o preço internacional existe mesmo quando não há vendas
        # Para preço internacional, apenas média móvel (sem sombra, pois é benchmark)
        df_preco_int_completo = aplicar_rolling_average(df_total, janela=janela_rolling, colunas=['Preco_Internacional'])
        
        # Usar colunas com rolling average para plotagem
        coluna_preco = 'Preco_Medio_Recebido_Rolling'
        coluna_internacional = 'Preco_Internacional_Rolling'
        periodo_label = f'Média Móvel ({janela_rolling} dias)'
    else:
        # Agregar dados por período para reduzir número de pontos (apenas nos dados filtrados)
        df_plot = agregar_por_periodo(df_filtrado, periodo=periodo)
        coluna_preco = 'Preco_Medio_Recebido'
        coluna_internacional = 'Preco_Internacional'
        if periodo == 'semana':
            periodo_label = 'Semana'
        elif periodo == 'mes':
            periodo_label = 'Mês'
        elif periodo == 'trimestre':
            periodo_label = 'Trimestre'
        elif periodo == 'semestre':
            periodo_label = 'Semestre'
        else:
            periodo_label = 'Período'
    
    plt.figure(figsize=(16, 8))
    
    # Criar eixo principal
    ax1 = plt.gca()
    
    # Definir cores contrastantes para cada cenário
    cores_cenarios = {
        'Cenario_1': '#0066CC',  # Azul forte
        'Cenario_2': '#00AA44'   # Verde forte
    }
    
    # Plotar preço médio recebido para cada cenário com cores específicas
    for cenario in df_plot['Cenario'].unique():
        df_cenario = df_plot[df_plot['Cenario'] == cenario]
        cor = cores_cenarios.get(cenario, '#000000')
        
        # Se usar rolling, adicionar sombra (banda de confiança)
        if usar_rolling and 'Preco_Medio_Recebido_Upper' in df_cenario.columns:
            # Remover NaN para evitar problemas no fill_between
            df_cenario_clean = df_cenario.dropna(subset=['Preco_Medio_Recebido_Rolling', 'Preco_Medio_Recebido_Upper', 'Preco_Medio_Recebido_Lower'])
            
            # Preencher área entre upper e lower (sombra)
            ax1.fill_between(
                df_cenario_clean['datetime'],
                df_cenario_clean['Preco_Medio_Recebido_Lower'],
                df_cenario_clean['Preco_Medio_Recebido_Upper'],
                color=cor,
                alpha=0.15,  # Transparência da sombra
                label=None  # Não adicionar à legenda
            )
        
        # Plotar linha principal
        df_cenario_plot = df_cenario.dropna(subset=[coluna_preco]) if usar_rolling else df_cenario
        ax1.plot(
            df_cenario_plot['datetime'],
            df_cenario_plot[coluna_preco],
            color=cor,
            linewidth=2.5,
            label=cenario,
            alpha=0.9
        )
    
    # Plotar preço internacional (usar apenas dados do Cenário 1 para evitar duplicação)
    if usar_rolling:
        # Usar dados completos com rolling average aplicado
        df_preco_internacional = df_preco_int_completo[df_preco_int_completo['Cenario'] == 'Cenario_1'][['datetime', coluna_internacional]].copy()
        df_preco_internacional = df_preco_internacional.dropna(subset=[coluna_internacional])
    else:
        # Usar dados do df_plot (já agregados por período)
        df_preco_internacional = df_plot[df_plot['Cenario'] == 'Cenario_1'][['datetime', coluna_internacional]].copy()
    
    ax1.plot(
        df_preco_internacional['datetime'],
        df_preco_internacional[coluna_internacional],
        color='#000000',  # Preto
        linewidth=2.5,
        linestyle='--',
        label='Preço Internacional',
        alpha=0.9
    )
    
    ax1.set_xlabel(f"Tempo ({periodo_label.lower()})", fontsize=14)
    ax1.set_ylabel("Preço (R$)", fontsize=14)
    ax1.set_title(
        f"Preço Médio Recebido pelo Produtor vs. Preço Internacional (Cenário 1 vs. Cenário 2) - {periodo_label}",
        fontsize=16,
        fontweight='bold'
    )
    ax1.legend(fontsize=14)
    ax1.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'produtores_preco_medio_vs_internacional.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_2_comparativo_totais(df_total):
    """
    Gráfico 2: Comparativo de Totais - Produtores
    Compara dinheiro total recebido e preço médio recebido entre os cenários.
    """
    print("Gerando Gráfico 2: Comparativo de Totais...")
    
    # Agregar totais por cenário
    df_agregado = df_total.groupby('Cenario').agg({
        'Dinheiro_Total_Recebido': 'sum',
        'Preco_Medio_Recebido': 'mean'
    }).reset_index()
    
    # Preparar dados para gráfico de barras agrupadas
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Gráfico 1: Dinheiro Total Recebido
    bars1 = sns.barplot(data=df_agregado, x='Cenario', y='Dinheiro_Total_Recebido', ax=axes[0], palette='husl')
    axes[0].set_title("Dinheiro Total Recebido", fontsize=14, fontweight='bold')
    axes[0].set_xlabel("Cenário", fontsize=14)
    axes[0].set_ylabel("Dinheiro Total (R$)", fontsize=14)
    axes[0].grid(True, alpha=0.3, axis='y')
    
    # Adicionar valores no topo das barras
    for i, (idx, row) in enumerate(df_agregado.iterrows()):
        valor = row['Dinheiro_Total_Recebido']
        valor_formatado = formatar_valor_br(valor, casas_decimais=0)
        # Obter altura da barra
        bar_height = valor
        axes[0].text(
            i, 
            bar_height, 
            valor_formatado,
            ha='center',
            va='bottom',
            fontsize=12,
            fontweight='bold'
        )
    
    # Gráfico 2: Preço Médio Recebido
    bars2 = sns.barplot(data=df_agregado, x='Cenario', y='Preco_Medio_Recebido', ax=axes[1], palette='husl')
    axes[1].set_title("Preço Médio Recebido", fontsize=14, fontweight='bold')
    axes[1].set_xlabel("Cenário", fontsize=14)
    axes[1].set_ylabel("Preço Médio (R$)", fontsize=14)
    axes[1].grid(True, alpha=0.3, axis='y')
    
    # Adicionar valores no topo das barras
    for i, (idx, row) in enumerate(df_agregado.iterrows()):
        valor = row['Preco_Medio_Recebido']
        valor_formatado = formatar_valor_br(valor, casas_decimais=2)
        # Obter altura da barra
        bar_height = valor
        axes[1].text(
            i, 
            bar_height, 
            valor_formatado,
            ha='center',
            va='bottom',
            fontsize=12,
            fontweight='bold'
        )
    
    fig.suptitle(
        "Comparativo de Totais - Produtores (Cenário 1 vs. Cenário 2)",
        fontsize=16,
        fontweight='bold',
        y=1.02
    )
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'produtores_comparativo_totais.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_consumidores_vs_portos_volume(df_total, janela_rolling=180):
    """
    Gráficos: Volume Consumido e Volume Exportado (separados)
    Gera dois gráficos separados: um para volume consumido e outro para volume exportado.
    
    Args:
        df_total: DataFrame com dados de consumidores/portos/governo
        janela_rolling: Número de dias para janela da média móvel (padrão: 180)
    """
    print("Gerando Gráficos: Volume Consumido e Volume Exportado...")
    
    # Aplicar estatísticas (média + desvio padrão)
    df_plot = aplicar_rolling_stats(
        df_total, 
        janela=janela_rolling,
        colunas=['Volume_Total_Consumido', 'Volume_Total_Exportado']
    )
    
    # Definir cores para cada linha
    cores_consumido = {
        'Cenario_1': '#0066CC',  # Azul forte
        'Cenario_2': '#00AA44'   # Verde forte
    }
    
    cores_exportado = {
        'Cenario_1': '#CC0066',  # Magenta
        'Cenario_2': '#FFAA00'   # Laranja
    }
    
    # Aplicar média móvel ao preço internacional (usar dados completos, não filtrados)
    # Para preço internacional, apenas média móvel (sem sombra, pois é benchmark)
    df_preco_internacional = aplicar_rolling_average(
        df_total, 
        janela=janela_rolling,
        colunas=['Preco_Internacional']
    )
    
    # ===== GRÁFICO 1: Volume Consumido =====
    plt.figure(figsize=(16, 8))
    ax1 = plt.gca()
    
    # Plotar volume consumido para cada cenário com sombra
    for cenario in df_plot['Cenario'].unique():
        df_cenario = df_plot[df_plot['Cenario'] == cenario].dropna(subset=['Volume_Total_Consumido_Rolling'])
        cor = cores_consumido.get(cenario, '#000000')
        
        # Preencher área entre upper e lower (sombra)
        ax1.fill_between(
            df_cenario['datetime'],
            df_cenario['Volume_Total_Consumido_Lower'],
            df_cenario['Volume_Total_Consumido_Upper'],
            color=cor,
            alpha=0.15,  # Transparência da sombra
            label=None  # Não adicionar à legenda
        )
        
        # Plotar linha principal
        ax1.plot(
            df_cenario['datetime'],
            df_cenario['Volume_Total_Consumido_Rolling'],
            color=cor,
            linewidth=2.5,
            label=f'Volume Consumido - {cenario}',
            alpha=0.9
        )
    
    # Plotar preço internacional (usar apenas dados do Cenário 1 para evitar duplicação)
    ax2 = ax1.twinx()  # Eixo Y secundário para preço
    df_preco_int = df_preco_internacional[df_preco_internacional['Cenario'] == 'Cenario_1'][['datetime', 'Preco_Internacional_Rolling']].copy()
    df_preco_int = df_preco_int.dropna(subset=['Preco_Internacional_Rolling'])
    ax2.plot(
        df_preco_int['datetime'],
        df_preco_int['Preco_Internacional_Rolling'],
        color='#000000',  # Preto
        linewidth=2.5,
        linestyle=':',
        label='Preço Internacional (Benchmark)',
        alpha=0.9
    )
    
    ax1.set_xlabel("Tempo (média móvel)", fontsize=14)
    ax1.set_ylabel("Volume", fontsize=14)
    ax2.set_ylabel("Preço Internacional (R$)", fontsize=14, color='#000000')
    ax2.tick_params(axis='y', labelcolor='#000000')
    ax1.set_title(
        f"Volume Consumido no Mercado Interno (Cenário 1 vs. Cenário 2) - Média Móvel ({janela_rolling} dias)",
        fontsize=14,
        fontweight='bold'
    )
    
    # Combinar legendas dos dois eixos
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, fontsize=14, loc='upper left')
    ax1.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    arquivo_saida_consumido = OUTPUT_DIR / 'consumidores_portos_volume_consumido.png'
    plt.savefig(arquivo_saida_consumido, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida_consumido}")
    
    # ===== GRÁFICO 2: Volume Exportado =====
    plt.figure(figsize=(16, 8))
    ax1 = plt.gca()
    
    # Plotar volume exportado para cada cenário com sombra
    for cenario in df_plot['Cenario'].unique():
        df_cenario = df_plot[df_plot['Cenario'] == cenario].dropna(subset=['Volume_Total_Exportado_Rolling'])
        cor = cores_exportado.get(cenario, '#000000')
        
        # Preencher área entre upper e lower (sombra)
        ax1.fill_between(
            df_cenario['datetime'],
            df_cenario['Volume_Total_Exportado_Lower'],
            df_cenario['Volume_Total_Exportado_Upper'],
            color=cor,
            alpha=0.15,  # Transparência da sombra
            label=None  # Não adicionar à legenda
        )
        
        # Plotar linha principal
        ax1.plot(
            df_cenario['datetime'],
            df_cenario['Volume_Total_Exportado_Rolling'],
            color=cor,
            linewidth=2.5,
            label=f'Volume Exportado - {cenario}',
            alpha=0.9
        )
    
    # Plotar preço internacional (usar apenas dados do Cenário 1 para evitar duplicação)
    ax2 = ax1.twinx()  # Eixo Y secundário para preço
    df_preco_int = df_preco_internacional[df_preco_internacional['Cenario'] == 'Cenario_1'][['datetime', 'Preco_Internacional_Rolling']].copy()
    df_preco_int = df_preco_int.dropna(subset=['Preco_Internacional_Rolling'])
    ax2.plot(
        df_preco_int['datetime'],
        df_preco_int['Preco_Internacional_Rolling'],
        color='#000000',  # Preto
        linewidth=2.5,
        linestyle=':',
        label='Preço Internacional (Benchmark)',
        alpha=0.9
    )
    
    ax1.set_xlabel("Tempo (média móvel)", fontsize=14)
    ax1.set_ylabel("Volume", fontsize=14)
    ax2.set_ylabel("Preço Internacional (R$)", fontsize=14, color='#000000')
    ax2.tick_params(axis='y', labelcolor='#000000')
    ax1.set_title(
        f"Volume Exportado (Cenário 1 vs. Cenário 2) - Média Móvel ({janela_rolling} dias)",
        fontsize=14,
        fontweight='bold'
    )
    
    # Combinar legendas dos dois eixos
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, fontsize=14, loc='upper left')
    ax1.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    arquivo_saida_exportado = OUTPUT_DIR / 'consumidores_portos_volume_exportado.png'
    plt.savefig(arquivo_saida_exportado, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida_exportado}")


def grafico_consumidores_vs_portos_preco(df_total, janela_rolling=180):
    """
    Gráfico: Preço Médio Consumidor vs. Preço Médio Exportação
    Compara preço médio ao consumidor e preço médio de exportação entre os dois cenários.
    
    Args:
        df_total: DataFrame com dados de consumidores/portos/governo
        janela_rolling: Número de dias para janela da média móvel (padrão: 180)
    """
    print("Gerando Gráfico: Preço Médio Consumidor vs. Preço Médio Exportação...")
    
    # Filtrar dados: preço consumidor só quando há volume consumido > 0
    df_consumidor = df_total[df_total['Volume_Total_Consumido'] > 0].copy()
    # Filtrar dados: preço exportação só quando há volume exportado > 0
    df_exportacao = df_total[df_total['Volume_Total_Exportado'] > 0].copy()
    
    # Aplicar estatísticas (média + desvio padrão) separadamente para cada tipo de preço
    df_consumidor_plot = aplicar_rolling_stats(
        df_consumidor, 
        janela=janela_rolling,
        colunas=['Preco_Medio_Consumidor']
    )
    
    df_exportacao_plot = aplicar_rolling_stats(
        df_exportacao, 
        janela=janela_rolling,
        colunas=['Preco_Medio_Exportacao']
    )
    
    # Aplicar média móvel ao preço internacional (usar dados completos, não filtrados)
    # Para preço internacional, apenas média móvel (sem sombra, pois é benchmark)
    df_preco_internacional = aplicar_rolling_average(
        df_total, 
        janela=janela_rolling,
        colunas=['Preco_Internacional']
    )
    
    plt.figure(figsize=(16, 8))
    ax1 = plt.gca()
    
    # Definir cores para cada linha
    cores = {
        'Preco_Medio_Consumidor_Cenario_1': '#0066CC',  # Azul forte
        'Preco_Medio_Consumidor_Cenario_2': '#00AA44',  # Verde forte
        'Preco_Medio_Exportacao_Cenario_1': '#CC0066',  # Magenta
        'Preco_Medio_Exportacao_Cenario_2': '#FFAA00'   # Laranja
    }
    
    # Plotar preço médio consumidor para cada cenário com sombra
    for cenario in df_consumidor_plot['Cenario'].unique():
        df_cenario = df_consumidor_plot[df_consumidor_plot['Cenario'] == cenario].dropna(subset=['Preco_Medio_Consumidor_Rolling'])
        cor = cores.get(f'Preco_Medio_Consumidor_{cenario}', '#000000')
        
        # Preencher área entre upper e lower (sombra)
        ax1.fill_between(
            df_cenario['datetime'],
            df_cenario['Preco_Medio_Consumidor_Lower'],
            df_cenario['Preco_Medio_Consumidor_Upper'],
            color=cor,
            alpha=0.15,  # Transparência da sombra
            label=None  # Não adicionar à legenda
        )
        
        # Plotar linha principal
        ax1.plot(
            df_cenario['datetime'],
            df_cenario['Preco_Medio_Consumidor_Rolling'],
            color=cor,
            linewidth=2.5,
            label=f'Preço Médio Consumidor - {cenario}',
            alpha=0.9
        )
    
    # Plotar preço médio exportação para cada cenário com sombra
    for cenario in df_exportacao_plot['Cenario'].unique():
        df_cenario = df_exportacao_plot[df_exportacao_plot['Cenario'] == cenario].dropna(subset=['Preco_Medio_Exportacao_Rolling'])
        cor = cores.get(f'Preco_Medio_Exportacao_{cenario}', '#000000')
        
        # Preencher área entre upper e lower (sombra)
        ax1.fill_between(
            df_cenario['datetime'],
            df_cenario['Preco_Medio_Exportacao_Lower'],
            df_cenario['Preco_Medio_Exportacao_Upper'],
            color=cor,
            alpha=0.15,  # Transparência da sombra
            label=None  # Não adicionar à legenda
        )
        
        # Plotar linha principal
        ax1.plot(
            df_cenario['datetime'],
            df_cenario['Preco_Medio_Exportacao_Rolling'],
            color=cor,
            linewidth=2.5,
            linestyle='--',
            label=f'Preço Médio Exportação - {cenario}',
            alpha=0.9
        )
    
    # Plotar preço internacional (usar apenas dados do Cenário 1 para evitar duplicação)
    df_preco_int = df_preco_internacional[df_preco_internacional['Cenario'] == 'Cenario_1'][['datetime', 'Preco_Internacional_Rolling']].copy()
    df_preco_int = df_preco_int.dropna(subset=['Preco_Internacional_Rolling'])
    ax1.plot(
        df_preco_int['datetime'],
        df_preco_int['Preco_Internacional_Rolling'],
        color='#000000',  # Preto
        linewidth=2.5,
        linestyle=':',
        label='Preço Internacional (Benchmark)',
        alpha=0.9
    )
    
    ax1.set_xlabel("Tempo (média móvel)", fontsize=14)
    ax1.set_ylabel("Preço (R$)", fontsize=14)
    ax1.set_title(
        f"Preço Médio Consumidor vs. Preço Médio Exportação (Cenário 1 vs. Cenário 2) - Média Móvel ({janela_rolling} dias)",
        fontsize=14,
        fontweight='bold'
    )
    ax1.legend(fontsize=16)
    ax1.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'consumidores_portos_preco.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_governo_arrecadacao(df_total, janela_rolling=180):
    """
    Gráfico: Arrecadação do Governo
    Compara a arrecadação do governo (TaxRevenue) entre os dois cenários.
    
    Args:
        df_total: DataFrame com dados de consumidores/portos/governo
        janela_rolling: Número de dias para janela da média móvel (padrão: 180)
    """
    print("Gerando Gráfico: Arrecadação do Governo...")
    
    # Aplicar estatísticas (média + desvio padrão)
    df_plot = aplicar_rolling_stats(
        df_total, 
        janela=janela_rolling,
        colunas=['TaxRevenue']
    )
    
    plt.figure(figsize=(16, 8))
    ax1 = plt.gca()
    
    # Definir cores contrastantes para cada cenário
    cores_cenarios = {
        'Cenario_1': '#0066CC',  # Azul forte
        'Cenario_2': '#00AA44'   # Verde forte
    }
    
    # Plotar arrecadação para cada cenário com sombra
    for cenario in df_plot['Cenario'].unique():
        df_cenario = df_plot[df_plot['Cenario'] == cenario].dropna(subset=['TaxRevenue_Rolling'])
        cor = cores_cenarios.get(cenario, '#000000')
        
        # Preencher área entre upper e lower (sombra)
        ax1.fill_between(
            df_cenario['datetime'],
            df_cenario['TaxRevenue_Lower'],
            df_cenario['TaxRevenue_Upper'],
            color=cor,
            alpha=0.15,  # Transparência da sombra
            label=None  # Não adicionar à legenda
        )
        
        # Plotar linha principal
        ax1.plot(
            df_cenario['datetime'],
            df_cenario['TaxRevenue_Rolling'],
            color=cor,
            linewidth=2.5,
            label=f'Arrecadação - {cenario}',
            alpha=0.9
        )
    
    ax1.set_xlabel("Tempo (média móvel)", fontsize=14)
    ax1.set_ylabel("Arrecadação (R$)", fontsize=14)
    ax1.set_title(
        f"Arrecadação do Governo (Cenário 1 vs. Cenário 2) - Média Móvel ({janela_rolling} dias)",
        fontsize=14,
        fontweight='bold'
    )
    ax1.legend(fontsize=14)
    ax1.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'governo_arrecadacao.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_distribuicao_milho(df_consumidores_portos, df_traders):
    """
    Gráfico: Distribuição Final de Milho
    Mostra a distribuição total de milho no final dos cenários:
    - Volume Total Consumido (Cenário 1 e 2)
    - Volume Total Exportado (Cenário 1 e 2)
    - Estoque Total Trader 4 no último dia (Cenário 1 e 2) - apenas se estoque > 0
    - Valor do Estoque Trader 4 (Cenário 1 e 2) - apenas se estoque > 0
    
    Args:
        df_consumidores_portos: DataFrame com dados de consumidores/portos/governo
        df_traders: DataFrame com dados de traders
    """
    print("Gerando Gráfico: Distribuição Final de Milho...")
    
    # Usar dados agregados de traders para obter estoque e valor
    df_agregado_traders = agregar_totais_por_trader(df_traders)
    
    # Calcular totais por cenário
    dados_distribuicao = []
    
    for cenario in ['Cenario_1', 'Cenario_2']:
        # Volume total consumido (soma de todos os dias)
        df_cenario_cp = df_consumidores_portos[df_consumidores_portos['Cenario'] == cenario]
        volume_consumido = df_cenario_cp['Volume_Total_Consumido'].sum()
        
        # Volume total exportado (soma de todos os dias)
        volume_exportado = df_cenario_cp['Volume_Total_Exportado'].sum()
        
        # Estoque e valor do estoque do trader_4
        df_trader4 = df_agregado_traders[(df_agregado_traders['Trader'] == 'trader_4') & 
                                         (df_agregado_traders['Cenario'] == cenario)]
        if not df_trader4.empty:
            estoque_trader4 = df_trader4['Estoque_Final'].values[0]
            valor_estoque_trader4 = df_trader4['Valor_Estoque_Final'].values[0]
        else:
            estoque_trader4 = 0
            valor_estoque_trader4 = 0
        
        dados_distribuicao.append({
            'Cenario': cenario,
            'Volume_Consumido': volume_consumido,
            'Volume_Exportado': volume_exportado,
            'Estoque_Trader4': estoque_trader4,
            'Valor_Estoque_Trader4': valor_estoque_trader4
        })
    
    # Criar DataFrame para o gráfico
    df_distribuicao = pd.DataFrame(dados_distribuicao)
    
    # Preparar dados para gráfico de barras agrupadas
    # Criar estrutura: Categoria, Cenário, Valor
    dados_plot = []
    for _, row in df_distribuicao.iterrows():
        dados_plot.append({'Categoria': 'Volume Consumido', 'Cenario': row['Cenario'], 'Valor': row['Volume_Consumido']})
        dados_plot.append({'Categoria': 'Volume Exportado', 'Cenario': row['Cenario'], 'Valor': row['Volume_Exportado']})
        # Adicionar estoque apenas se > 0
        if row['Estoque_Trader4'] > 0:
            dados_plot.append({'Categoria': 'Estoque Trader 4 (Volume)', 'Cenario': row['Cenario'], 'Valor': row['Estoque_Trader4']})
            dados_plot.append({'Categoria': 'Estoque Trader 4 (Valor)', 'Cenario': row['Cenario'], 'Valor': row['Valor_Estoque_Trader4']})
    
    df_plot = pd.DataFrame(dados_plot)
    
    # Obter categorias únicas (pode variar se não houver estoque)
    categorias = df_plot['Categoria'].unique().tolist()
    
    # Criar gráfico de barras agrupadas
    fig, ax = plt.subplots(figsize=(16, 8))
    
    # Definir posições das barras
    x = np.arange(len(categorias))
    width = 0.35  # Largura das barras
    
    # Cores para cada cenário
    cores = {
        'Cenario_1': '#0066CC',  # Azul forte
        'Cenario_2': '#00AA44'   # Verde forte
    }
    
    # Plotar barras para cada cenário
    for i, cenario in enumerate(['Cenario_1', 'Cenario_2']):
        valores = []
        for categoria in categorias:
            valor = df_plot[(df_plot['Categoria'] == categoria) & (df_plot['Cenario'] == cenario)]['Valor'].values
            valores.append(valor[0] if len(valor) > 0 else 0)
        
        offset = width * (i - 0.5)  # Centralizar barras
        bars = ax.bar(x + offset, valores, width, label=cenario, color=cores.get(cenario, '#000000'), alpha=0.9)
        
        # Adicionar valores no topo das barras
        for j, (bar, valor) in enumerate(zip(bars, valores)):
            if valor > 0:  # Só mostrar se valor > 0
                categoria_atual = categorias[j]
                if 'Valor' in categoria_atual:  # Se for valor monetário
                    valor_formatado = formatar_valor_br(valor, casas_decimais=0)
                else:  # Se for volume
                    valor_formatado = f"{valor:,.0f}".replace(',', '.')
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    bar.get_height(),
                    valor_formatado,
                    ha='center',
                    va='bottom',
                    fontsize=12,
                    fontweight='bold'
                )
    
    ax.set_xlabel("Categoria", fontsize=14)
    ax.set_ylabel("Volume / Valor (R$)", fontsize=14)
    ax.set_title(
        "Distribuição Final de Milho - Totais por Cenário",
        fontsize=16,
        fontweight='bold'
    )
    ax.set_xticks(x)
    ax.set_xticklabels(categorias, rotation=15, ha='right')
    ax.legend(fontsize=14)
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'consumidores_portos_distribuicao_final.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def agregar_totais_por_trader(df_traders):
    """
    Agrega dados de traders por trader individual e cenário.
    Calcula totais acumulados e médias para cada trader.
    
    Args:
        df_traders: DataFrame com dados de traders (já carregado)
    
    Returns:
        DataFrame com uma linha por trader e cenário, contendo métricas agregadas
    """
    print("Agregando dados de traders por trader e cenário...")
    
    traders = ['trader_1', 'trader_2', 'trader_3', 'trader_4']
    dados_agregados = []
    
    for trader in traders:
        for cenario in ['Cenario_1', 'Cenario_2']:
            df_filtrado = df_traders[df_traders['Cenario'] == cenario].copy()
            
            # Colunas para totais (soma)
            col_volume_adquirido = f'Volume_Total_Adquirido_{trader}'
            col_preco_pago = f'Total_Preco_Pago_{trader}'
            col_volume_vendido = f'Volume_Total_Vendido_{trader}'
            col_dinheiro_recebido = f'Total_Dinheiro_Recebido_{trader}'
            col_lucro = f'Lucro_Liquido_{trader}'
            
            # Colunas para médias
            col_roi = f'ROI_{trader}'
            col_preco_compra = f'Preco_Medio_Compra_{trader}'
            col_preco_venda = f'Preco_Medio_Venda_{trader}'
            
            # Calcular totais (soma)
            volume_adquirido_total = df_filtrado[col_volume_adquirido].sum() if col_volume_adquirido in df_filtrado.columns else 0
            preco_pago_total = df_filtrado[col_preco_pago].sum() if col_preco_pago in df_filtrado.columns else 0
            volume_vendido_total = df_filtrado[col_volume_vendido].sum() if col_volume_vendido in df_filtrado.columns else 0
            dinheiro_recebido_total = df_filtrado[col_dinheiro_recebido].sum() if col_dinheiro_recebido in df_filtrado.columns else 0
            lucro_total = df_filtrado[col_lucro].sum() if col_lucro in df_filtrado.columns else 0
            
            # Preço médio de compra: apenas dias com volume adquirido > 0
            df_com_compra = df_filtrado[df_filtrado[col_volume_adquirido] > 0] if col_volume_adquirido in df_filtrado.columns else pd.DataFrame()
            preco_compra_medio = df_com_compra[col_preco_compra].mean() if not df_com_compra.empty and col_preco_compra in df_com_compra.columns else 0
            
            # Preço médio de venda: apenas dias com volume vendido > 0 (para gráficos de linha)
            df_com_venda = df_filtrado[df_filtrado[col_volume_vendido] > 0] if col_volume_vendido in df_filtrado.columns else pd.DataFrame()
            preco_venda_medio = df_com_venda[col_preco_venda].mean() if not df_com_venda.empty and col_preco_venda in df_com_venda.columns else 0
            
            # Preço médio de venda total: calculado sobre totais (para valorar estoque)
            if volume_vendido_total > 0:
                preco_medio_venda_total = dinheiro_recebido_total / volume_vendido_total
            else:
                preco_medio_venda_total = 0
            
            # Estoque final: pegar do último dia da simulação
            col_estoque = f'Estoque_Total_{trader}'
            if not df_filtrado.empty:
                ultimo_dia = df_filtrado.loc[df_filtrado['datetime'].idxmax()]
                estoque_final = ultimo_dia.get(col_estoque, 0) if col_estoque in ultimo_dia.index else 0
            else:
                estoque_final = 0
            
            # Valor do estoque final: estoque × preço médio de venda total
            if estoque_final > 0 and preco_medio_venda_total > 0:
                valor_estoque_final = estoque_final * preco_medio_venda_total
            else:
                valor_estoque_final = 0
            
            # Lucro verdadeiro: lucro líquido + valor do estoque final
            lucro_verdadeiro = lucro_total + valor_estoque_final
            
            # ROI usando lucro verdadeiro (inclui valor do estoque)
            if preco_pago_total > 0:
                roi_medio = (lucro_verdadeiro / preco_pago_total) * 100
            else:
                roi_medio = 0
            
            dados_agregados.append({
                'Trader': trader,
                'Cenario': cenario,
                'Volume_Total_Adquirido': volume_adquirido_total,
                'Total_Preco_Pago': preco_pago_total,
                'Volume_Total_Vendido': volume_vendido_total,
                'Total_Dinheiro_Recebido': dinheiro_recebido_total,
                'Lucro_Liquido': lucro_total,
                'ROI_Medio': roi_medio,
                'Preco_Medio_Compra': preco_compra_medio,
                'Preco_Medio_Venda': preco_venda_medio,  # Média diária (para gráficos de linha)
                'Preco_Medio_Venda_Total': preco_medio_venda_total,  # Calculado sobre totais (para valorar estoque)
                'Estoque_Final': estoque_final,
                'Valor_Estoque_Final': valor_estoque_final,
                'Lucro_Verdadeiro': lucro_verdadeiro
            })
    
    df_agregado = pd.DataFrame(dados_agregados)
    print(f"  Dados agregados: {len(df_agregado)} linhas (4 traders × 2 cenários)")
    return df_agregado


def grafico_traders_volume_adquirido(df_traders):
    """
    Gráfico 1: Volume Total Adquirido por Trader
    Compara volume total adquirido de cada trader entre os cenários.
    
    Args:
        df_traders: DataFrame com dados de traders
    """
    print("Gerando Gráfico: Volume Total Adquirido por Trader...")
    
    df_agregado = agregar_totais_por_trader(df_traders)
    
    # Preparar dados para gráfico
    traders = ['trader_1', 'trader_2', 'trader_3', 'trader_4']
    x = np.arange(len(traders))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Valores para cada cenário
    valores_c1 = [df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]['Volume_Total_Adquirido'].values[0] 
                  if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]) > 0 else 0
                  for t in traders]
    valores_c2 = [df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]['Volume_Total_Adquirido'].values[0] 
                  if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]) > 0 else 0
                  for t in traders]
    
    # Plotar barras
    bars1 = ax.bar(x - width/2, valores_c1, width, label='Cenário 1', color='#0066CC', alpha=0.9)
    bars2 = ax.bar(x + width/2, valores_c2, width, label='Cenário 2', color='#00AA44', alpha=0.9)
    
    # Adicionar valores no topo das barras
    for bars in [bars1, bars2]:
        for bar in bars:
            altura = bar.get_height()
            valor_formatado = f"{altura:,.0f}".replace(',', '.')
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                altura,
                valor_formatado,
                ha='center',
                va='bottom',
                fontsize=12,
                fontweight='bold'
            )
    
    ax.set_xlabel("Trader", fontsize=14)
    ax.set_ylabel("Volume Total Adquirido", fontsize=14)
    ax.set_title("Volume Total Adquirido por Trader (Cenário 1 vs. Cenário 2)", fontsize=16, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(traders)
    ax.legend(fontsize=14)
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'traders_volume_adquirido.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_traders_dinheiro_gasto_vs_arrecadado(df_traders):
    """
    Gráfico 2: Dinheiro Gasto vs. Dinheiro Arrecadado por Trader
    Compara dinheiro gasto e arrecadado de cada trader entre os cenários.
    
    Args:
        df_traders: DataFrame com dados de traders
    """
    print("Gerando Gráfico: Dinheiro Gasto vs. Arrecadado por Trader...")
    
    df_agregado = agregar_totais_por_trader(df_traders)
    
    traders = ['trader_1', 'trader_2', 'trader_3', 'trader_4']
    x = np.arange(len(traders))
    width = 0.35
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))
    
    # Subplot 1: Dinheiro Gasto
    valores_gasto_c1 = [df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]['Total_Preco_Pago'].values[0] 
                        if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]) > 0 else 0
                        for t in traders]
    valores_gasto_c2 = [df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]['Total_Preco_Pago'].values[0] 
                        if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]) > 0 else 0
                        for t in traders]
    
    bars1_gasto = ax1.bar(x - width/2, valores_gasto_c1, width, label='Cenário 1', color='#0066CC', alpha=0.9)
    bars2_gasto = ax1.bar(x + width/2, valores_gasto_c2, width, label='Cenário 2', color='#00AA44', alpha=0.9)
    
    for bars in [bars1_gasto, bars2_gasto]:
        for bar in bars:
            altura = bar.get_height()
            valor_formatado = formatar_valor_br(altura, casas_decimais=0)
            ax1.text(
                bar.get_x() + bar.get_width() / 2,
                altura,
                valor_formatado,
                ha='center',
                va='bottom',
                fontsize=13,
                fontweight='bold',
                rotation=90
            )
    
    ax1.set_xlabel("Trader", fontsize=14)
    ax1.set_ylabel("Dinheiro Gasto (R$)", fontsize=14)
    ax1.set_title("Total de Dinheiro Gasto por Trader", fontsize=14, fontweight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels(traders)
    ax1.legend(fontsize=14)
    ax1.grid(True, alpha=0.3, axis='y')
    
    # Subplot 2: Dinheiro Arrecadado
    valores_arrecadado_c1 = [df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]['Total_Dinheiro_Recebido'].values[0] 
                             if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]) > 0 else 0
                             for t in traders]
    valores_arrecadado_c2 = [df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]['Total_Dinheiro_Recebido'].values[0] 
                             if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]) > 0 else 0
                             for t in traders]
    
    bars1_arrec = ax2.bar(x - width/2, valores_arrecadado_c1, width, label='Cenário 1', color='#0066CC', alpha=0.9)
    bars2_arrec = ax2.bar(x + width/2, valores_arrecadado_c2, width, label='Cenário 2', color='#00AA44', alpha=0.9)
    
    for bars in [bars1_arrec, bars2_arrec]:
        for bar in bars:
            altura = bar.get_height()
            valor_formatado = formatar_valor_br(altura, casas_decimais=0)
            ax2.text(
                bar.get_x() + bar.get_width() / 2,
                altura,
                valor_formatado,
                ha='center',
                va='bottom',
                fontsize=13,
                fontweight='bold',
                rotation=90
            )
    
    ax2.set_xlabel("Trader", fontsize=14)
    ax2.set_ylabel("Dinheiro Arrecadado (R$)", fontsize=14)
    ax2.set_title("Total de Dinheiro Arrecadado por Trader", fontsize=14, fontweight='bold')
    ax2.set_xticks(x)
    ax2.set_xticklabels(traders)
    ax2.legend(fontsize=14)
    ax2.grid(True, alpha=0.3, axis='y')
    
    fig.suptitle("Dinheiro Gasto vs. Arrecadado por Trader (Cenário 1 vs. Cenário 2)", fontsize=16, fontweight='bold', y=1.02)
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'traders_dinheiro_gasto_arrecadado.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_traders_lucro_roi(df_traders):
    """
    Gráfico 3: Lucro Líquido + Valor Estoque e ROI por Trader
    Compara lucro líquido com valor do estoque empilhado (para trader_4) e ROI de cada trader entre os cenários.
    ROI é calculado usando lucro verdadeiro (inclui valor do estoque).
    
    Args:
        df_traders: DataFrame com dados de traders
    """
    print("Gerando Gráfico: Lucro Líquido + Valor Estoque e ROI por Trader...")
    
    df_agregado = agregar_totais_por_trader(df_traders)
    
    traders = ['trader_1', 'trader_2', 'trader_3', 'trader_4']
    x = np.arange(len(traders))
    width = 0.35
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 12))
    
    # Subplot 1: Lucro Líquido (com valor do estoque empilhado para trader_4)
    valores_lucro_c1 = [df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]['Lucro_Liquido'].values[0] 
                        if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]) > 0 else 0
                        for t in traders]
    valores_lucro_c2 = [df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]['Lucro_Liquido'].values[0] 
                        if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]) > 0 else 0
                        for t in traders]
    
    # Valores do estoque para empilhar (apenas trader_4)
    valores_estoque_c1 = []
    valores_estoque_c2 = []
    for t in traders:
        if t == 'trader_4':
            estoque_c1 = df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]['Valor_Estoque_Final'].values[0] if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]) > 0 else 0
            estoque_c2 = df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]['Valor_Estoque_Final'].values[0] if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]) > 0 else 0
            valores_estoque_c1.append(estoque_c1)
            valores_estoque_c2.append(estoque_c2)
        else:
            valores_estoque_c1.append(0)
            valores_estoque_c2.append(0)
    
    # Barras empilhadas: Lucro Líquido + Valor Estoque
    bars1_lucro = ax1.bar(x - width/2, valores_lucro_c1, width, label='Lucro Líquido - C1', color='#0066CC', alpha=0.9)
    bars1_estoque = ax1.bar(x - width/2, valores_estoque_c1, width, bottom=valores_lucro_c1, label='Valor Estoque - C1', color='#0066CC', alpha=0.6, hatch='//')
    
    bars2_lucro = ax1.bar(x + width/2, valores_lucro_c2, width, label='Lucro Líquido - C2', color='#00AA44', alpha=0.9)
    bars2_estoque = ax1.bar(x + width/2, valores_estoque_c2, width, bottom=valores_lucro_c2, label='Valor Estoque - C2', color='#00AA44', alpha=0.6, hatch='//')
    
    # Adicionar valores dentro das barras (centro vertical), em branco
    for i, (bar_lucro, bar_estoque, lucro, estoque) in enumerate(zip(bars1_lucro, bars1_estoque, valores_lucro_c1, valores_estoque_c1)):
        altura_total = lucro + estoque
        if altura_total != 0:
            valor_formatado = formatar_valor_br(altura_total, casas_decimais=0)
            # Calcular posição vertical: se lucro é negativo, ajustar
            if altura_total >= 0:
                pos_y = altura_total / 2
            else:
                pos_y = altura_total / 2
            ax1.text(
                bar_lucro.get_x() + bar_lucro.get_width() / 2,
                pos_y,
                valor_formatado,
                ha='center',
                va='center',
                fontsize=13,
                fontweight='bold',
                color='white'
            )
    
    for i, (bar_lucro, bar_estoque, lucro, estoque) in enumerate(zip(bars2_lucro, bars2_estoque, valores_lucro_c2, valores_estoque_c2)):
        altura_total = lucro + estoque
        if altura_total != 0:
            valor_formatado = formatar_valor_br(altura_total, casas_decimais=0)
            # Calcular posição vertical: se lucro é negativo, ajustar
            if altura_total >= 0:
                pos_y = altura_total / 2
            else:
                pos_y = altura_total / 2
            ax1.text(
                bar_lucro.get_x() + bar_lucro.get_width() / 2,
                pos_y,
                valor_formatado,
                ha='center',
                va='center',
                fontsize=13,
                fontweight='bold',
                color='white'
            )
    
    ax1.set_xlabel("Trader", fontsize=14)
    ax1.set_ylabel("Lucro (R$)", fontsize=14)
    ax1.set_title("Lucro Líquido + Valor Estoque por Trader", fontsize=14, fontweight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels(traders)
    ax1.legend(fontsize=14)
    ax1.grid(True, alpha=0.3, axis='y')
    ax1.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    
    # Subplot 2: ROI Médio (agora usando lucro verdadeiro que inclui estoque)
    valores_roi_c1 = [df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]['ROI_Medio'].values[0] 
                      if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]) > 0 else 0
                      for t in traders]
    valores_roi_c2 = [df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]['ROI_Medio'].values[0] 
                      if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]) > 0 else 0
                      for t in traders]
    
    bars1_roi = ax2.bar(x - width/2, valores_roi_c1, width, label='Cenário 1', color='#0066CC', alpha=0.9)
    bars2_roi = ax2.bar(x + width/2, valores_roi_c2, width, label='Cenário 2', color='#00AA44', alpha=0.9)
    
    for bars in [bars1_roi, bars2_roi]:
        for bar in bars:
            altura = bar.get_height()
            valor_formatado = f"{altura:.2f}%"
            # Colocar texto dentro da barra (centro vertical), em branco
            pos_y = altura / 2 if altura >= 0 else altura / 2
            ax2.text(
                bar.get_x() + bar.get_width() / 2,
                pos_y,
                valor_formatado,
                ha='center',
                va='center',
                fontsize=13,
                fontweight='bold',
                color='white'
            )
    
    ax2.set_xlabel("Trader", fontsize=14)
    ax2.set_ylabel("ROI (%)", fontsize=14)
    ax2.set_title("ROI por Trader (inclui valor do estoque)", fontsize=14, fontweight='bold')
    ax2.set_xticks(x)
    ax2.set_xticklabels(traders)
    ax2.legend(fontsize=14)
    ax2.grid(True, alpha=0.3, axis='y')
    ax2.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    
    fig.suptitle("Lucro Líquido + Valor Estoque e ROI por Trader (Cenário 1 vs. Cenário 2)", fontsize=16, fontweight='bold', y=1.02)
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'traders_lucro_roi.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_traders_precos_compra_venda(df_traders, janela_rolling=180):
    """
    Gráfico 4: Preços de Compra e Venda por Trader (Série Temporal)
    Mostra evolução temporal dos preços de compra e venda de cada trader.
    
    Args:
        df_traders: DataFrame com dados de traders
        janela_rolling: Número de dias para janela da média móvel (padrão: 180)
    """
    print("Gerando Gráfico: Preços de Compra e Venda por Trader (Série Temporal)...")
    
    traders = ['trader_1', 'trader_2', 'trader_3', 'trader_4']
    fig, axes = plt.subplots(2, 2, figsize=(20, 12))
    axes = axes.flatten()
    
    # Aplicar média móvel ao preço internacional
    df_preco_internacional = aplicar_rolling_average(
        df_traders, 
        janela=janela_rolling,
        colunas=['Preco_Internacional']
    )
    
    for idx, trader in enumerate(traders):
        ax = axes[idx]
        
        col_preco_compra = f'Preco_Medio_Compra_{trader}'
        col_preco_venda = f'Preco_Medio_Venda_{trader}'
        col_volume_compra = f'Volume_Total_Adquirido_{trader}'
        col_volume_venda = f'Volume_Total_Vendido_{trader}'
        
        # Filtrar dados: apenas dias com volume > 0
        df_com_compra = df_traders[df_traders[col_volume_compra] > 0].copy() if col_volume_compra in df_traders.columns else pd.DataFrame()
        df_com_venda = df_traders[df_traders[col_volume_venda] > 0].copy() if col_volume_venda in df_traders.columns else pd.DataFrame()
        
        # Aplicar estatísticas para preço de compra
        if not df_com_compra.empty and col_preco_compra in df_com_compra.columns:
            df_compra_plot = aplicar_rolling_stats(
                df_com_compra,
                janela=janela_rolling,
                colunas=[col_preco_compra]
            )
            
            # Plotar preço de compra para cada cenário
            for cenario in df_compra_plot['Cenario'].unique():
                df_cenario = df_compra_plot[df_compra_plot['Cenario'] == cenario].dropna(subset=[f'{col_preco_compra}_Rolling'])
                cor = '#0066CC' if cenario == 'Cenario_1' else '#00AA44'
                
                # Sombra
                ax.fill_between(
                    df_cenario['datetime'],
                    df_cenario[f'{col_preco_compra}_Lower'],
                    df_cenario[f'{col_preco_compra}_Upper'],
                    color=cor,
                    alpha=0.15,
                    label=None
                )
                
                # Linha
                ax.plot(
                    df_cenario['datetime'],
                    df_cenario[f'{col_preco_compra}_Rolling'],
                    color=cor,
                    linewidth=2,
                    linestyle='-',
                    label=f'Preço Compra - {cenario}',
                    alpha=0.9
                )
        
        # Aplicar estatísticas para preço de venda
        if not df_com_venda.empty and col_preco_venda in df_com_venda.columns:
            df_venda_plot = aplicar_rolling_stats(
                df_com_venda,
                janela=janela_rolling,
                colunas=[col_preco_venda]
            )
            
            # Plotar preço de venda para cada cenário
            for cenario in df_venda_plot['Cenario'].unique():
                df_cenario = df_venda_plot[df_venda_plot['Cenario'] == cenario].dropna(subset=[f'{col_preco_venda}_Rolling'])
                cor = '#CC0066' if cenario == 'Cenario_1' else '#FFAA00'
                
                # Sombra
                ax.fill_between(
                    df_cenario['datetime'],
                    df_cenario[f'{col_preco_venda}_Lower'],
                    df_cenario[f'{col_preco_venda}_Upper'],
                    color=cor,
                    alpha=0.15,
                    label=None
                )
                
                # Linha
                ax.plot(
                    df_cenario['datetime'],
                    df_cenario[f'{col_preco_venda}_Rolling'],
                    color=cor,
                    linewidth=2,
                    linestyle='--',
                    label=f'Preço Venda - {cenario}',
                    alpha=0.9
                )
        
        # Plotar preço internacional (usar apenas Cenário 1)
        df_preco_int = df_preco_internacional[df_preco_internacional['Cenario'] == 'Cenario_1'][['datetime', 'Preco_Internacional_Rolling']].copy()
        df_preco_int = df_preco_int.dropna(subset=['Preco_Internacional_Rolling'])
        ax.plot(
            df_preco_int['datetime'],
            df_preco_int['Preco_Internacional_Rolling'],
            color='#000000',
            linewidth=2,
            linestyle=':',
            label='Preço Internacional (Benchmark)',
            alpha=0.9
        )
        
        ax.set_xlabel("Tempo", fontsize=12)
        ax.set_ylabel("Preço (R$)", fontsize=12)
        ax.set_title(f"{trader.replace('_', ' ').title()}", fontsize=14, fontweight='bold')
        ax.legend(fontsize=12, loc='upper left')
        ax.grid(True, alpha=0.3)
    
    fig.suptitle(f"Preços de Compra e Venda por Trader - Média Móvel ({janela_rolling} dias)", fontsize=16, fontweight='bold', y=0.995)
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'traders_precos_compra_venda.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_traders_comparativo_precos_medios(df_traders):
    """
    Gráfico 5: Comparativo de Preços Médios por Trader
    Compara preços médios de compra e venda de cada trader entre os cenários.
    
    Args:
        df_traders: DataFrame com dados de traders
    """
    print("Gerando Gráfico: Comparativo de Preços Médios por Trader...")
    
    df_agregado = agregar_totais_por_trader(df_traders)
    
    # Calcular preço internacional médio
    preco_int_medio = df_traders['Preco_Internacional'].mean()
    
    traders = ['trader_1', 'trader_2', 'trader_3', 'trader_4']
    x = np.arange(len(traders))
    width = 0.2
    
    fig, ax = plt.subplots(figsize=(16, 8))
    
    # Preparar dados
    compra_c1 = [df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]['Preco_Medio_Compra'].values[0] 
                 if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]) > 0 else 0
                 for t in traders]
    compra_c2 = [df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]['Preco_Medio_Compra'].values[0] 
                 if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]) > 0 else 0
                 for t in traders]
    venda_c1 = [df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]['Preco_Medio_Venda'].values[0] 
                if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_1')]) > 0 else 0
                for t in traders]
    venda_c2 = [df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]['Preco_Medio_Venda'].values[0] 
                if len(df_agregado[(df_agregado['Trader'] == t) & (df_agregado['Cenario'] == 'Cenario_2')]) > 0 else 0
                for t in traders]
    
    # Plotar barras
    bars1 = ax.bar(x - 1.5*width, compra_c1, width, label='Compra - C1', color='#0066CC', alpha=0.9)
    bars2 = ax.bar(x - 0.5*width, compra_c2, width, label='Compra - C2', color='#00AA44', alpha=0.9)
    bars3 = ax.bar(x + 0.5*width, venda_c1, width, label='Venda - C1', color='#CC0066', alpha=0.9)
    bars4 = ax.bar(x + 1.5*width, venda_c2, width, label='Venda - C2', color='#FFAA00', alpha=0.9)
    
    # Adicionar valores dentro das barras (centro vertical), em branco, com fonte maior
    for bars in [bars1, bars2, bars3, bars4]:
        for bar in bars:
            altura = bar.get_height()
            if altura > 0:
                valor_formatado = formatar_valor_br(altura, casas_decimais=2)
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    altura / 2,  # Centro vertical da barra
                    valor_formatado,
                    ha='center',
                    va='center',
                    fontsize=13,  # Pelo menos 6 pontos maior que 7
                    fontweight='bold',
                    color='white'
                )
    
    # Linha de referência para preço internacional
    ax.axhline(y=preco_int_medio, color='#000000', linestyle='--', linewidth=2, label=f'Preço Internacional Médio ({formatar_valor_br(preco_int_medio, casas_decimais=2)})', alpha=0.7)
    
    ax.set_xlabel("Trader", fontsize=14)
    ax.set_ylabel("Preço (R$)", fontsize=14)
    ax.set_title("Comparativo de Preços Médios de Compra e Venda por Trader", fontsize=16, fontweight='bold')
    ax.set_xticks(x)
    # Simplificar labels: apenas números (1, 2, 3, 4) em vez de trader_1, trader_2, etc.
    traders_labels = [t.replace('trader_', '') for t in traders]
    ax.set_xticklabels(traders_labels)
    ax.legend(fontsize=14, loc='lower left')
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'traders_precos_medios_comparativo.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_traders_lucro_verdadeiro(df_traders):
    """
    Gráfico: Comparativo Lucro Líquido vs Lucro Verdadeiro
    Compara lucro líquido e lucro verdadeiro (incluindo valor do estoque) para traders com estoque.
    Mostra apenas traders/cenários onde Estoque_Final > 0.
    
    Args:
        df_traders: DataFrame com dados de traders
    """
    print("Gerando Gráfico: Comparativo Lucro Líquido vs Lucro Verdadeiro...")
    
    df_agregado = agregar_totais_por_trader(df_traders)
    
    # Filtrar apenas traders/cenários com estoque > 0
    df_com_estoque = df_agregado[df_agregado['Estoque_Final'] > 0].copy()
    
    if df_com_estoque.empty:
        print("  Aviso: Nenhum trader com estoque final. Gráfico não será gerado.")
        return
    
    # Obter traders únicos que têm estoque
    traders_com_estoque = df_com_estoque['Trader'].unique()
    x = np.arange(len(traders_com_estoque))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Preparar dados
    valores_lucro_liquido_c1 = []
    valores_lucro_liquido_c2 = []
    valores_lucro_verdadeiro_c1 = []
    valores_lucro_verdadeiro_c2 = []
    labels = []
    
    for trader in traders_com_estoque:
        df_trader = df_com_estoque[df_com_estoque['Trader'] == trader]
        labels.append(trader)
        
        c1 = df_trader[df_trader['Cenario'] == 'Cenario_1']
        c2 = df_trader[df_trader['Cenario'] == 'Cenario_2']
        
        valores_lucro_liquido_c1.append(c1['Lucro_Liquido'].values[0] if len(c1) > 0 else 0)
        valores_lucro_liquido_c2.append(c2['Lucro_Liquido'].values[0] if len(c2) > 0 else 0)
        valores_lucro_verdadeiro_c1.append(c1['Lucro_Verdadeiro'].values[0] if len(c1) > 0 else 0)
        valores_lucro_verdadeiro_c2.append(c2['Lucro_Verdadeiro'].values[0] if len(c2) > 0 else 0)
    
    # Plotar barras agrupadas: Lucro Líquido e Lucro Verdadeiro lado a lado
    x_pos = np.arange(len(traders_com_estoque))
    x1 = x_pos - width/2 - width/4
    x2 = x_pos - width/4
    x3 = x_pos + width/4
    x4 = x_pos + width/2 + width/4
    
    bars1 = ax.bar(x1, valores_lucro_liquido_c1, width/2, label='Lucro Líquido - C1', color='#0066CC', alpha=0.9)
    bars2 = ax.bar(x2, valores_lucro_verdadeiro_c1, width/2, label='Lucro Verdadeiro - C1', color='#0066CC', alpha=0.6, hatch='//')
    bars3 = ax.bar(x3, valores_lucro_liquido_c2, width/2, label='Lucro Líquido - C2', color='#00AA44', alpha=0.9)
    bars4 = ax.bar(x4, valores_lucro_verdadeiro_c2, width/2, label='Lucro Verdadeiro - C2', color='#00AA44', alpha=0.6, hatch='//')
    
    # Adicionar valores no topo das barras
    for bars in [bars1, bars2, bars3, bars4]:
        for bar in bars:
            altura = bar.get_height()
            valor_formatado = formatar_valor_br(altura, casas_decimais=0)
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                altura,
                valor_formatado,
                ha='center',
                va='bottom' if altura >= 0 else 'top',
                fontsize=13,
                fontweight='bold',
                rotation=90
            )
    
    ax.set_xlabel("Trader", fontsize=14)
    ax.set_ylabel("Lucro (R$)", fontsize=14)
    ax.set_title("Comparativo: Lucro Líquido vs Lucro Verdadeiro (inclui estoque)", fontsize=16, fontweight='bold')
    ax.set_xticks(x_pos)
    ax.set_xticklabels(labels)
    ax.legend(fontsize=14, loc='upper left')
    ax.grid(True, alpha=0.3, axis='y')
    ax.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'traders_lucro_verdadeiro.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_b1_volume_total_mercado(df_consumidores_portos, df_traders):
    """
    Gráfico de Barras Agrupado: Volume Total de Mercado (Doméstico vs. Exportação)
    Compara o volume total de milho que foi para o mercado interno vs. mercado externo nos dois cenários.
    Inclui também o estoque final do trader_4 (governo) no Cenário 2.
    
    Args:
        df_consumidores_portos: DataFrame com dados de consumidores/portos/governo
        df_traders: DataFrame com dados de traders
    """
    print("Gerando Gráfico b-1: Volume Total de Mercado (Doméstico vs. Exportação)...")
    
    # Calcular totais por cenário
    dados_agregados = []
    
    for cenario in ['Cenario_1', 'Cenario_2']:
        df_cenario = df_consumidores_portos[df_consumidores_portos['Cenario'] == cenario]
        
        # Soma todas as linhas (todos os dias) da simulação para obter totais
        # .sum() ignora NaN automaticamente e soma todos os valores numéricos
        volume_consumido = df_cenario['Volume_Total_Consumido'].sum()
        volume_exportado = df_cenario['Volume_Total_Exportado'].sum()
        
        # Calcular estoque final do trader_4 (apenas no Cenário 2)
        estoque_final = 0
        if cenario == 'Cenario_2':
            df_cenario_traders = df_traders[df_traders['Cenario'] == 'Cenario_2']
            col_estoque = 'Estoque_Total_trader_4'
            if col_estoque in df_cenario_traders.columns and len(df_cenario_traders) > 0:
                estoque_final = df_cenario_traders[col_estoque].iloc[-1]
                if pd.isna(estoque_final) or estoque_final < 0:
                    estoque_final = 0
        
        dados_agregados.append({
            'Cenario': cenario,
            'Volume_Consumido': volume_consumido,
            'Volume_Exportado': volume_exportado,
            'Estoque_Final': estoque_final
        })
    
    # Preparar dados para gráfico de barras agrupadas
    categorias = ['Volume Consumido', 'Volume Exportado']
    x = np.arange(len(categorias))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Cores para cada cenário
    cores = {
        'Cenario_1': '#0066CC',  # Azul forte
        'Cenario_2': '#00AA44'   # Verde forte
    }
    cor_estoque = '#FFAA00'  # Laranja para estoque
    
    # Valores para cada cenário
    valores_c1 = [
        dados_agregados[0]['Volume_Consumido'],
        dados_agregados[0]['Volume_Exportado']
    ]
    valores_c2 = [
        dados_agregados[1]['Volume_Consumido'],
        dados_agregados[1]['Volume_Exportado']
    ]
    estoque_c2 = dados_agregados[1]['Estoque_Final']
    
    # Calcular volumes totais para percentuais
    volume_total_c1 = valores_c1[0] + valores_c1[1]
    volume_total_c2 = valores_c2[0] + valores_c2[1] + estoque_c2
    
    # Calcular percentuais
    percentuais_c1 = [
        (valores_c1[0] / volume_total_c1 * 100) if volume_total_c1 > 0 else 0,
        (valores_c1[1] / volume_total_c1 * 100) if volume_total_c1 > 0 else 0
    ]
    percentuais_c2 = [
        (valores_c2[0] / volume_total_c2 * 100) if volume_total_c2 > 0 else 0,
        (valores_c2[1] / volume_total_c2 * 100) if volume_total_c2 > 0 else 0
    ]
    percentual_estoque_c2 = (estoque_c2 / volume_total_c2 * 100) if volume_total_c2 > 0 and estoque_c2 > 0 else 0
    
    # Plotar barras principais
    bars1 = ax.bar(x - width/2, valores_c1, width, label='Cenário 1', color=cores['Cenario_1'], alpha=0.9)
    bars2 = ax.bar(x + width/2, valores_c2, width, label='Cenário 2', color=cores['Cenario_2'], alpha=0.9)
    
    # Adicionar valores absolutos em branco dentro das barras principais
    for i, (bar, valor, percentual) in enumerate(zip(bars1, valores_c1, percentuais_c1)):
        if valor > 0:
            valor_formatado = f"{valor:,.0f}".replace(',', '.')
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                valor / 2,
                valor_formatado,
                ha='center',
                va='center',
                fontsize=12,
                fontweight='bold',
                color='white'
            )
            # Adicionar percentual abaixo do valor absoluto
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                valor * 0.15,
                f"({percentual:.1f}%)",
                ha='center',
                va='center',
                fontsize=13,
                fontweight='bold',
                color='white',
                style='italic'
            )
    
    for i, (bar, valor, percentual) in enumerate(zip(bars2, valores_c2, percentuais_c2)):
        if valor > 0:
            valor_formatado = f"{valor:,.0f}".replace(',', '.')
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                valor / 2,
                valor_formatado,
                ha='center',
                va='center',
                fontsize=12,
                fontweight='bold',
                color='white'
            )
            # Adicionar percentual abaixo do valor absoluto
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                valor * 0.15,
                f"({percentual:.1f}%)",
                ha='center',
                va='center',
                fontsize=13,
                fontweight='bold',
                color='white',
                style='italic'
            )
    
    # Adicionar barra de estoque final acima da barra de volume consumido no C2
    if estoque_c2 > 0:
        # Posição x da barra de volume consumido no C2
        x_estoque = x[0] + width/2  # x[0] é a posição de "Volume Consumido"
        # Altura base é o topo da barra de volume consumido
        altura_base = valores_c2[0]
        # Plotar barra de estoque empilhada acima
        bar_estoque = ax.bar(x_estoque, estoque_c2, width, bottom=altura_base, 
                            label='Estoque Final Gov (C2)', color=cor_estoque, alpha=0.9)
        
        # Adicionar valor absoluto e percentual acima da barra de estoque
        valor_estoque_formatado = f"{estoque_c2:,.0f}".replace(',', '.')
        altura_total_estoque = altura_base + estoque_c2
        
        # Valor absoluto acima da barra de estoque
        ax.text(
            x_estoque,
            altura_total_estoque + altura_total_estoque * 0.02,  # 2% acima do topo da barra
            valor_estoque_formatado,
            ha='center',
            va='bottom',
            fontsize=12,
            fontweight='bold',
            color='black'
        )
        # Percentual um pouco mais acima do valor absoluto
        ax.text(
            x_estoque,
            altura_total_estoque + altura_total_estoque * 0.05,  # 5% acima do topo da barra
            f"({percentual_estoque_c2:.1f}%)",
            ha='center',
            va='bottom',
            fontsize=11,
            fontweight='bold',
            color='black',
            style='italic'
        )
    
    ax.set_xlabel("Categoria", fontsize=14)
    ax.set_ylabel("Volume Total (UV)", fontsize=14)
    ax.set_title("Comparativo de Volume Total de Mercado (C1 vs. C2)", fontsize=16, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(categorias)
    ax.legend(fontsize=14)
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'b-1_volume_total_mercado.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_b2_preco_medio_consumidor(df_consumidores_portos):
    """
    Gráfico de Barras Simples: Preço Médio Pago pelo Consumidor
    Mostra o impacto da intervenção no preço médio final pago pelo mercado interno.
    
    Args:
        df_consumidores_portos: DataFrame com dados de consumidores/portos/governo
    """
    print("Gerando Gráfico b-2: Preço Médio Pago pelo Consumidor...")
    
    # Calcular preço médio ponderado por cenário
    dados_agregados = []
    
    for cenario in ['Cenario_1', 'Cenario_2']:
        df_cenario = df_consumidores_portos[df_consumidores_portos['Cenario'] == cenario]
        
        # Soma todas as linhas (todos os dias) da simulação para obter totais
        # .sum() ignora NaN automaticamente e soma todos os valores numéricos
        valor_total_pago = df_cenario['Valor_Total_Pago_Consumidores'].sum()
        volume_total_consumido = df_cenario['Volume_Total_Consumido'].sum()
        
        # Verificar se há dados válidos
        num_linhas = len(df_cenario)
        num_linhas_com_volume = len(df_cenario[df_cenario['Volume_Total_Consumido'] > 0])
        
        if volume_total_consumido > 0:
            preco_medio = valor_total_pago / volume_total_consumido
        else:
            preco_medio = 0
        
        # Log para debug (opcional, pode ser removido depois)
        print(f"  {cenario}: {num_linhas} dias, {num_linhas_com_volume} dias com volume > 0")
        print(f"    Volume total: {volume_total_consumido:,.2f}, Valor total: {valor_total_pago:,.2f}, Preço médio: {preco_medio:.3f}")
        
        dados_agregados.append({
            'Cenario': cenario,
            'Preco_Medio': preco_medio
        })
    
    # Preparar dados para gráfico de barras simples
    cenarios = ['Cenário 1', 'Cenário 2']
    valores = [dados_agregados[0]['Preco_Medio'], dados_agregados[1]['Preco_Medio']]
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Cores para cada cenário
    cores = ['#0066CC', '#00AA44']
    
    # Plotar barras
    bars = ax.bar(cenarios, valores, color=cores, alpha=0.9)
    
    # Adicionar valores no topo das barras
    for bar, valor in zip(bars, valores):
        valor_formatado = formatar_valor_br(valor, casas_decimais=3)
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            valor_formatado,
            ha='center',
            va='bottom',
            fontsize=13,
            fontweight='bold'
        )
    
    ax.set_ylabel("Preço Médio (UM)", fontsize=14)
    ax.set_title("Preço Médio Pago pelo Consumidor Doméstico (C1 vs. C2)", fontsize=16, fontweight='bold')
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'b-2_preco_medio_consumidor.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_b2b_preco_medio_consumidores_portos(df_consumidores_portos):
    """
    Gráfico de Barras Agrupadas: Preço Médio Pago por Consumidores e Portos
    Mostra o preço médio pago por consumidores e portos em ambos os cenários.
    
    Args:
        df_consumidores_portos: DataFrame com dados de consumidores/portos/governo
    """
    print("Gerando Gráfico b-2b: Preço Médio Consumidores e Portos...")
    
    # Calcular preço médio ponderado por cenário
    dados_agregados = []
    
    for cenario in ['Cenario_1', 'Cenario_2']:
        df_cenario = df_consumidores_portos[df_consumidores_portos['Cenario'] == cenario]
        
        # Preço médio consumidores
        valor_total_pago_consumidores = df_cenario['Valor_Total_Pago_Consumidores'].sum()
        volume_total_consumido = df_cenario['Volume_Total_Consumido'].sum()
        
        if volume_total_consumido > 0:
            preco_medio_consumidores = valor_total_pago_consumidores / volume_total_consumido
        else:
            preco_medio_consumidores = 0
        
        # Preço médio portos
        valor_total_pago_portos = df_cenario['Valor_Total_Pago_Portos'].sum()
        volume_total_exportado = df_cenario['Volume_Total_Exportado'].sum()
        
        if volume_total_exportado > 0:
            preco_medio_portos = valor_total_pago_portos / volume_total_exportado
        else:
            preco_medio_portos = 0
        
        dados_agregados.append({
            'Cenario': cenario,
            'Preco_Medio_Consumidores': preco_medio_consumidores,
            'Preco_Medio_Portos': preco_medio_portos
        })
    
    # Preparar dados para gráfico de barras agrupadas
    cenarios = ['Cenário 1', 'Cenário 2']
    precos_consumidores = [dados_agregados[0]['Preco_Medio_Consumidores'], dados_agregados[1]['Preco_Medio_Consumidores']]
    precos_portos = [dados_agregados[0]['Preco_Medio_Portos'], dados_agregados[1]['Preco_Medio_Portos']]
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Posições das barras
    x = np.arange(len(cenarios))
    width = 0.35  # Largura das barras
    
    # Cores
    cor_consumidores_c1 = '#0066CC'  # Azul
    cor_consumidores_c2 = '#00AA44'  # Verde
    cor_portos_c1 = '#CC0066'  # Magenta
    cor_portos_c2 = '#FFAA00'  # Laranja
    
    # Plotar barras agrupadas - criar barras individuais para cada cenário para ter controle sobre as cores
    bars_consumidores_c1 = ax.bar(x[0] - width/2, precos_consumidores[0], width, color=cor_consumidores_c1, alpha=0.9)
    bars_consumidores_c2 = ax.bar(x[1] - width/2, precos_consumidores[1], width, color=cor_consumidores_c2, alpha=0.9)
    bars_portos_c1 = ax.bar(x[0] + width/2, precos_portos[0], width, color=cor_portos_c1, alpha=0.9)
    bars_portos_c2 = ax.bar(x[1] + width/2, precos_portos[1], width, color=cor_portos_c2, alpha=0.9)
    
    # Agrupar barras para facilitar iteração
    bars_consumidores = [bars_consumidores_c1[0], bars_consumidores_c2[0]]
    bars_portos = [bars_portos_c1[0], bars_portos_c2[0]]
    
    # Adicionar valores no topo das barras
    for i, (bar_c, bar_p) in enumerate(zip(bars_consumidores, bars_portos)):
        # Valor consumidores
        if precos_consumidores[i] > 0:
            valor_formatado = formatar_valor_br(precos_consumidores[i], casas_decimais=3)
            ax.text(
                bar_c.get_x() + bar_c.get_width() / 2,
                bar_c.get_height(),
                valor_formatado,
                ha='center',
                va='bottom',
                fontsize=11,
                fontweight='bold'
            )
        # Valor portos
        if precos_portos[i] > 0:
            valor_formatado = formatar_valor_br(precos_portos[i], casas_decimais=3)
            ax.text(
                bar_p.get_x() + bar_p.get_width() / 2,
                bar_p.get_height(),
                valor_formatado,
                ha='center',
                va='bottom',
                fontsize=11,
                fontweight='bold'
            )
    
    ax.set_xlabel("Cenário", fontsize=14)
    ax.set_ylabel("Preço Médio (UM)", fontsize=14)
    ax.set_title("Preço Médio Pago por Consumidores e Portos (C1 vs. C2)", fontsize=16, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(cenarios)
    
    # Criar legenda manual com todas as cores
    legend_elements = [
        Patch(facecolor=cor_consumidores_c1, alpha=0.9, label='Consumidores - C1'),
        Patch(facecolor=cor_consumidores_c2, alpha=0.9, label='Consumidores - C2'),
        Patch(facecolor=cor_portos_c1, alpha=0.9, label='Portos - C1'),
        Patch(facecolor=cor_portos_c2, alpha=0.9, label='Portos - C2')
    ]
    ax.legend(handles=legend_elements, fontsize=12, loc='lower right')
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'b-2b_preco_medio_consumidores_portos.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_b3_lucro_total_traders_privados(df_traders):
    """
    Gráfico de Barras Agrupado: Lucro Total dos Traders Privados
    Compara o lucro total agregado dos 3 traders privados nos dois cenários.
    
    Args:
        df_traders: DataFrame com dados de traders
    """
    print("Gerando Gráfico b-3: Lucro Total dos Traders Privados...")
    
    # Calcular lucro total por trader e cenário
    traders_privados = ['trader_1', 'trader_2', 'trader_3']
    dados_agregados = []
    
    for cenario in ['Cenario_1', 'Cenario_2']:
        df_cenario = df_traders[df_traders['Cenario'] == cenario]
        
        for trader in traders_privados:
            col_lucro = f'Lucro_Liquido_{trader}'
            if col_lucro in df_cenario.columns:
                lucro_total = df_cenario[col_lucro].sum()
            else:
                lucro_total = 0
            
            dados_agregados.append({
                'Cenario': cenario,
                'Trader': trader,
                'Lucro_Total': lucro_total
            })
    
    # Preparar dados para gráfico de barras agrupadas
    x = np.arange(len(traders_privados))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Organizar valores por trader e cenário
    valores_c1 = []
    valores_c2 = []
    
    for trader in traders_privados:
        # Buscar lucro do trader no C1
        lucro_c1 = next((d['Lucro_Total'] for d in dados_agregados if d['Cenario'] == 'Cenario_1' and d['Trader'] == trader), 0)
        # Buscar lucro do trader no C2
        lucro_c2 = next((d['Lucro_Total'] for d in dados_agregados if d['Cenario'] == 'Cenario_2' and d['Trader'] == trader), 0)
        
        valores_c1.append(lucro_c1)
        valores_c2.append(lucro_c2)
    
    # Plotar barras
    bars1 = ax.bar(x - width/2, valores_c1, width, label='Cenário 1', color='#0066CC', alpha=0.9)
    bars2 = ax.bar(x + width/2, valores_c2, width, label='Cenário 2', color='#00AA44', alpha=0.9)
    
    # Adicionar valores no topo das barras
    for bars in [bars1, bars2]:
        for bar in bars:
            altura = bar.get_height()
            valor_formatado = formatar_valor_br(altura, casas_decimais=0)
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                altura,
                valor_formatado,
                ha='center',
                va='bottom' if altura >= 0 else 'top',
                fontsize=12,
                fontweight='bold',
                rotation=90
            )
    
    ax.set_xlabel("Trader", fontsize=14)
    ax.set_ylabel("Lucro Total (UM)", fontsize=14)
    ax.set_title("Comparativo de Lucro Total dos Traders Privados (C1 vs. C2)", fontsize=16, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(traders_privados)
    ax.legend(fontsize=14)
    ax.grid(True, alpha=0.3, axis='y')
    ax.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'b-3_lucro_total_traders_privados.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_b4_ganho_total_governo(df_consumidores_portos, df_traders):
    """
    Gráfico de Barras Simples: "Ganho" Total do Governo
    Compara o balanço financeiro total da entidade "Governo" nos dois cenários.
    
    Args:
        df_consumidores_portos: DataFrame com dados de consumidores/portos/governo
        df_traders: DataFrame com dados de traders
    """
    print("Gerando Gráfico b-4: Ganho Total do Governo...")
    
    # Calcular ganho total por cenário
    ganhos = []
    
    for cenario in ['Cenario_1', 'Cenario_2']:
        df_cenario_cp = df_consumidores_portos[df_consumidores_portos['Cenario'] == cenario]
        df_cenario_traders = df_traders[df_traders['Cenario'] == cenario]
        
        # Impostos
        impostos = df_cenario_cp['TaxRevenue'].sum()
        
        if cenario == 'Cenario_1':
            # C1: apenas impostos
            ganho_total = impostos
            lucro_gov_trader = 0
            valor_estoque_final = 0
        else:
            # C2: impostos + lucro trader_4 + valor estoque final
            # Lucro do trader_4 (governo trader)
            col_lucro = 'Lucro_Liquido_trader_4'
            if col_lucro in df_cenario_traders.columns:
                lucro_gov_trader = df_cenario_traders[col_lucro].sum()
            else:
                lucro_gov_trader = 0
            
            # Valor do estoque final do trader_4
            col_estoque = 'Estoque_Total_trader_4'
            col_preco_pago = 'Total_Preco_Pago_trader_4'
            col_volume_adquirido = 'Volume_Total_Adquirido_trader_4'
            
            if col_estoque in df_cenario_traders.columns:
                # Pegar último valor de estoque (último dia da simulação)
                if len(df_cenario_traders) > 0:
                    estoque_final = df_cenario_traders[col_estoque].iloc[-1]
                    if pd.isna(estoque_final) or estoque_final < 0:
                        estoque_final = 0
                else:
                    estoque_final = 0
                
                # Calcular preço médio de compra
                total_preco_pago = df_cenario_traders[col_preco_pago].sum() if col_preco_pago in df_cenario_traders.columns else 0
                total_volume_adquirido = df_cenario_traders[col_volume_adquirido].sum() if col_volume_adquirido in df_cenario_traders.columns else 0
                
                if total_volume_adquirido > 0:
                    preco_medio_compra = total_preco_pago / total_volume_adquirido
                else:
                    preco_medio_compra = 0
                
                valor_estoque_final = estoque_final * preco_medio_compra
            else:
                valor_estoque_final = 0
            
            ganho_total = impostos + lucro_gov_trader + valor_estoque_final
        
        ganhos.append({
            'Cenario': cenario,
            'Ganho_Total': ganho_total,
            'Impostos': impostos,
            'Lucro_Gov_Trader': lucro_gov_trader if cenario == 'Cenario_2' else 0,
            'Valor_Estoque_Final': valor_estoque_final if cenario == 'Cenario_2' else 0
        })
    
    # Preparar dados para gráfico de barras simples
    cenarios = ['Cenário 1', 'Cenário 2']
    valores = [ganhos[0]['Ganho_Total'], ganhos[1]['Ganho_Total']]
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Cores para cada cenário
    cores = ['#0066CC', '#00AA44']
    
    # Plotar barras
    bars = ax.bar(cenarios, valores, color=cores, alpha=0.9)
    
    # Adicionar valores no topo das barras
    for bar, valor in zip(bars, valores):
        valor_formatado = formatar_valor_br(valor, casas_decimais=0)
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            valor_formatado,
            ha='center',
            va='bottom',
            fontsize=13,
            fontweight='bold'
        )
    
    ax.set_ylabel("Valor Total (UM)", fontsize=14)
    ax.set_title("Balanço Governamental Total (C1 vs. C2)", fontsize=16, fontweight='bold')
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'b-4_ganho_total_governo.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_b5_composicao_ganho_governo_c2(df_consumidores_portos, df_traders):
    """
    Gráfico de Barras Empilhadas: Composição do Balanço Governamental (C1 vs. C2)
    Mostra a composição do "Ganho" do Governo nos dois cenários para comparação.
    
    Args:
        df_consumidores_portos: DataFrame com dados de consumidores/portos/governo
        df_traders: DataFrame com dados de traders
    """
    print("Gerando Gráfico b-5: Composição do Balanço Governamental (C1 vs. C2)...")
    
    # Calcular componentes do ganho para ambos os cenários
    dados_cenarios = []
    
    for cenario in ['Cenario_1', 'Cenario_2']:
        df_cenario_cp = df_consumidores_portos[df_consumidores_portos['Cenario'] == cenario]
        df_cenario_traders = df_traders[df_traders['Cenario'] == cenario]
        
        # Impostos
        impostos = df_cenario_cp['TaxRevenue'].sum()
        
        if cenario == 'Cenario_1':
            # C1: apenas impostos
            lucro_gov_trader = 0
            valor_estoque_final = 0
        else:
            # C2: impostos + lucro trader_4 + valor estoque final
            # Lucro do trader_4 (governo trader)
            col_lucro = 'Lucro_Liquido_trader_4'
            if col_lucro in df_cenario_traders.columns:
                lucro_gov_trader = df_cenario_traders[col_lucro].sum()
            else:
                lucro_gov_trader = 0
            
            # Valor do estoque final do trader_4
            col_estoque = 'Estoque_Total_trader_4'
            col_preco_pago = 'Total_Preco_Pago_trader_4'
            col_volume_adquirido = 'Volume_Total_Adquirido_trader_4'
            
            if col_estoque in df_cenario_traders.columns:
                # Pegar último valor de estoque (último dia da simulação)
                if len(df_cenario_traders) > 0:
                    estoque_final = df_cenario_traders[col_estoque].iloc[-1]
                    if pd.isna(estoque_final) or estoque_final < 0:
                        estoque_final = 0
                else:
                    estoque_final = 0
                
                # Calcular preço médio de compra
                total_preco_pago = df_cenario_traders[col_preco_pago].sum() if col_preco_pago in df_cenario_traders.columns else 0
                total_volume_adquirido = df_cenario_traders[col_volume_adquirido].sum() if col_volume_adquirido in df_cenario_traders.columns else 0
                
                if total_volume_adquirido > 0:
                    preco_medio_compra = total_preco_pago / total_volume_adquirido
                else:
                    preco_medio_compra = 0
                
                valor_estoque_final = estoque_final * preco_medio_compra
            else:
                valor_estoque_final = 0
        
        dados_cenarios.append({
            'Cenario': cenario,
            'Impostos': impostos,
            'Lucro_Gov_Trader': lucro_gov_trader,
            'Valor_Estoque_Final': valor_estoque_final
        })
    
    # Preparar dados para gráfico de barras empilhadas
    componentes = ['Impostos', 'Lucro Gov Trader', 'Valor Estoque Final']
    cores = ['#0066CC', '#00AA44', '#FFAA00']  # Azul, Verde, Laranja
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Posições das barras
    x_pos = np.arange(2)
    cenarios_labels = ['Cenário 1', 'Cenário 2']
    width = 0.6
    
    # Plotar barras empilhadas para cada cenário
    for idx, dados in enumerate(dados_cenarios):
        bottom = 0
        valores = [dados['Impostos'], dados['Lucro_Gov_Trader'], dados['Valor_Estoque_Final']]
        valor_total = sum(valores)
        
        # Calcular percentuais
        percentuais = []
        for valor in valores:
            if valor_total > 0:
                percentuais.append((valor / valor_total * 100))
            else:
                percentuais.append(0)
        
        for i, (componente, valor, cor, percentual) in enumerate(zip(componentes, valores, cores, percentuais)):
            # Só mostrar componente se tiver valor (ou se for Impostos que sempre tem)
            if valor != 0 or componente == 'Impostos':
                bar = ax.bar(x_pos[idx], valor, width, bottom=bottom, color=cor, alpha=0.9)
                
                # Adicionar valor absoluto e percentual no meio de cada segmento (se valor > 0)
                if valor > 0:
                    valor_formatado = formatar_valor_br(valor, casas_decimais=0)
                    # Valor absoluto
                    ax.text(
                        x_pos[idx],
                        bottom + valor / 2,
                        valor_formatado,
                        ha='center',
                        va='center',
                        fontsize=12,
                        fontweight='bold',
                        color='white'
                    )
                    # Percentual abaixo do valor absoluto
                    ax.text(
                        x_pos[idx],
                        bottom + valor * 0.25,
                        f"({percentual:.1f}%)",
                        ha='center',
                        va='center',
                        fontsize=13,
                        fontweight='bold',
                        color='white',
                        style='italic'
                    )
                
                bottom += valor
        
        # Adicionar valor total no topo
        if valor_total != 0:
            valor_total_formatado = formatar_valor_br(valor_total, casas_decimais=0)
            ax.text(
                x_pos[idx],
                valor_total,
                f'Total: {valor_total_formatado}',
                ha='center',
                va='bottom',
                fontsize=12,
                fontweight='bold'
            )
    
    ax.set_xlabel("Cenário", fontsize=14)
    ax.set_ylabel("Valor (UM)", fontsize=14)
    ax.set_title("Composição do Balanço Governamental (C1 vs. C2)", fontsize=16, fontweight='bold')
    ax.set_xticks(x_pos)
    ax.set_xticklabels(cenarios_labels)
    
    # Criar legenda manualmente com todos os componentes e suas cores
    legend_elements = [
        Patch(facecolor=cores[0], alpha=0.9, label=componentes[0]),  # Azul - Impostos
        Patch(facecolor=cores[1], alpha=0.9, label=componentes[1]),  # Verde - Lucro Gov Trader
        Patch(facecolor=cores[2], alpha=0.9, label=componentes[2])   # Laranja - Valor Estoque Final
    ]
    ax.legend(handles=legend_elements, fontsize=14, loc='upper right')
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 'b-5_composicao_ganho_governo_c2.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def grafico_estoque_trader4_vs_preco_internacional(df_traders, janela_rolling=180):
    """
    Gráfico de Série Temporal: Estoque Total do Trader 4 (Governo) vs. Preço Internacional
    Mostra como o estoque do governo se comporta em relação às mudanças no preço internacional.
    
    Args:
        df_traders: DataFrame com dados de traders
        janela_rolling: Número de dias para janela da média móvel (padrão: 180)
    """
    print("Gerando Gráfico: Estoque Total Trader 4 vs. Preço Internacional...")
    
    # Filtrar apenas Cenário 2 (onde o trader_4/governo atua como trader)
    df_c2 = df_traders[df_traders['Cenario'] == 'Cenario_2'].copy()
    
    if df_c2.empty:
        print("  AVISO: Nenhum dado encontrado para Cenário 2")
        return
    
    col_estoque = 'Estoque_Total_trader_4'
    
    if col_estoque not in df_c2.columns:
        print(f"  AVISO: Coluna {col_estoque} não encontrada")
        return
    
    # Aplicar rolling average ao estoque e preço internacional
    df_rolling = aplicar_rolling_average(
        df_c2,
        janela=janela_rolling,
        colunas=[col_estoque, 'Preco_Internacional']
    )
    
    # Criar figura com eixos duplos
    fig, ax1 = plt.subplots(figsize=(16, 8))
    ax2 = ax1.twinx()
    
    # Cores
    cor_estoque = '#0066CC'
    cor_preco = '#FF6600'
    
    # Plotar estoque no eixo esquerdo
    df_plot_estoque = df_rolling.dropna(subset=[f'{col_estoque}_Rolling'])
    ax1.plot(
        df_plot_estoque['datetime'],
        df_plot_estoque[f'{col_estoque}_Rolling'],
        color=cor_estoque,
        linewidth=2.5,
        label='Estoque Total Trader 4 (Governo)',
        alpha=0.9
    )
    
    # Plotar preço internacional no eixo direito
    df_plot_preco = df_rolling.dropna(subset=['Preco_Internacional_Rolling'])
    ax2.plot(
        df_plot_preco['datetime'],
        df_plot_preco['Preco_Internacional_Rolling'],
        color=cor_preco,
        linewidth=2.5,
        linestyle='--',
        label='Preço Internacional',
        alpha=0.9
    )
    
    # Configurar eixos
    ax1.set_xlabel("Tempo (média móvel)", fontsize=14)
    ax1.set_ylabel("Estoque Total (UV)", fontsize=14, color=cor_estoque)
    ax1.tick_params(axis='y', labelcolor=cor_estoque)
    ax1.set_title(
        f"Estoque Total Trader 4 (Governo) vs. Preço Internacional - Média Móvel ({janela_rolling} dias)",
        fontsize=16,
        fontweight='bold'
    )
    
    ax2.set_ylabel("Preço Internacional (R$)", fontsize=14, color=cor_preco)
    ax2.tick_params(axis='y', labelcolor=cor_preco)
    
    # Combinar legendas dos dois eixos
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, fontsize=14, loc='upper left')
    ax1.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    arquivo_saida = OUTPUT_DIR / 't-1_estoque_trader4_vs_preco_internacional.png'
    plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Salvo em: {arquivo_saida}")


def main():
    """
    Função principal que orquestra o carregamento de dados e geração de todos os gráficos.
    """
    print("=" * 60)
    print("Script de Geração de Gráficos - Análise Completa")
    print("=" * 60)
    
    try:
        # Carregar dados de produtores
        print("\n" + "-" * 60)
        print("PRODUTORES")
        print("-" * 60)
        df_produtores = carregar_dados_produtores()
        
        # Gerar gráficos de produtores
        print("\nGerando gráficos de produtores...")
        grafico_1_preco_medio_vs_internacional(df_produtores)
        grafico_2_comparativo_totais(df_produtores)
        
        # Carregar dados de consumidores/portos/governo
        print("\n" + "-" * 60)
        print("CONSUMIDORES, PORTOS E GOVERNO")
        print("-" * 60)
        df_consumidores_portos_governo = carregar_dados_consumidores_portos_governo()
        
        # Gerar gráficos de consumidores/portos/governo
        print("\nGerando gráficos de consumidores/portos/governo...")
        grafico_consumidores_vs_portos_volume(df_consumidores_portos_governo)
        grafico_consumidores_vs_portos_preco(df_consumidores_portos_governo)
        grafico_governo_arrecadacao(df_consumidores_portos_governo)
        
        # Carregar dados de traders
        print("\n" + "-" * 60)
        print("TRADERS")
        print("-" * 60)
        df_traders = carregar_dados_traders()
        
        # Gerar gráficos de traders
        print("\nGerando gráficos de traders...")
        grafico_traders_volume_adquirido(df_traders)
        grafico_traders_dinheiro_gasto_vs_arrecadado(df_traders)
        grafico_traders_lucro_roi(df_traders)
        grafico_traders_precos_compra_venda(df_traders)
        grafico_traders_comparativo_precos_medios(df_traders)
        
        # Gerar gráfico de distribuição final
        print("\nGerando gráfico de distribuição final...")
        grafico_distribuicao_milho(df_consumidores_portos_governo, df_traders)
        
        # Gerar gráficos de barras comparativos (dados agregados)
        print("\n" + "-" * 60)
        print("GRÁFICOS DE BARRAS COMPARATIVOS (DADOS AGREGADOS)")
        print("-" * 60)
        print("\nGerando gráficos de barras comparativos...")
        grafico_b1_volume_total_mercado(df_consumidores_portos_governo, df_traders)
        grafico_b2_preco_medio_consumidor(df_consumidores_portos_governo)
        grafico_b2b_preco_medio_consumidores_portos(df_consumidores_portos_governo)
        grafico_b3_lucro_total_traders_privados(df_traders)
        grafico_b4_ganho_total_governo(df_consumidores_portos_governo, df_traders)
        grafico_b5_composicao_ganho_governo_c2(df_consumidores_portos_governo, df_traders)
        
        # Gráfico de série temporal: Estoque Trader 4 vs Preço Internacional
        print("\nGerando gráfico de série temporal...")
        grafico_estoque_trader4_vs_preco_internacional(df_traders)
        
        print("\n" + "=" * 60)
        print("Todos os gráficos foram gerados com sucesso!")
        print(f"Arquivos salvos em: {OUTPUT_DIR}")
        print("=" * 60)
        
    except FileNotFoundError as e:
        print(f"\nERRO: {e}")
        print("Certifique-se de que os arquivos de relatórios estão presentes na pasta resultados/")
        return 1
    except Exception as e:
        print(f"\nERRO inesperado: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
