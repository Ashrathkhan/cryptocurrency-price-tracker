# cryptocurrency-price-tracker
Crypto Price Tracker — Web Scraping + Trend Analysis + Portfolio Tracking

This project tracks live cryptocurrency market data using Selenium-based web scraping from CoinMarketCap, stores the results, visualizes price trends, and evaluates a user's investment portfolio.

🚀 Features
✅ 1. Real-Time Web Scraping (Selenium)

Scrapes the Top 10 cryptocurrencies from CoinMarketCap

Extracts:

Rank

Name & Symbol

Live Price

24H Change

Market Cap

Saves data automatically into data/top10.csv

✅ 2. Auto Scheduling (Background Price Updates)

Using APScheduler, the scraper runs every 5 minutes, automatically updating the CSV.

✅ 3. Trend Analysis (Matplotlib)

Plots live price trends for selected coins (Bitcoin, Ethereum, Solana, etc.)

Useful for observing market movement over time.

✅ 4. Custom Price Alerts

You can set a target price.
If a coin crosses that price → the script generates an alert.

Example:

🚨 ALERT: Bitcoin crossed $90000 → Current: $90210

✅ 5. Portfolio Tracker

Reads your investments from portfolio.csv:

coin,quantity,buy_price
Bitcoin,0.02,80000
Ethereum,1.5,2600
Solana,10,120
Dogecoin,500,0.08


Calculates:

Total invested amount

Current value

Profit / Loss per coin

Net profit or loss

🛠️ Technologies Used
Component	Technology
Web Scraping	Selenium + ChromeDriver
Scheduler	APScheduler
Data Processing	Pandas
Visualization	Matplotlib
Data Storage	CSV Files
Automation	Python Scripts
📂 Project Structure
crypto-price-tracker/
│
├── data/
│   ├── top10.csv         → scraped crypto data
│   └── portfolio.csv     → user's investments
│
├── src/
│   ├── scraper.py        → Selenium scraper
│   ├── scheduler.py      → auto-update job
│   ├── trend_analysis.py → price trend graph
│   └── portfolio_calc.py → portfolio calculator
│
└── README.md             → project documentation

📥 Installation
1️⃣ Clone the repository
git clone https://github.com/your-username/crypto-price-tracker.git
cd crypto-price-tracker

2️⃣ Create virtual environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

▶️ How to Run the Scraper
python src/scraper.py

▶️ Run Automatic Scheduler (every 5 min)
python src/scheduler.py

📈 Generate a Price Trend Graph
python src/trend_analysis.py

💼 Run Portfolio Profit Checker
python src/portfolio_calc.py

📝 Sample Output
✔ Saved Data
✔ Saved 10 rows

📊 Trend Graph

A matplotlib graph opens showing price vs time.

💼 Portfolio Example
      Coin   Qty   Buy Price   Live Price   Profit/Loss
Bitcoin 0.02   80000       89500         +1900

📌 Future Enhancements

Email/SMS alerts

Web dashboard (Streamlit / Flask)

AI-based price predictions

Database storage (MongoDB / MySQL)
