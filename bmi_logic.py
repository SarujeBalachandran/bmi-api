def berechne_bmi(gewicht: float, groesse: float) -> float:
    """Berechne den Body-Mass-Index (BMI)."""
    return gewicht / (groesse ** 2)

def kategorie_bmi(bmi: float) -> str:
    """Bestimme die BMI-Kategorie nach WHO-Empfehlung."""
    if bmi < 18.5:
        return "Untergewicht"
    elif bmi < 25:
        return "Normalgewicht"
    elif bmi < 30:
        return "Übergewicht"
    elif bmi < 35:
        return "Adipositas Grad I"
    elif bmi < 40:
        return "Adipositas Grad II"
    else:
        return "Adipositas Grad III"
