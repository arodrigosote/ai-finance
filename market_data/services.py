from django.db import transaction

from .models import Asset, PriceBar
from .providers import YFinanceProvider


class PriceSyncService:
    def __init__(self, provider=None):
        self.provider = provider or YFinanceProvider()

    @transaction.atomic
    def sync(self, symbol="XLK", period="max", start=None, end=None):
        symbol = symbol.upper().strip()
        metadata = self.provider.fetch_metadata(symbol)
        asset, _ = Asset.objects.update_or_create(
            symbol=symbol,
            defaults={
                "name": metadata.get("name", symbol),
                "currency": metadata.get("currency", "USD"),
                "is_active": True,
            },
        )

        bars = self.provider.fetch_history(symbol, period=period, start=start, end=end)
        created = 0
        updated = 0

        for bar in bars:
            _, was_created = PriceBar.objects.update_or_create(
                asset=asset,
                date=bar.date,
                defaults={
                    "open": bar.open,
                    "high": bar.high,
                    "low": bar.low,
                    "close": bar.close,
                    "adj_close": bar.adj_close,
                    "volume": bar.volume,
                },
            )
            if was_created:
                created += 1
            else:
                updated += 1

        return {"asset": asset, "created": created, "updated": updated, "total": len(bars)}
