from django.core.management import call_command
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Download prices and compute indicators for one ticker."

    def add_arguments(self, parser):
        parser.add_argument("--symbol", default="XLK")
        parser.add_argument("--period", default="max")
        parser.add_argument("--start")
        parser.add_argument("--end")

    def handle(self, *args, **options):
        sync_args = ["--symbol", options["symbol"], "--period", options["period"]]
        if options["start"]:
            sync_args.extend(["--start", options["start"]])
        if options["end"]:
            sync_args.extend(["--end", options["end"]])

        call_command("sync_prices", *sync_args)
        call_command("compute_indicators", "--symbol", options["symbol"])
