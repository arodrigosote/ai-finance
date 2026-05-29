from django.core.management import call_command
from django.core.management.base import BaseCommand

from market_data.models import Asset


class Command(BaseCommand):
    help = "Refresh prices and indicators for all active tickers."

    def add_arguments(self, parser):
        parser.add_argument("--period", default="1mo")

    def handle(self, *args, **options):
        symbols = list(
            Asset.objects.filter(is_active=True).order_by("symbol").values_list("symbol", flat=True)
        )
        if not symbols:
            symbols = ["XLK"]

        for symbol in symbols:
            call_command("refresh_asset", "--symbol", symbol, "--period", options["period"])
