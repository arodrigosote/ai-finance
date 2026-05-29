from celery import shared_task

from .services import IndicatorService


@shared_task
def compute_indicators_task(symbol="XLK"):
    return IndicatorService().compute_for_symbol(symbol)
