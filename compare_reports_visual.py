#!/usr/bin/env python3
"""
Report Comparison Visualization Script

Compares report1.csv and report2.csv using pandas and generates multiple
visualization graphs to analyze differences between the two scenarios.
"""

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np

# Try to import seaborn (optional)
try:
    import seaborn as sns
    sns.set_style("whitegrid")
    HAS_SEABORN = True
except ImportError:
    HAS_SEABORN = False

# Set style
plt.rcParams['figure.figsize'] = (14, 8)
plt.rcParams['font.size'] = 10

# Output directory
OUTPUT_DIR = Path("comparison_graphs")
OUTPUT_DIR.mkdir(exist_ok=True)


def load_data():
    """Load both report CSV files and separate time series from TOTAL row."""
    print("Loading report1.csv...")
    df1 = pd.read_csv("report1.csv")
    
    print("Loading report2.csv...")
    df2 = pd.read_csv("report2.csv")
    
    # Separate time series data (exclude TOTAL row)
    df1_ts = df1[df1['Year'] != 'TOTAL'].copy()
    df2_ts = df2[df2['Year'] != 'TOTAL'].copy()
    
    # Convert Year to numeric for time series
    df1_ts['Year'] = pd.to_numeric(df1_ts['Year'], errors='coerce')
    df2_ts['Year'] = pd.to_numeric(df2_ts['Year'], errors='coerce')
    
    # Get TOTAL rows
    df1_total = df1[df1['Year'] == 'TOTAL'].iloc[0] if len(df1[df1['Year'] == 'TOTAL']) > 0 else None
    df2_total = df2[df2['Year'] == 'TOTAL'].iloc[0] if len(df2[df2['Year'] == 'TOTAL']) > 0 else None
    
    # Load and calculate yearly averages from international prices
    print("Loading international_prices.csv...")
    try:
        intl_prices = pd.read_csv("csv/international_prices.csv")
        # Calculate yearly averages
        intl_prices_yearly = intl_prices.groupby('year')['price'].mean().reset_index()
        intl_prices_yearly.columns = ['Year', 'AvgInternationalPrice']
        intl_prices_yearly['Year'] = pd.to_numeric(intl_prices_yearly['Year'], errors='coerce')
        print(f"Loaded international prices for {len(intl_prices_yearly)} years")
    except FileNotFoundError:
        print("Warning: international_prices.csv not found, skipping international price data")
        intl_prices_yearly = None
    
    print(f"Loaded {len(df1_ts)} years of data from report1")
    print(f"Loaded {len(df2_ts)} years of data from report2")
    
    return df1_ts, df2_ts, df1_total, df2_total, intl_prices_yearly


def plot_exports_vs_domestic(df1_ts, df2_ts, intl_prices_yearly=None):
    """Compare exports (Port Purchases) vs domestic sales (Consumer Purchases) in both scenarios."""
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Exports vs Domestic Sales Comparison', fontsize=16, fontweight='bold')
    
    # Plot 1: Time series of Port Purchases (Exports) with international prices
    ax1 = axes[0, 0]
    ax1.plot(df1_ts['Year'], df1_ts['TotalPortPurchases'], 
             label='Scenario 1 (Exports)', linewidth=2, marker='o', markersize=4)
    ax1.plot(df2_ts['Year'], df2_ts['TotalPortPurchases'], 
             label='Scenario 2 (Exports)', linewidth=2, marker='s', markersize=4)
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Port Purchases (Exports)', color='black')
    ax1.set_title('Exports Over Time')
    ax1.tick_params(axis='y', labelcolor='black')
    ax1.grid(True, alpha=0.3)
    
    # Add international prices as secondary axis
    if intl_prices_yearly is not None:
        ax1_twin = ax1.twinx()
        ax1_twin.plot(intl_prices_yearly['Year'], intl_prices_yearly['AvgInternationalPrice'], 
                     label='International Price (Avg)', linewidth=2, linestyle='--', 
                     color='orange', marker='^', markersize=3)
        ax1_twin.set_ylabel('International Price (Avg)', color='orange')
        ax1_twin.tick_params(axis='y', labelcolor='orange')
        # Combine legends
        lines1, labels1 = ax1.get_legend_handles_labels()
        lines2, labels2 = ax1_twin.get_legend_handles_labels()
        ax1.legend(lines1 + lines2, labels1 + labels2, loc='best')
    else:
        ax1.legend()
    
    # Plot 2: Time series of Consumer Purchases (Domestic)
    ax2 = axes[0, 1]
    ax2.plot(df1_ts['Year'], df1_ts['TotalConsumerPurchases'], 
             label='Scenario 1 (Domestic)', linewidth=2, marker='o', markersize=4)
    ax2.plot(df2_ts['Year'], df2_ts['TotalConsumerPurchases'], 
             label='Scenario 2 (Domestic)', linewidth=2, marker='s', markersize=4)
    ax2.set_xlabel('Year')
    ax2.set_ylabel('Consumer Purchases (Domestic)')
    ax2.set_title('Domestic Sales Over Time')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    # Plot 3: Stacked area chart showing ratio
    ax3 = axes[1, 0]
    years = df1_ts['Year'].values
    # Calculate percentages
    total1 = df1_ts['TotalPortPurchases'] + df1_ts['TotalConsumerPurchases']
    total2 = df2_ts['TotalPortPurchases'] + df2_ts['TotalConsumerPurchases']
    
    port_pct1 = (df1_ts['TotalPortPurchases'] / total1 * 100).fillna(0)
    consumer_pct1 = (df1_ts['TotalConsumerPurchases'] / total1 * 100).fillna(0)
    port_pct2 = (df2_ts['TotalPortPurchases'] / total2 * 100).fillna(0)
    consumer_pct2 = (df2_ts['TotalConsumerPurchases'] / total2 * 100).fillna(0)
    
    ax3.fill_between(years, 0, port_pct1, label='Scenario 1: Exports %', alpha=0.6, color='#3498db')
    ax3.fill_between(years, port_pct1, 100, label='Scenario 1: Domestic %', alpha=0.6, color='#e74c3c')
    ax3.plot(years, port_pct2, label='Scenario 2: Exports %', linewidth=2, color='#2ecc71', linestyle='--')
    ax3.plot(years, consumer_pct2, label='Scenario 2: Domestic %', linewidth=2, color='#f39c12', linestyle='--')
    ax3.set_xlabel('Year')
    ax3.set_ylabel('Percentage (%)')
    ax3.set_title('Export vs Domestic Sales Percentage Over Time')
    ax3.set_ylim(0, 100)
    ax3.legend(loc='best')
    ax3.grid(True, alpha=0.3)
    
    # Plot 4: Side-by-side comparison of totals
    ax4 = axes[1, 1]
    categories = ['Exports', 'Domestic']
    scenario1_values = [
        df1_ts['TotalPortPurchases'].sum(),
        df1_ts['TotalConsumerPurchases'].sum()
    ]
    scenario2_values = [
        df2_ts['TotalPortPurchases'].sum(),
        df2_ts['TotalConsumerPurchases'].sum()
    ]
    
    x = np.arange(len(categories))
    width = 0.35
    
    bars1 = ax4.bar(x - width/2, scenario1_values, width, label='Scenario 1', alpha=0.8, color='#3498db')
    bars2 = ax4.bar(x + width/2, scenario2_values, width, label='Scenario 2', alpha=0.8, color='#2ecc71')
    
    ax4.set_xlabel('Sales Type')
    ax4.set_ylabel('Total Quantity')
    ax4.set_title('Total Exports vs Domestic Sales (All Years)')
    ax4.set_xticks(x)
    ax4.set_xticklabels(categories)
    ax4.legend()
    ax4.grid(True, alpha=0.3, axis='y')
    
    # Add value labels on bars
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            ax4.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:,.0f}',
                    ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'comparison_exports_vs_domestic.png', dpi=300, bbox_inches='tight')
    print(f"Saved: {OUTPUT_DIR / 'comparison_exports_vs_domestic.png'}")
    plt.close()


def plot_government_revenue(df1_ts, df2_ts, df1_total, df2_total):
    """Compare tax revenue in report1 with (tax revenue + trader_4 profit) in report2."""
    fig, axes = plt.subplots(2, 1, figsize=(14, 10))
    fig.suptitle('Government Revenue Comparison', fontsize=16, fontweight='bold')
    
    # Calculate government revenue for each scenario
    # Scenario 1: Only tax revenue
    gov_revenue1 = df1_ts['TotalTaxRevenue'].copy()
    
    # Scenario 2: Tax revenue + trader_4 profit
    gov_revenue2 = df2_ts['TotalTaxRevenue'] + df2_ts['trader_4_Profit']
    
    # Plot 1: Time series comparison
    ax1 = axes[0]
    ax1.plot(df1_ts['Year'], gov_revenue1, 
             label='Scenario 1: Tax Revenue Only', linewidth=2, marker='o', markersize=4, color='#e74c3c')
    ax1.plot(df2_ts['Year'], df2_ts['TotalTaxRevenue'], 
             label='Scenario 2: Tax Revenue', linewidth=2, marker='s', markersize=4, color='#3498db', linestyle='--')
    ax1.plot(df2_ts['Year'], gov_revenue2, 
             label='Scenario 2: Tax Revenue + Trader 4 Profit', linewidth=2.5, marker='^', markersize=5, color='#2ecc71')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Revenue')
    ax1.set_title('Government Revenue Over Time')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Bar chart comparison of totals
    ax2 = axes[1]
    if df1_total is not None and df2_total is not None:
        total_tax1 = df1_total['TotalTaxRevenue']
        total_tax2 = df2_total['TotalTaxRevenue']
        total_trader4_profit = df2_total['trader_4_Profit']
        total_gov_revenue2 = total_tax2 + total_trader4_profit
        
        categories = ['Tax Revenue\n(Scenario 1)', 'Tax Revenue\n(Scenario 2)', 
                     'Trader 4 Profit\n(Scenario 2)', 'Total Gov Revenue\n(Scenario 2)']
        values = [total_tax1, total_tax2, total_trader4_profit, total_gov_revenue2]
        colors = ['#e74c3c', '#3498db', '#f39c12', '#2ecc71']
        
        bars = ax2.bar(categories, values, color=colors, alpha=0.8)
        ax2.set_ylabel('Total Revenue')
        ax2.set_title('Total Government Revenue Comparison (All Years)')
        ax2.grid(True, alpha=0.3, axis='y')
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height,
                    f'R$ {height:,.0f}',
                    ha='center', va='bottom', fontsize=9, rotation=0)
        
        # Add comparison annotation
        diff = total_gov_revenue2 - total_tax1
        pct_change = (diff / total_tax1 * 100) if total_tax1 > 0 else 0
        ax2.text(0.5, 0.95, f'Difference: R$ {diff:,.0f} ({pct_change:+.1f}%)',
                transform=ax2.transAxes, ha='center', va='top',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5),
                fontsize=11, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'comparison_government_revenue.png', dpi=300, bbox_inches='tight')
    print(f"Saved: {OUTPUT_DIR / 'comparison_government_revenue.png'}")
    plt.close()


def plot_average_prices(df1_ts, df2_ts, intl_prices_yearly=None):
    """Compare average prices in both scenarios."""
    fig, axes = plt.subplots(3, 1, figsize=(14, 12))
    fig.suptitle('Average Prices Comparison', fontsize=16, fontweight='bold')
    
    # Plot 1: Producer Sale Price
    ax1 = axes[0]
    ax1.plot(df1_ts['Year'], df1_ts['AvgProducerSalePrice'], 
             label='Scenario 1', linewidth=2, marker='o', markersize=4, color='#e74c3c')
    ax1.plot(df2_ts['Year'], df2_ts['AvgProducerSalePrice'], 
             label='Scenario 2', linewidth=2, marker='s', markersize=4, color='#2ecc71')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Price', color='black')
    ax1.set_title('Average Producer Sale Price')
    ax1.tick_params(axis='y', labelcolor='black')
    ax1.grid(True, alpha=0.3)
    
    # Add international prices
    if intl_prices_yearly is not None:
        ax1_twin = ax1.twinx()
        ax1_twin.plot(intl_prices_yearly['Year'], intl_prices_yearly['AvgInternationalPrice'], 
                     label='International Price (Avg)', linewidth=2, linestyle='--', 
                     color='orange', marker='^', markersize=3)
        ax1_twin.set_ylabel('International Price (Avg)', color='orange')
        ax1_twin.tick_params(axis='y', labelcolor='orange')
        lines1, labels1 = ax1.get_legend_handles_labels()
        lines2, labels2 = ax1_twin.get_legend_handles_labels()
        ax1.legend(lines1 + lines2, labels1 + labels2, loc='best')
    else:
        ax1.legend()
    
    # Plot 2: Port Purchase Price
    ax2 = axes[1]
    ax2.plot(df1_ts['Year'], df1_ts['AvgPortPurchasePrice'], 
             label='Scenario 1', linewidth=2, marker='o', markersize=4, color='#e74c3c')
    ax2.plot(df2_ts['Year'], df2_ts['AvgPortPurchasePrice'], 
             label='Scenario 2', linewidth=2, marker='s', markersize=4, color='#2ecc71')
    ax2.set_xlabel('Year')
    ax2.set_ylabel('Price', color='black')
    ax2.set_title('Average Port Purchase Price')
    ax2.tick_params(axis='y', labelcolor='black')
    ax2.grid(True, alpha=0.3)
    
    # Add international prices
    if intl_prices_yearly is not None:
        ax2_twin = ax2.twinx()
        ax2_twin.plot(intl_prices_yearly['Year'], intl_prices_yearly['AvgInternationalPrice'], 
                     label='International Price (Avg)', linewidth=2, linestyle='--', 
                     color='orange', marker='^', markersize=3)
        ax2_twin.set_ylabel('International Price (Avg)', color='orange')
        ax2_twin.tick_params(axis='y', labelcolor='orange')
        lines1, labels1 = ax2.get_legend_handles_labels()
        lines2, labels2 = ax2_twin.get_legend_handles_labels()
        ax2.legend(lines1 + lines2, labels1 + labels2, loc='best')
    else:
        ax2.legend()
    
    # Plot 3: Consumer Purchase Price
    ax3 = axes[2]
    ax3.plot(df1_ts['Year'], df1_ts['AvgConsumerPurchasePrice'], 
             label='Scenario 1', linewidth=2, marker='o', markersize=4, color='#e74c3c')
    ax3.plot(df2_ts['Year'], df2_ts['AvgConsumerPurchasePrice'], 
             label='Scenario 2', linewidth=2, marker='s', markersize=4, color='#2ecc71')
    ax3.set_xlabel('Year')
    ax3.set_ylabel('Price', color='black')
    ax3.set_title('Average Consumer Purchase Price')
    ax3.tick_params(axis='y', labelcolor='black')
    ax3.grid(True, alpha=0.3)
    
    # Add international prices
    if intl_prices_yearly is not None:
        ax3_twin = ax3.twinx()
        ax3_twin.plot(intl_prices_yearly['Year'], intl_prices_yearly['AvgInternationalPrice'], 
                     label='International Price (Avg)', linewidth=2, linestyle='--', 
                     color='orange', marker='^', markersize=3)
        ax3_twin.set_ylabel('International Price (Avg)', color='orange')
        ax3_twin.tick_params(axis='y', labelcolor='orange')
        lines1, labels1 = ax3.get_legend_handles_labels()
        lines2, labels2 = ax3_twin.get_legend_handles_labels()
        ax3.legend(lines1 + lines2, labels1 + labels2, loc='best')
    else:
        ax3.legend()
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'comparison_average_prices.png', dpi=300, bbox_inches='tight')
    print(f"Saved: {OUTPUT_DIR / 'comparison_average_prices.png'}")
    plt.close()


def plot_trader_impact(df1_ts, df2_ts, df1_total, df2_total):
    """Compare traders 1, 2, 3 results in report1 vs report2."""
    traders = ['trader_1', 'trader_2', 'trader_3']
    
    # Create comprehensive comparison
    fig = plt.figure(figsize=(18, 12))
    gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)
    fig.suptitle('Trader 1, 2, 3 Impact Analysis: Effect of Adding Government Trader', 
                 fontsize=16, fontweight='bold')
    
    for idx, trader in enumerate(traders):
        row = idx
        
        # Plot 1: Profit over time
        ax1 = fig.add_subplot(gs[row, 0])
        ax1.plot(df1_ts['Year'], df1_ts[f'{trader}_Profit'], 
                label='Scenario 1', linewidth=2, marker='o', markersize=3, color='#e74c3c')
        ax1.plot(df2_ts['Year'], df2_ts[f'{trader}_Profit'], 
                label='Scenario 2', linewidth=2, marker='s', markersize=3, color='#2ecc71')
        ax1.set_xlabel('Year')
        ax1.set_ylabel('Profit')
        ax1.set_title(f'{trader.replace("_", " ").title()}: Profit Over Time')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: Profit Percentage over time
        ax2 = fig.add_subplot(gs[row, 1])
        ax2.plot(df1_ts['Year'], df1_ts[f'{trader}_ProfitPercentage'], 
                label='Scenario 1', linewidth=2, marker='o', markersize=3, color='#e74c3c')
        ax2.plot(df2_ts['Year'], df2_ts[f'{trader}_ProfitPercentage'], 
                label='Scenario 2', linewidth=2, marker='s', markersize=3, color='#2ecc71')
        ax2.set_xlabel('Year')
        ax2.set_ylabel('Profit Percentage (%)')
        ax2.set_title(f'{trader.replace("_", " ").title()}: ROI Over Time')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        # Plot 3: Total comparison (bar chart)
        ax3 = fig.add_subplot(gs[row, 2])
        if df1_total is not None and df2_total is not None:
            metrics = ['Profit', 'Profit %', 'Money Out', 'Money In']
            scenario1_vals = [
                df1_total[f'{trader}_Profit'],
                df1_total[f'{trader}_ProfitPercentage'],
                df1_total[f'{trader}_MoneyOut'],
                df1_total[f'{trader}_MoneyIn']
            ]
            scenario2_vals = [
                df2_total[f'{trader}_Profit'],
                df2_total[f'{trader}_ProfitPercentage'],
                df2_total[f'{trader}_MoneyOut'],
                df2_total[f'{trader}_MoneyIn']
            ]
            
            # Normalize for comparison (use relative scale for different metrics)
            x = np.arange(len(metrics))
            width = 0.35
            
            # For profit and money, use actual values
            # For percentage, scale appropriately
            bars1 = ax3.bar(x - width/2, scenario1_vals, width, label='Scenario 1', 
                           alpha=0.8, color='#e74c3c')
            bars2 = ax3.bar(x + width/2, scenario2_vals, width, label='Scenario 2', 
                           alpha=0.8, color='#2ecc71')
            
            ax3.set_xlabel('Metric')
            ax3.set_ylabel('Value')
            ax3.set_title(f'{trader.replace("_", " ").title()}: Total Comparison')
            ax3.set_xticks(x)
            ax3.set_xticklabels(metrics, rotation=45, ha='right')
            ax3.legend()
            ax3.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'comparison_trader_impact.png', dpi=300, bbox_inches='tight')
    print(f"Saved: {OUTPUT_DIR / 'comparison_trader_impact.png'}")
    plt.close()
    
    # Create additional summary bar chart
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle('Traders 1, 2, 3: Summary Comparison (All Years)', fontsize=16, fontweight='bold')
    
    if df1_total is not None and df2_total is not None:
        # Plot 1: Total Profit comparison
        ax1 = axes[0]
        trader_labels = [t.replace('_', ' ').title() for t in traders]
        profits1 = [df1_total[f'{t}_Profit'] for t in traders]
        profits2 = [df2_total[f'{t}_Profit'] for t in traders]
        
        x = np.arange(len(trader_labels))
        width = 0.35
        
        bars1 = ax1.bar(x - width/2, profits1, width, label='Scenario 1', alpha=0.8, color='#e74c3c')
        bars2 = ax1.bar(x + width/2, profits2, width, label='Scenario 2', alpha=0.8, color='#2ecc71')
        
        ax1.set_xlabel('Trader')
        ax1.set_ylabel('Total Profit')
        ax1.set_title('Total Profit Comparison')
        ax1.set_xticks(x)
        ax1.set_xticklabels(trader_labels)
        ax1.legend()
        ax1.grid(True, alpha=0.3, axis='y')
        
        # Add value labels
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax1.text(bar.get_x() + bar.get_width()/2., height,
                        f'{height:,.0f}',
                        ha='center', va='bottom', fontsize=9)
        
        # Plot 2: Profit Percentage comparison
        ax2 = axes[1]
        profit_pct1 = [df1_total[f'{t}_ProfitPercentage'] for t in traders]
        profit_pct2 = [df2_total[f'{t}_ProfitPercentage'] for t in traders]
        
        bars1 = ax2.bar(x - width/2, profit_pct1, width, label='Scenario 1', alpha=0.8, color='#e74c3c')
        bars2 = ax2.bar(x + width/2, profit_pct2, width, label='Scenario 2', alpha=0.8, color='#2ecc71')
        
        ax2.set_xlabel('Trader')
        ax2.set_ylabel('Profit Percentage (%)')
        ax2.set_title('Profit Percentage (ROI) Comparison')
        ax2.set_xticks(x)
        ax2.set_xticklabels(trader_labels)
        ax2.legend()
        ax2.grid(True, alpha=0.3, axis='y')
        
        # Add value labels
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax2.text(bar.get_x() + bar.get_width()/2., height,
                        f'{height:.2f}%',
                        ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'comparison_trader_summary.png', dpi=300, bbox_inches='tight')
    print(f"Saved: {OUTPUT_DIR / 'comparison_trader_summary.png'}")
    plt.close()


def plot_production_revenue(df1_ts, df2_ts, intl_prices_yearly=None):
    """Time series comparison of Production, Producer Revenue, and Tax Revenue."""
    fig, axes = plt.subplots(3, 1, figsize=(14, 12))
    fig.suptitle('Production & Revenue Metrics Over Time', fontsize=16, fontweight='bold')
    
    # Plot 1: Total Production
    ax1 = axes[0]
    ax1.plot(df1_ts['Year'], df1_ts['TotalProduction'], 
             label='Scenario 1', linewidth=2, marker='o', markersize=4, color='#e74c3c')
    ax1.plot(df2_ts['Year'], df2_ts['TotalProduction'], 
             label='Scenario 2', linewidth=2, marker='s', markersize=4, color='#2ecc71')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Total Production', color='black')
    ax1.set_title('Total Production Over Time')
    ax1.tick_params(axis='y', labelcolor='black')
    ax1.grid(True, alpha=0.3)
    
    # Add international prices
    if intl_prices_yearly is not None:
        ax1_twin = ax1.twinx()
        ax1_twin.plot(intl_prices_yearly['Year'], intl_prices_yearly['AvgInternationalPrice'], 
                     label='International Price (Avg)', linewidth=2, linestyle='--', 
                     color='orange', marker='^', markersize=3)
        ax1_twin.set_ylabel('International Price (Avg)', color='orange')
        ax1_twin.tick_params(axis='y', labelcolor='orange')
        lines1, labels1 = ax1.get_legend_handles_labels()
        lines2, labels2 = ax1_twin.get_legend_handles_labels()
        ax1.legend(lines1 + lines2, labels1 + labels2, loc='best')
    else:
        ax1.legend()
    
    # Plot 2: Producer Revenue
    ax2 = axes[1]
    ax2.plot(df1_ts['Year'], df1_ts['TotalProducerRevenue'], 
             label='Scenario 1', linewidth=2, marker='o', markersize=4, color='#e74c3c')
    ax2.plot(df2_ts['Year'], df2_ts['TotalProducerRevenue'], 
             label='Scenario 2', linewidth=2, marker='s', markersize=4, color='#2ecc71')
    ax2.set_xlabel('Year')
    ax2.set_ylabel('Producer Revenue', color='black')
    ax2.set_title('Total Producer Revenue Over Time')
    ax2.tick_params(axis='y', labelcolor='black')
    ax2.grid(True, alpha=0.3)
    
    # Add international prices
    if intl_prices_yearly is not None:
        ax2_twin = ax2.twinx()
        ax2_twin.plot(intl_prices_yearly['Year'], intl_prices_yearly['AvgInternationalPrice'], 
                     label='International Price (Avg)', linewidth=2, linestyle='--', 
                     color='orange', marker='^', markersize=3)
        ax2_twin.set_ylabel('International Price (Avg)', color='orange')
        ax2_twin.tick_params(axis='y', labelcolor='orange')
        lines1, labels1 = ax2.get_legend_handles_labels()
        lines2, labels2 = ax2_twin.get_legend_handles_labels()
        ax2.legend(lines1 + lines2, labels1 + labels2, loc='best')
    else:
        ax2.legend()
    
    # Plot 3: Tax Revenue
    ax3 = axes[2]
    ax3.plot(df1_ts['Year'], df1_ts['TotalTaxRevenue'], 
             label='Scenario 1', linewidth=2, marker='o', markersize=4, color='#e74c3c')
    ax3.plot(df2_ts['Year'], df2_ts['TotalTaxRevenue'], 
             label='Scenario 2', linewidth=2, marker='s', markersize=4, color='#2ecc71')
    ax3.set_xlabel('Year')
    ax3.set_ylabel('Tax Revenue', color='black')
    ax3.set_title('Total Tax Revenue Over Time')
    ax3.tick_params(axis='y', labelcolor='black')
    ax3.grid(True, alpha=0.3)
    
    # Add international prices
    if intl_prices_yearly is not None:
        ax3_twin = ax3.twinx()
        ax3_twin.plot(intl_prices_yearly['Year'], intl_prices_yearly['AvgInternationalPrice'], 
                     label='International Price (Avg)', linewidth=2, linestyle='--', 
                     color='orange', marker='^', markersize=3)
        ax3_twin.set_ylabel('International Price (Avg)', color='orange')
        ax3_twin.tick_params(axis='y', labelcolor='orange')
        lines1, labels1 = ax3.get_legend_handles_labels()
        lines2, labels2 = ax3_twin.get_legend_handles_labels()
        ax3.legend(lines1 + lines2, labels1 + labels2, loc='best')
    else:
        ax3.legend()
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'comparison_production_revenue.png', dpi=300, bbox_inches='tight')
    print(f"Saved: {OUTPUT_DIR / 'comparison_production_revenue.png'}")
    plt.close()


def main():
    """Main function to generate all comparison visualizations."""
    print("="*80)
    print("Report Comparison Visualization Script")
    print("="*80)
    
    # Load data
    df1_ts, df2_ts, df1_total, df2_total, intl_prices_yearly = load_data()
    
    print("\nGenerating visualizations...")
    print("-" * 80)
    
    # Generate all comparison plots
    plot_exports_vs_domestic(df1_ts, df2_ts, intl_prices_yearly)
    plot_government_revenue(df1_ts, df2_ts, df1_total, df2_total)
    plot_average_prices(df1_ts, df2_ts, intl_prices_yearly)
    plot_trader_impact(df1_ts, df2_ts, df1_total, df2_total)
    plot_production_revenue(df1_ts, df2_ts, intl_prices_yearly)
    
    print("\n" + "="*80)
    print("All visualizations generated successfully!")
    print(f"Graphs saved in: {OUTPUT_DIR}")
    print("="*80)


if __name__ == "__main__":
    main()

