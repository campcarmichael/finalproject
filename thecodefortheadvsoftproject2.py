import pandas as pd

out_path = r"C:\Users\campc\OneDrive\Desktop\advsoftwareproject\AMD_close.txt"

daily = pd.read_csv(out_path, header=None, names=["close"]).squeeze()

mean_close = daily.mean()
std_close  = daily.std()

print(f"Mean daily closing price: {mean_close}")
print(f"Std  daily closing price: {std_close}")