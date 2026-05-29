from datetime import date
from decimal import Decimal

import pytest
from django.db import IntegrityError

from market_data.models import Asset, PriceBar


@pytest.mark.django_db
def test_asset_symbol_is_normalized():
    asset = Asset.objects.create(symbol=" xlk ", name="Technology Select Sector SPDR")

    assert asset.symbol == "XLK"


@pytest.mark.django_db
def test_pricebar_is_unique_by_asset_and_date():
    asset = Asset.objects.create(symbol="XLK")
    payload = {
        "asset": asset,
        "date": date(2024, 1, 2),
        "open": Decimal("100.0000"),
        "high": Decimal("101.0000"),
        "low": Decimal("99.0000"),
        "close": Decimal("100.5000"),
        "adj_close": Decimal("100.5000"),
        "volume": 1000,
    }
    PriceBar.objects.create(**payload)

    with pytest.raises(IntegrityError):
        PriceBar.objects.create(**payload)
