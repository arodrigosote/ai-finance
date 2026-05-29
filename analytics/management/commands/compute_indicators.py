from django.core.management.base import BaseCommand, CommandError

from analytics.services import IndicatorService
from market_data.models import Asset


class Command(BaseCommand):
    help = "Compute technical indicators for a ticker."

    def add_arguments(self, parser):
        parser.add_argument("--symbol", default="XLK")

    def handle(self, *args, **options):
        symbol = options["symbol"].upper().strip()
        if not Asset.objects.filter(symbol=symbol).exists():
            raise CommandError(f"Asset {symbol} does not exist. Run sync_prices first.")

        result = IndicatorService().compute_for_symbol(symbol)
        asset = result["asset"]
        self.stdout.write(
            self.style.SUCCESS(
                f"{asset.symbol}: {result['created']} indicators created, "
                f"{result['updated']} updated."
            )
        )
