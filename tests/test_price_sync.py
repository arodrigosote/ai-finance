from dataclasses import dataclass
from datetime import date
from decimal import Decimal

import pytest

from market_data.models import Asset, PriceBar
from market_data.services import PriceSyncService


@dataclass(frozen=True)
class FakeBar:
    date: object
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    adj_close: Decimal
    volume: int


class FakeProvider:
    def fetch_metadata(self, symbol):
        return {"name": f"{symbol} Fund", "currency": "USD"}

    def fetch_history(self, symbol, period="max", start=None, end=None):
        return [
            FakeBar(
                date=date(2024, 1, 2),
                open=Decimal("100"),
                high=Decimal("101"),
                low=Decimal("99"),
                close=Decimal("100"),
                adj_close=Decimal("100"),
                volume=1000,
            )
        ]


@pytest.mark.django_db
def test_sync_prices_creates_and_updates_without_duplicates():
    service = PriceSyncService(provider=FakeProvider())

    first = service.sync(symbol="xlk")
    second = service.sync(symbol="XLK")

    assert first["created"] == 1
    assert second["created"] == 0
    assert second["updated"] == 1
    assert Asset.objects.get(symbol="XLK").name == "XLK Fund"
    assert PriceBar.objects.count() == 1
