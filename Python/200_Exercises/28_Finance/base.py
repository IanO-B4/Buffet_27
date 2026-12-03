#Run "pip install yfinance" in a terminal

import yfinance as yf

tickers=["GOOGL", "MSFT", "RBLX", "AAPL", "DIS", "NVDA", "AMZN", "META", "TSLA", "WMT"]

for count in range(0, 10):
    stock = yf.Ticker(tickers[count])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info

    print(info["longName"])
    print(info["website"])
    print(tickers[count]+" Current Price:", current_price)
    print("")
userTicker=input("What ticker would you like to look up? ")
stock = yf.Ticker(userTicker)
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print(userTicker+" Current Price:", current_price)