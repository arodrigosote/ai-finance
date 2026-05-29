from django.core.management.base import BaseCommand, CommandError

from market_data.services import PriceSyncService


class Command(BaseCommand):
    help = "Download OHLCV history for a ticker using yfinance."

    def add_arguments(self, parser):
        parser.add_argument("--symbol", default="XLK")
        parser.add_argument("--period", default="max")
        parser.add_argument("--start")
        parser.add_argument("--end")

    def handle(self, *args, **options):
        if options["start"] and options["period"] != "max":
            raise CommandError("Use either --period or --start/--end, not both.")

        result = PriceSyncService().sync(
            symbol=options["symbol"],
            period=options["period"],
            start=options["start"],
            end=options["end"],
        )
        asset = result["asset"]
        self.stdout.write(
            self.style.SUCCESS(
                f"{asset.symbol}: {result['created']} created, "
                f"{result['updated']} updated, {result['total']} fetched."
            )
        )
