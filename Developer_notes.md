# Developer Notes

## Menjalankan Project

Aktifkan virtual environment:

Windows:

```bash
venv\Scripts\activate
```

Jalankan aplikasi:

```bash
uvicorn main:app --reload
```

Akses:

```text
http://127.0.0.1:8000
```

---

## Install Dependency

Membuat virtual environment:

```bash
python -m venv venv
```

Aktivasi:

```bash
venv\Scripts\activate
```

Install package:

```bash
pip install -r requirements.txt
```

---

## Struktur Project

```text
routes/
services/
templates/
static/
saved_models/
```

---

## Model

Dead Stock:

```text
saved_models/deadstock_model.pkl
```

Demand Forecast:

```text
saved_models/forecast_model.pkl
```

---

## Training Notebook

Dead Stock:

```text
deadstock.ipynb
```

Forecast:

```text
forecast.ipynb
```
