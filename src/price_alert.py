import pandas as pd

df = pd.read_csv("data/top10.csv")

latest = df.groupby("name").tail(1)

ALERT_PRICE = {
    "Bitcoin": 90000,
    "Ethereum": 3000
}

for coin, target in ALERT_PRICE.items():
    row = latest[latest["name"] == coin]

    if not row.empty:
        price = float(row["price_usd"].values[0].replace("$", "").replace(",", ""))

        if price >= target:
            print(f"🚨 ALERT: {coin} crossed ${target} → Current: ${price}")
        else:
            print(f"✅ {coin} safe → Current: ${price}")
