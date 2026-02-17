sales = [1200, 1500, 900, 2200, 1400, 3000]

# Calculate average sales
average_sales = sum(sales) / len(sales)

# Detect spikes (>30% above average)
for i in range(len(sales)):
    if sales[i] > average_sales * 1.3:
        print(f"Day {i + 1}: {sales[i]}")
