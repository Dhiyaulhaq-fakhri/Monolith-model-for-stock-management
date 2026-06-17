import pandas as pd

from services.model_loader import (
    deadstock_model,
    forecast_model
)


def create_features(df):

    df["avg_4_week"] = df[
        ["week_1", "week_2", "week_3", "week_4"]
    ].mean(axis=1)

    df["max_4_week"] = df[
        ["week_1", "week_2", "week_3", "week_4"]
    ].max(axis=1)

    df["min_4_week"] = df[
        ["week_1", "week_2", "week_3", "week_4"]
    ].min(axis=1)

    df["delta"] = (
        df["week_4"] -
        df["week_3"]
    )

    return df


def predict_deadstock(df):

    X_deadstock = df[
        [
            "STOCK",
            "total_transaksi",
            "days_since_last_sale"
        ]
    ]

    df["status_produk"] = (
        deadstock_model.predict(
            X_deadstock
        )
    )

    proba = deadstock_model.predict_proba(
        X_deadstock
    )

    df["confidence"] = (
        proba.max(axis=1) * 100
    ).round(2)

    return df


def predict_forecast(df):

    X_forecast = df[
        [
            "week_1",
            "week_2",
            "week_3",
            "week_4",
            "avg_4_week",
            "max_4_week",
            "min_4_week",
            "delta",
            "is_holiday",
            "month"
        ]
    ]

    df["forecast_pct"] = (
        forecast_model.predict(
            X_forecast
        )
    )

    df["forecast_pct"] = (
        df["forecast_pct"]
        .astype(float)
        .round(2)
    )

    return df


def trend_label(pct):

    if pct > 20:
        return "Naik Tajam"

    elif pct > 5:
        return "Naik"

    elif pct < -20:
        return "Turun Tajam"

    elif pct < -5:
        return "Turun"

    return "Stabil"


def create_trend(df):

    df["trend"] = (
        df["forecast_pct"]
        .apply(trend_label)
    )

    return df


def recommendation(row):

    if row["status_produk"] == "DeadStock":
        return "Promo / Clearance"

    if row["status_produk"] == "KurangLaku":
        return "Kurangi Restok"

    if row["forecast_pct"] > 20:
        return "Tambah Stok"

    if row["forecast_pct"] < -20:
        return "Kurangi Pembelian"

    return "Pertahankan"


def create_recommendation(df):

    df["recommendation"] = (
        df.apply(
            recommendation,
            axis=1
        )
    )

    return df