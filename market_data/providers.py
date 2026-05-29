from dataclasses import dataclass
from decimal import Decimal

import pandas as pd
import yfinance as yf


@dataclass(frozen=True)
class HistoricalBar:
    date: object
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    adj_close: Decimal
    volume: int


class YFinanceProvider:
    def fetch_history(self, symbol, period="max", start=None, end=None):
        ticker = yf.Ticker(symbol)
        kwargs = {"auto_adjust": False}
        if start or end:
            kwargs.update({"start": start, "end": end})
        else:
            kwargs["period"] = period
        frame = ticker.history(**kwargs)
        return self._normalize_frame(frame)

    def fetch_metadata(self, symbol):
        ticker = yf.Ticker(symbol)
        try:
            info = ticker.info or {}
        except Exception:
            info = {}
        return {
            "name": info.get("longName") or info.get("shortName") or symbol.upper(),
            "currency": info.get("currency") or "USD",
        }

    def _normalize_frame(self, frame):
        if frame is None or frame.empty:
            return []

        frame = frame.rename(columns={"Stock Splits": "StockSplits"})
        bars = []
        for index, row in frame.iterrows():
            if pd.isna(row.get("Open")) or pd.isna(row.get("Close")):
                continue
            close = self._decimal(row["Close"])
            bars.append(
                HistoricalBar(
                    date=index.date(),
                    open=self._decimal(row["Open"]),
                    high=self._decimal(row["High"]),
                    low=self._decimal(row["Low"]),
                    close=close,
                    adj_close=self._decimal(row.get("Adj Close", row["Close"])),
                    volume=int(row.get("Volume", 0) or 0),
                )
            )
        return bars

    def _decimal(self, value):
        return Decimal(str(round(float(value), 4)))
