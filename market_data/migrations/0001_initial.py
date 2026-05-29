# Generated manually for the initial finance analytics schema.

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Asset",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("symbol", models.CharField(max_length=24, unique=True)),
                ("name", models.CharField(blank=True, max_length=255)),
                (
                    "asset_type",
                    models.CharField(
                        choices=[
                            ("ETF", "ETF"),
                            ("STOCK", "Stock"),
                            ("INDEX", "Index"),
                            ("OTHER", "Other"),
                        ],
                        default="ETF",
                        max_length=16,
                    ),
                ),
                ("currency", models.CharField(default="USD", max_length=8)),
                ("is_active", models.BooleanField(default=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={"ordering": ["symbol"]},
        ),
        migrations.CreateModel(
            name="PriceBar",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("date", models.DateField()),
                ("open", models.DecimalField(decimal_places=4, max_digits=14)),
                ("high", models.DecimalField(decimal_places=4, max_digits=14)),
                ("low", models.DecimalField(decimal_places=4, max_digits=14)),
                ("close", models.DecimalField(decimal_places=4, max_digits=14)),
                ("adj_close", models.DecimalField(decimal_places=4, max_digits=14)),
                ("volume", models.BigIntegerField()),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                (
                    "asset",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="prices",
                        to="market_data.asset",
                    ),
                ),
            ],
            options={"ordering": ["asset__symbol", "date"]},
        ),
        migrations.AddIndex(
            model_name="pricebar",
            index=models.Index(fields=["asset", "date"], name="market_data_asset_i_3fbb95_idx"),
        ),
        migrations.AddIndex(
            model_name="pricebar",
            index=models.Index(fields=["date"], name="market_data_date_8360b1_idx"),
        ),
        migrations.AddConstraint(
            model_name="pricebar",
            constraint=models.UniqueConstraint(
                fields=("asset", "date"), name="unique_pricebar_asset_date"
            ),
        ),
    ]
