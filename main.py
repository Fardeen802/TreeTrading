import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# Download Reliance stock data
df = yf.download("RELIANCE.NS", start="2022-01-01", end="2024-01-01")

# Calculate EMA 20 and EMA 50
df['EMA20'] = df['Close'].ewm(span=20).mean()
df['EMA50'] = df['Close'].ewm(span=50).mean()

# Generate Buy/Sell signals
df['Signal'] = 0
df.loc[df['EMA20'] > df['EMA50'], 'Signal'] = 1   # Buy
df.loc[df['EMA20'] < df['EMA50'], 'Signal'] = -1  # Sell

# Plot it
plt.figure(figsize=(14,6))
plt.plot(df['Close'], label='Reliance Price', alpha=0.7)
plt.plot(df['EMA20'], label='EMA 20', alpha=0.8)
plt.plot(df['EMA50'], label='EMA 50', alpha=0.8)
plt.title('Reliance - EMA Crossover Strategy')
plt.legend()
plt.show()

# Print last 10 signals
print(df[['Close', 'EMA20', 'EMA50', 'Signal']].tail(10))