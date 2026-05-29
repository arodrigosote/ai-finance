from django.urls import path

from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.index, name="index"),
    path("asset/<str:symbol>/", views.asset_detail, name="asset_detail"),
    path("asset/<str:symbol>/prices.csv", views.export_prices_csv, name="export_prices_csv"),
    path(
        "asset/<str:symbol>/dataset.csv",
        views.export_enriched_csv,
        name="export_enriched_csv",
    ),
]
