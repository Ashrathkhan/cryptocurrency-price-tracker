import pandas as pd

market = pd.read_csv("data/top10.csv")
portfolio = pd.read_csv("data/portfolio.csv")

latest = market.groupby("name").tail(1)

portfolio_report = []

total_investment = 0
current_value = 0

for _, row in portfolio.iterrows():
    coin = row["coin"]
    qty = row["quantity"]
    buy_price = row["buy_price"]

    live_row = latest[latest["name"] == coin]

    if live_row.empty:
        continue

    live_price = float(live_row["price_usd"].values[0].replace("$", "").replace(",", ""))

    invested = qty * buy_price
    value = qty * live_price
    profit = value - invested

    total_investment += invested
    current_value += value

    portfolio_report.append([
        coin, qty, buy_price, live_price, invested, value, profit
    ])

df_report = pd.DataFrame(portfolio_report, columns=[
    "Coin", "Quantity", "Buy Price", "Live Price",
    "Investment", "Current Value", "Profit/Loss"
])

print(df_report)
print("\n💰 Total Invested:", total_investment)
print("📈 Current Value:", current_value)
print("✅ Net Profit:", current_value - total_investment)
