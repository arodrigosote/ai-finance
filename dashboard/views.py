import csv
import math

import pandas as pd
import plotly.graph_objects as go
from django.http import Http404, HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse

from analytics.models import TechnicalIndicator
from market_data.models import Asset, PriceBar


def index(request):
    symbol = request.GET.get("symbol")
    if symbol:
        return redirect(reverse("dashboard:asset_detail", args=[symbol.upper().strip()]))

    assets = Asset.objects.order_by("symbol")
    default_asset = Asset.objects.filter(symbol="XLK").first() or assets.first()
    return render(
        request,
        "dashboard/index.html",
        {"assets": assets, "default_asset": default_asset},
    )


def asset_detail(request, symbol):
    asset = Asset.objects.filter(symbol=symbol.upper().strip()).first()
    if not asset:
        raise Http404(f"No existe el activo {symbol}. Ejecuta refresh_asset primero.")

    frame = _asset_frame(asset)
    summary = _summary(asset, frame)
    charts = _charts(frame)
    tables = _tables(frame)

    return render(
        request,
        "dashboard/asset_detail.html",
        {
            "asset": asset,
            "summary": summary,
            "charts": charts,
            "tables": tables,
        },
    )


def export_prices_csv(request, symbol):
    asset = _get_asset(symbol)
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = f'attachment; filename="{asset.symbol}_prices.csv"'
    writer = csv.writer(response)
    writer.writerow(["date", "open", "high", "low", "close", "adj_close", "volume"])
    for price in PriceBar.objects.filter(asset=asset).order_by("date"):
        writer.writerow(
            [
                price.date,
                price.open,
                price.high,
                price.low,
                price.close,
                price.adj_close,
                price.volume,
            ]
        )
    return response


def export_enriched_csv(request, symbol):
    asset = _get_asset(symbol)
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = f'attachment; filename="{asset.symbol}_dataset.csv"'
    writer = csv.writer(response)
    columns = [
        "date",
        "open",
        "high",
        "low",
        "close",
        "volume",
        "return_pct",
        "drawdown",
        "ma20",
        "ma50",
        "ma200",
        "volatility20",
        "volatility50",
        "rsi14",
        "relative_volume",
        "gap_pct",
        "regime",
    ]
    writer.writerow(columns)
    frame = _asset_frame(asset)
    for row in frame.to_dict("records"):
        writer.writerow([_csv_value(row.get(column, "")) for column in columns])
    return response


def _get_asset(symbol):
    asset = Asset.objects.filter(symbol=symbol.upper().strip()).first()
    if not asset:
        raise Http404(f"No existe el activo {symbol}.")
    return asset


def _csv_value(value):
    if value is None:
        return ""
    if isinstance(value, float) and math.isnan(value):
        return ""
    return value


def _asset_frame(asset):
    prices = pd.DataFrame(
        PriceBar.objects.filter(asset=asset)
        .order_by("date")
        .values("date", "open", "high", "low", "close", "adj_close", "volume")
    )
    indicators = pd.DataFrame(
        TechnicalIndicator.objects.filter(asset=asset)
        .order_by("date")
        .values(
            "date",
            "return_pct",
            "drawdown",
            "ma20",
            "ma50",
            "ma200",
            "volatility20",
            "volatility50",
            "rsi14",
            "relative_volume",
            "gap_pct",
            "regime",
        )
    )
    if prices.empty:
        return prices
    frame = prices.merge(indicators, on="date", how="left") if not indicators.empty else prices
    for column in frame.columns:
        if column != "date" and column != "regime":
            frame[column] = pd.to_numeric(frame[column], errors="coerce")
    return frame


def _summary(asset, frame):
    if frame.empty:
        return {"asset": asset, "rows": 0}

    first = frame.iloc[0]
    last = frame.iloc[-1]
    return_pct = (last["close"] / first["close"] - 1) if first["close"] else None
    max_drawdown = frame["drawdown"].min() if "drawdown" in frame else None
    return {
        "rows": len(frame),
        "start": first["date"],
        "end": last["date"],
        "last_close": last["close"],
        "return_pct": return_pct,
        "max_drawdown": max_drawdown,
        "volatility20": last.get("volatility20"),
        "regime": last.get("regime", "unknown"),
    }


def _charts(frame):
    if frame.empty:
        return {}
    charts = {}
    charts["price"] = _price_chart(frame)
    charts["volume"] = _bar_line_chart(
        frame, "volume", "relative_volume", "Volumen", "Volumen relativo"
    )
    charts["drawdown"] = _line_chart(frame, "drawdown", "Drawdown")
    charts["volatility"] = _line_chart(frame, "volatility20", "Volatilidad 20D")
    charts["returns"] = _bar_chart(frame, "return_pct", "Returns diarios")
    return charts


def _price_chart(frame):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=frame["date"], y=frame["close"], name="Close"))
    for column in ["ma20", "ma50", "ma200"]:
        if column in frame:
            fig.add_trace(go.Scatter(x=frame["date"], y=frame[column], name=column.upper()))
    fig.update_layout(template="plotly_white", height=460, margin=dict(l=32, r=16, t=32, b=32))
    return fig.to_html(full_html=False, include_plotlyjs=False)


def _line_chart(frame, column, title):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=frame["date"], y=frame[column], name=title))
    fig.update_layout(template="plotly_white", height=320, margin=dict(l=32, r=16, t=32, b=32))
    return fig.to_html(full_html=False, include_plotlyjs=False)


def _bar_chart(frame, column, title):
    fig = go.Figure()
    fig.add_trace(go.Bar(x=frame["date"], y=frame[column], name=title))
    fig.update_layout(template="plotly_white", height=320, margin=dict(l=32, r=16, t=32, b=32))
    return fig.to_html(full_html=False, include_plotlyjs=False)


def _bar_line_chart(frame, bar_column, line_column, bar_title, line_title):
    fig = go.Figure()
    fig.add_trace(go.Bar(x=frame["date"], y=frame[bar_column], name=bar_title))
    if line_column in frame:
        fig.add_trace(
            go.Scatter(x=frame["date"], y=frame[line_column], name=line_title, yaxis="y2")
        )
        fig.update_layout(yaxis2=dict(overlaying="y", side="right"))
    fig.update_layout(template="plotly_white", height=320, margin=dict(l=32, r=16, t=32, b=32))
    return fig.to_html(full_html=False, include_plotlyjs=False)


def _tables(frame):
    if frame.empty or "return_pct" not in frame:
        return {}

    enriched = frame.dropna(subset=["return_pct"]).copy()
    crosses = _crosses(frame)
    return {
        "best_days": enriched.nlargest(10, "return_pct").to_dict("records"),
        "worst_days": enriched.nsmallest(10, "return_pct").to_dict("records"),
        "largest_drawdowns": frame.nsmallest(10, "drawdown").to_dict("records"),
        "crosses": crosses,
    }


def _crosses(frame):
    if "ma50" not in frame or "ma200" not in frame:
        return []
    signal = frame[["date", "ma50", "ma200"]].dropna().copy()
    signal["spread"] = signal["ma50"] - signal["ma200"]
    signal["previous_spread"] = signal["spread"].shift(1)
    rows = []
    for row in signal.dropna().to_dict("records"):
        if row["previous_spread"] <= 0 < row["spread"]:
            rows.append({"date": row["date"], "type": "Golden Cross"})
        elif row["previous_spread"] >= 0 > row["spread"]:
            rows.append({"date": row["date"], "type": "Death Cross"})
    return rows[-20:]
