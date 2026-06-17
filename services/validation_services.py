def validate_csv(df):

    required_columns = [
        "PRODUCT_NAME",
        "STOCK",
        "total_transaksi",
        "days_since_last_sale",
        "week_1",
        "week_2",
        "week_3",
        "week_4",
        "is_holiday",
        "month"
    ]

    missing_columns = [
        col
        for col in required_columns
        if col not in df.columns
    ]

    return missing_columns