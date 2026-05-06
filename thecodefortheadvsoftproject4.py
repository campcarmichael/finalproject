import pandas as pd

out_path = r"C:\Users\campc\OneDrive\Desktop\advsoftwareproject\AMD_close.txt"

daily = pd.read_csv(out_path, header=None, names=["close"]).squeeze()

max_profit_val  = 0
current_max_val = 0
current_max_idx = len(daily) - 1
buy_day         = 0
sell_day        = len(daily) - 1

prices = list(daily.values)

for i, price in enumerate(reversed(prices)):
    actual_idx = len(prices) - 1 - i

    if price > current_max_val:
        current_max_val = price
        current_max_idx = actual_idx

    potential_profit = current_max_val - price

    if potential_profit > max_profit_val:
        max_profit_val = potential_profit
        buy_day        = actual_idx + 1
        sell_day       = current_max_idx + 1

print(f"Optimal buy day:  Day {buy_day}  at price {prices[buy_day  - 1]}")
print(f"Optimal sell day: Day {sell_day} at price {prices[sell_day - 1]}")
print(f"Maximum profit:   {max_profit_val}")