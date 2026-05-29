from decimal import Decimal

import numpy as np
import pandas as pd
from django.db import transaction

from market_data.models import Asset, PriceBar

from .models import TechnicalIndicator


class IndicatorService:
    def compute_for_symbol(self, symbol="XLK"):
        asset = Asset.objects.get(symbol=symbol.upper().strip())
        return self.compute_for_asset(asset)

    @transaction.atomic
    def compute_for_asset(self, asset):
        prices = list(
            PriceBar.objects.filter(asset=asset)
            .order_by("date")
            .values("date", "open", "high", "low", "close", "volume")
        )
        if not prices:
            return {"asset": asset, "created": 0, "updated": 0, "total": 0}

        frame = pd.DataFrame(prices)
        numeric_columns = ["open", "high", "low", "close", "volume"]
        for column in numeric_columns:
            frame[column] = pd.to_numeric(frame[column], errors="coerce")

        frame["return_pct"] = frame["close"].pct_change()
        frame["rolling_high"] = frame["close"].cummax()
        frame["drawdown"] = frame["close"] / frame["rolling_high"] - 1
        frame["ma20"] = frame["close"].rolling(window=20, min_periods=20).mean()
        frame["ma50"] = frame["close"].rolling(window=50, min_periods=50).mean()
        frame["ma200"] = frame["close"].rolling(window=200, min_periods=200).mean()
        frame["volatility20"] = frame["return_pct"].rolling(window=20, min_periods=20).std()
        frame["volatility50"] = frame["return_pct"].rolling(window=50, min_periods=50).std()
        frame["avg_volume20"] = frame["volume"].rolling(window=20, min_periods=20).mean()
        frame["relative_volume"] = frame["volume"] / frame["avg_volume20"]
        frame["gap_pct"] = frame["open"] / frame["close"].shift(1) - 1
        frame["rsi14"] = self._rsi(frame["close"], window=14)
        frame["regime"] = frame.apply(self._classify_regime, axis=1)

        created = 0
        updated = 0
        for row in frame.to_dict("records"):
            _, was_created = TechnicalIndicator.objects.update_or_create(
                asset=asset,
                date=row["date"],
                defaults={
                    "return_pct": self._decimal_or_none(row["return_pct"], 6),
                    "drawdown": self._decimal_or_none(row["drawdown"], 6),
                    "ma20": self._decimal_or_none(row["ma20"], 4),
                    "ma50": self._decimal_or_none(row["ma50"], 4),
                    "ma200": self._decimal_or_none(row["ma200"], 4),
                    "volatility20": self._decimal_or_none(row["volatility20"], 6),
                    "volatility50": self._decimal_or_none(row["volatility50"], 6),
                    "rsi14": self._decimal_or_none(row["rsi14"], 4),
                    "relative_volume": self._decimal_or_none(row["relative_volume"], 6),
                    "gap_pct": self._decimal_or_none(row["gap_pct"], 6),
                    "regime": row["regime"],
                },
            )
            if was_created:
                created += 1
            else:
                updated += 1

        return {"asset": asset, "created": created, "updated": updated, "total": len(frame)}

    def _rsi(self, close, window=14):
        delta = close.diff()
        gains = delta.where(delta > 0, 0.0)
        losses = -delta.where(delta < 0, 0.0)
        avg_gain = gains.rolling(window=window, min_periods=window).mean()
        avg_loss = losses.rolling(window=window, min_periods=window).mean()
        rs = avg_gain / avg_loss.replace(0, np.nan)
        rsi = 100 - (100 / (1 + rs))
        rsi = rsi.mask((avg_loss == 0) & avg_gain.notna(), 100)
        return rsi

    def _classify_regime(self, row):
        if pd.notna(row["volatility20"]) and row["volatility20"] >= 0.03:
            return TechnicalIndicator.Regime.HIGH_VOLATILITY
        if pd.isna(row["ma50"]) or pd.isna(row["ma200"]):
            return TechnicalIndicator.Regime.UNKNOWN
        if row["close"] > row["ma200"] and row["ma50"] > row["ma200"]:
            return TechnicalIndicator.Regime.BULL
        if row["close"] < row["ma200"] and row["ma50"] < row["ma200"]:
            return TechnicalIndicator.Regime.BEAR
        if pd.notna(row["volatility20"]) and row["volatility20"] <= 0.01:
            return TechnicalIndicator.Regime.LOW_VOLATILITY
        return TechnicalIndicator.Regime.CONSOLIDATION

    def _decimal_or_none(self, value, places):
        if value is None or pd.isna(value) or np.isinf(value):
            return None
        quantizer = Decimal("1").scaleb(-places)
        return Decimal(str(value)).quantize(quantizer)
