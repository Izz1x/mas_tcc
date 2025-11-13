#!/usr/bin/env python3
"""
Generate international prices CSV file from 1988-01-01 to today.
Replicates the updateInternationalPrice logic from Coordinator.java
"""

import csv
import random
from datetime import date, timedelta

# Fixed random seed for reproducibility
random.seed(42)

# Simulation parameters (matching Coordinator.java)
BASE_PRICE = 90.0
REVERSION_SPEED = 0.1
NORMAL_VOLATILITY = 5.0
SPIKE_VOLATILITY = 20.0
SPIKE_CHANCE = 0.05
PRICE_FLOOR = 50.0


def update_international_price(current_price):
    """
    Replicates the updateInternationalPrice method from Coordinator.java
    """
    price_error = BASE_PRICE - current_price
    reversion_pull = price_error * REVERSION_SPEED
    
    if random.random() < SPIKE_CHANCE:
        random_shock = (random.random() * 2 * SPIKE_VOLATILITY) - SPIKE_VOLATILITY
    else:
        random_shock = (random.random() * 2 * NORMAL_VOLATILITY) - NORMAL_VOLATILITY
    
    new_price = current_price + reversion_pull + random_shock
    
    return max(new_price, PRICE_FLOOR)


def generate_prices():
    """
    Generate prices from 1988-01-01 to today
    """
    start_date = date(1988, 1, 1)
    end_date = date.today()
    
    current_date = start_date
    current_price = BASE_PRICE  # Start with base price
    
    prices = []
    
    while current_date <= end_date:
        year = current_date.year
        day_of_year = current_date.timetuple().tm_yday
        
        # Update price using the same logic as Java
        current_price = update_international_price(current_price)
        
        prices.append({
            'day': day_of_year,
            'year': year,
            'price': round(current_price, 2)
        })
        
        # Move to next day
        current_date += timedelta(days=1)
    
    return prices


def main():
    """
    Generate CSV file with international prices
    """
    print("Generating international prices from 1988-01-01 to today...")
    prices = generate_prices()
    
    output_file = 'csv/international_prices.csv'
    
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['day', 'year', 'price']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        writer.writerows(prices)
    
    print(f"Generated {len(prices)} price entries")
    print(f"Saved to {output_file}")
    print(f"Date range: 1988-01-01 to {date.today()}")


if __name__ == '__main__':
    main()

