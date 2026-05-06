import pandas as pd
import matplotlib.pyplot as plt

out_path = r"C:\Users\campc\OneDrive\Desktop\advsoftwareproject\AMD_close.txt"

daily = pd.read_csv(out_path, header=None, names=["close"]).squeeze()

x = list(range(1, len(daily) + 1))

plt.figure(figsize=(10, 5))
plt.plot(x, daily.values, color="blue", linewidth=1.5)
plt.title("AMD Closing Price")
plt.xlabel("Trading Day")
plt.ylabel("Closing Price")
plt.xticks(x)
plt.tight_layout()
plt.show()