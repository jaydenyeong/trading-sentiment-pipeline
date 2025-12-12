from binance_client import get_binance_client
import pandas as pd

def fetch_ohlcv(symbol="BTCUSDT", interval="1h", limit=100):
    client = get_binance_client()
    raw = client.get_klines(symbol=symbol, interval=interval, limit=limit)

    df = pd.DataFrame(raw, columns=[
        "open_time", "open", "high", "low", "close", "volume",
        "close_time", "quote_asset_volume", "num_trades",
        "taker_buy_base", "taker_buy_quote", "ignore"
    ])

    df["timestamp"] = pd.to_datetime(df["open_time"], unit='ms')
    df = df[["timestamp", "open", "high", "low", "close", "volume"]]
    return df