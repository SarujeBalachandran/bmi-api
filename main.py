from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from typing import Optional
from bmi_logic import berechne_bmi, kategorie_bmi


class BMIRequest(BaseModel):
    gewicht: float
    groesse_cm: float


class BMIResponse(BaseModel):
    gewicht: float
    groesse_cm: float
    bmi: float
    kategorie: str
    hinweis: Optional[str] = None


app = FastAPI(title="BMIRechnerAPI")


@app.get("/")
def root():
    # Wenn jemand nur http://127.0.0.1:8000 aufruft,
    # wird er automatisch auf /docs weitergeleitet.
    return RedirectResponse(url="/docs")


@app.post("/bmi-berechnen", response_model=BMIResponse)
async def bmi_berechner(req: BMIRequest):
    groesse_m = req.groesse_cm / 100.0
    bmi_wert = berechne_bmi(req.gewicht, groesse_m)
    kat = kategorie_bmi(bmi_wert)

    hinweis_text: Optional[str] = None
    if kat == "Untergewicht":
        hinweis_text = "Der BMI liegt im Bereich Untergewicht."
    elif kat == "Normalgewicht":
        hinweis_text = "Der BMI liegt im gesunden Normalbereich."
    elif kat == "Übergewicht":
        hinweis_text = "Der BMI liegt im Bereich Übergewicht."
    else:
        hinweis_text = "Der BMI liegt im Bereich Adipositas."

    return BMIResponse(
        gewicht=req.gewicht,
        groesse_cm=req.groesse_cm,
        bmi=round(bmi_wert, 1),
        kategorie=kat,
        hinweis=hinweis_text
    )
