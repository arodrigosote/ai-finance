from django.db import models

from market_data.models import Asset


class TechnicalIndicator(models.Model):
    class Regime(models.TextChoices):
        BULL = "bull", "Bull market"
        BEAR = "bear", "Bear market"
        CONSOLIDATION = "consolidation", "Consolidation"
        HIGH_VOLATILITY = "high_volatility", "High volatility"
        LOW_VOLATILITY = "low_volatility", "Low volatility"
        UNKNOWN = "unknown", "Unknown"

    asset = models.ForeignKey(Asset, on_delete=models.CASCADE, related_name="indicators")
    date = models.DateField()
    return_pct = models.DecimalField(max_digits=12, decimal_places=6, null=True, blank=True)
    drawdown = models.DecimalField(max_digits=12, decimal_places=6, null=True, blank=True)
    ma20 = models.DecimalField(max_digits=14, decimal_places=4, null=True, blank=True)
    ma50 = models.DecimalField(max_digits=14, decimal_places=4, null=True, blank=True)
    ma200 = models.DecimalField(max_digits=14, decimal_places=4, null=True, blank=True)
    volatility20 = models.DecimalField(max_digits=12, decimal_places=6, null=True, blank=True)
    volatility50 = models.DecimalField(max_digits=12, decimal_places=6, null=True, blank=True)
    rsi14 = models.DecimalField(max_digits=8, decimal_places=4, null=True, blank=True)
    relative_volume = models.DecimalField(max_digits=12, decimal_places=6, null=True, blank=True)
    gap_pct = models.DecimalField(max_digits=12, decimal_places=6, null=True, blank=True)
    regime = models.CharField(
        max_length=32, choices=Regime.choices, default=Regime.UNKNOWN
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["asset__symbol", "date"]
        constraints = [
            models.UniqueConstraint(
                fields=["asset", "date"], name="unique_indicator_asset_date"
            )
        ]
        indexes = [
            models.Index(fields=["asset", "date"], name="analytics_t_asset_i_8d13fe_idx"),
            models.Index(fields=["regime"], name="analytics_t_regime_eef041_idx"),
        ]

    def __str__(self):
        return f"{self.asset.symbol} indicators {self.date}"
