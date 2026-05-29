# Generated manually for the initial finance analytics schema.

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [("market_data", "0001_initial")]

    operations = [
        migrations.CreateModel(
            name="TechnicalIndicator",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("date", models.DateField()),
                ("return_pct", models.DecimalField(blank=True, decimal_places=6, max_digits=12, null=True)),
                ("drawdown", models.DecimalField(blank=True, decimal_places=6, max_digits=12, null=True)),
                ("ma20", models.DecimalField(blank=True, decimal_places=4, max_digits=14, null=True)),
                ("ma50", models.DecimalField(blank=True, decimal_places=4, max_digits=14, null=True)),
                ("ma200", models.DecimalField(blank=True, decimal_places=4, max_digits=14, null=True)),
                ("volatility20", models.DecimalField(blank=True, decimal_places=6, max_digits=12, null=True)),
                ("volatility50", models.DecimalField(blank=True, decimal_places=6, max_digits=12, null=True)),
                ("rsi14", models.DecimalField(blank=True, decimal_places=4, max_digits=8, null=True)),
                ("relative_volume", models.DecimalField(blank=True, decimal_places=6, max_digits=12, null=True)),
                ("gap_pct", models.DecimalField(blank=True, decimal_places=6, max_digits=12, null=True)),
                (
                    "regime",
                    models.CharField(
                        choices=[
                            ("bull", "Bull market"),
                            ("bear", "Bear market"),
                            ("consolidation", "Consolidation"),
                            ("high_volatility", "High volatility"),
                            ("low_volatility", "Low volatility"),
                            ("unknown", "Unknown"),
                        ],
                        default="unknown",
                        max_length=32,
                    ),
                ),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                (
                    "asset",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="indicators",
                        to="market_data.asset",
                    ),
                ),
            ],
            options={"ordering": ["asset__symbol", "date"]},
        ),
        migrations.AddIndex(
            model_name="technicalindicator",
            index=models.Index(fields=["asset", "date"], name="analytics_t_asset_i_8d13fe_idx"),
        ),
        migrations.AddIndex(
            model_name="technicalindicator",
            index=models.Index(fields=["regime"], name="analytics_t_regime_eef041_idx"),
        ),
        migrations.AddConstraint(
            model_name="technicalindicator",
            constraint=models.UniqueConstraint(
                fields=("asset", "date"), name="unique_indicator_asset_date"
            ),
        ),
    ]
