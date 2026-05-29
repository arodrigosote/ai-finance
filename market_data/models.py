from django.db import models


class Asset(models.Model):
    class AssetType(models.TextChoices):
        ETF = "ETF", "ETF"
        STOCK = "STOCK", "Stock"
        INDEX = "INDEX", "Index"
        OTHER = "OTHER", "Other"

    symbol = models.CharField(max_length=24, unique=True)
    name = models.CharField(max_length=255, blank=True)
    asset_type = models.CharField(
        max_length=16, choices=AssetType.choices, default=AssetType.ETF
    )
    currency = models.CharField(max_length=8, default="USD")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["symbol"]

    def save(self, *args, **kwargs):
        self.symbol = self.symbol.upper().strip()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.symbol


class PriceBar(models.Model):
    asset = models.ForeignKey(Asset, on_delete=models.CASCADE, related_name="prices")
    date = models.DateField()
    open = models.DecimalField(max_digits=14, decimal_places=4)
    high = models.DecimalField(max_digits=14, decimal_places=4)
    low = models.DecimalField(max_digits=14, decimal_places=4)
    close = models.DecimalField(max_digits=14, decimal_places=4)
    adj_close = models.DecimalField(max_digits=14, decimal_places=4)
    volume = models.BigIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["asset__symbol", "date"]
        constraints = [
            models.UniqueConstraint(
                fields=["asset", "date"], name="unique_pricebar_asset_date"
            )
        ]
        indexes = [
            models.Index(fields=["asset", "date"], name="market_data_asset_i_3fbb95_idx"),
            models.Index(fields=["date"], name="market_data_date_8360b1_idx"),
        ]

    def __str__(self):
        return f"{self.asset.symbol} {self.date}"
