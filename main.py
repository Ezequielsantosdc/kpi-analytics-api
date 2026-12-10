from datetime import date
from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(title="KPI Analytics API", version="1.0.0", description="API demonstrativa para indicadores operacionais.")

class KPI(BaseModel):
    name: str
    value: float
    unit: str
    period: str
    status: str

DATA = [
    KPI(name="OTIF", value=94.2, unit="%", period="2026-01", status="healthy"),
    KPI(name="Custo por km", value=4.87, unit="BRL/km", period="2026-01", status="attention"),
    KPI(name="Utilização da frota", value=81.6, unit="%", period="2026-01", status="healthy"),
    KPI(name="Lead time médio", value=2.4, unit="dias", period="2026-01", status="healthy"),
]

@app.get("/health")
def health():
    return {"status": "ok", "service": "kpi-analytics-api", "date": date.today().isoformat()}

@app.get("/api/v1/kpis", response_model=list[KPI])
def list_kpis(status: str | None = Query(default=None)):
    return [k for k in DATA if status is None or k.status == status]

@app.get("/api/v1/kpis/{name}", response_model=KPI)
def get_kpi(name: str):
    for kpi in DATA:
        if kpi.name.lower() == name.lower():
            return kpi
    return {"name": name, "value": 0, "unit": "n/a", "period": "n/a", "status": "not_found"}
