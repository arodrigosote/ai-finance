from django.contrib import admin

from .models import Asset, PriceBar


@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ("symbol", "name", "asset_type", "currency", "is_active")
    list_filter = ("asset_type", "currency", "is_active")
    search_fields = ("symbol", "name")


@admin.register(PriceBar)
class PriceBarAdmin(admin.ModelAdmin):
    list_display = ("asset", "date", "open", "high", "low", "close", "volume")
    list_filter = ("asset",)
    date_hierarchy = "date"
    search_fields = ("asset__symbol",)
