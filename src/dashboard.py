import streamlit as st
import pandas as pd
import time

st.set_page_config(page_title="Crypto Price Tracker", layout="wide")

st.title("📊 Live Cryptocurrency Price Tracker")
st.write("Real-time data from CoinMarketCap via Selenium")

DATA_PATH = "data/top10.csv"

placeholder = st.empty()
while True:
    try:
        df = pd.read_csv(DATA_PATH)
        df["timestamp"] = pd.to_datetime(df["timestamp"])

        with placeholder.container():
            st.subheader("Top 10 Cryptocurrencies")
            st.dataframe(df, use_container_width=True)

            st.subheader("Bitcoin Price Trend")
            btc = df[df["symbol"] == "BTC"]
            if not btc.empty:
                st.line_chart(btc[["timestamp", "price_usd"]].set_index("timestamp"))
    except Exception as e:
        st.error("Waiting for data...")

    time.sleep(5)
