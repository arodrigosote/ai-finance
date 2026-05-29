from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from unittest.mock import patch

import pytest
from django.core.management import call_command

from analytics.models import TechnicalIndicator
from market_data.models import PriceBar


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
        return {"name": symbol, "currency": "USD"}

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
def test_refresh_asset_command_runs_full_pipeline():
    with patch("market_data.services.YFinanceProvider", return_value=FakeProvider()):
        call_command("refresh_asset", "--symbol", "XLK", "--period", "max")

    assert PriceBar.objects.count() == 1
    assert TechnicalIndicator.objects.count() == 1
