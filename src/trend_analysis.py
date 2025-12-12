import matplotlib
matplotlib.use("Agg")   

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/top10.csv")

coin = "Bitcoin"

coin_df = df[df["name"] == coin].copy()

coin_df.loc[:, "price_usd"] = coin_df["price_usd"].replace(
    r'[\$,]', '', regex=True).astype(float)

plt.plot(coin_df["timestamp"], coin_df["price_usd"])
plt.title(f"{coin} Price Trend")
plt.xlabel("Time")
plt.ylabel("Price (USD)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("bitcoin_trend.png")
print("✅ Graph saved as bitcoin_trend.png")

