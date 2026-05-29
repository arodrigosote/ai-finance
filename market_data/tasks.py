from celery import shared_task

from .services import PriceSyncService


@shared_task
def sync_prices_task(symbol="XLK", period="1mo"):
    return PriceSyncService().sync(symbol=symbol, period=period)
