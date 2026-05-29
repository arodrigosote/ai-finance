from django.contrib import admin

from .models import TechnicalIndicator


@admin.register(TechnicalIndicator)
class TechnicalIndicatorAdmin(admin.ModelAdmin):
    list_display = (
        "asset",
        "date",
        "return_pct",
        "drawdown",
        "ma20",
        "ma50",
        "ma200",
        "rsi14",
        "regime",
    )
    list_filter = ("asset", "regime")
    date_hierarchy = "date"
    search_fields = ("asset__symbol",)
