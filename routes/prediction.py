from fastapi import APIRouter
from fastapi import Request
from fastapi import UploadFile
from fastapi import File
from fastapi.responses import FileResponse

from fastapi.templating import Jinja2Templates

import pandas as pd

from services.prediction_services import (
    create_features,
    predict_deadstock,
    predict_forecast,
    create_trend,
    create_recommendation
)

from services.validation_services import (
    validate_csv
)

router = APIRouter()

templates = Jinja2Templates(
    directory="templates"
)

@router.get("/")
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "error": None
        }
    )
    
@router.post("/predict")
async def predict(
    request: Request,
    file: UploadFile = File(...)
):

    df = pd.read_csv(file.file)

    missing_columns = validate_csv(df)

    if missing_columns:

        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "error":
                "Kolom berikut tidak ditemukan: "
                + ", ".join(missing_columns)
            }
        )


    df = create_features(df)
    
    df = predict_deadstock(df)

    df = predict_forecast(df)

    df = create_trend(df)

    df = create_recommendation(df)

    result_df = df[
        [
            "PRODUCT_NAME",
            "status_produk",
            "confidence",
            "forecast_pct",
            "trend",
            "recommendation"
        ]
    ]
    
    total_produk = len(df)

    aman = len(
        df[
            df["status_produk"] == "Aman"
        ]
    )

    kurang_laku = len(
        df[
            df["status_produk"] == "KurangLaku"
        ]
    )

    deadstock = len(
        df[
            df["status_produk"] == "DeadStock"
        ]
    )
    
    naik = len(
        df[
            df["trend"].isin(
                ["Naik", "Naik Tajam"]
            )
        ]
    )

    stabil = len(
        df[
            df["trend"] == "Stabil"
        ]
    )

    turun = len(
        df[
            df["trend"].isin(
                ["Turun", "Turun Tajam"]
            )
        ]
    )

    hasil = result_df.to_dict(
        orient="records"
    )
    
    output_file = (
        "outputs/result.csv"
    )

    result_df.to_csv(
        output_file,
        index=False
    )

    return templates.TemplateResponse(
        request=request,
        name="result.html",
        context={
            "hasil": hasil,

            "download_file": "result.csv",

            "total_produk": total_produk,
            "aman": aman,
            "kurang_laku": kurang_laku,
            "deadstock": deadstock,

            "naik": naik,
            "stabil": stabil,
            "turun": turun
        }
    )
    
@router.get("/download")
async def download():

    return FileResponse(
        path="outputs/result.csv",
        filename="hasil_prediksi.csv",
        media_type="text/csv"
    )