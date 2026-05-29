from datetime import date, timedelta
from decimal import Decimal

import pytest

from analytics.models import TechnicalIndicator
from analytics.services import IndicatorService
from market_data.models import Asset, PriceBar


@pytest.mark.django_db
def test_indicator_service_computes_core_metrics():
    asset = Asset.objects.create(symbol="XLK")
    start = date(2024, 1, 1)
    for index in range(220):
        close = Decimal(100 + index)
        open_price = Decimal("120") if index == 1 else close
        PriceBar.objects.create(
            asset=asset,
            date=start + timedelta(days=index),
            open=open_price,
            high=close + Decimal("1"),
            low=close - Decimal("1"),
            close=close,
            adj_close=close,
            volume=1000 + index,
        )

    result = IndicatorService().compute_for_symbol("XLK")
    last = TechnicalIndicator.objects.get(asset=asset, date=start + timedelta(days=219))
    second = TechnicalIndicator.objects.get(asset=asset, date=start + timedelta(days=1))

    assert result["created"] == 220
    assert last.ma20 == Decimal("309.5000")
    assert last.ma50 == Decimal("294.5000")
    assert last.ma200 == Decimal("219.5000")
    assert last.drawdown == Decimal("0.000000")
    assert second.return_pct == Decimal("0.010000")
    assert second.gap_pct == Decimal("0.200000")
    assert last.regime == "bull"
