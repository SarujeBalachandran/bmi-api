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


def main():
    print("=== BMI Rechner ===")
    try:
        gewicht = float(input("Bitte Gewicht in kg eingeben: "))
        groesse_cm = float(input("Bitte Größe in cm eingeben: "))

        groesse_m = groesse_cm / 100  # cm → m
        bmi = berechne_bmi(gewicht, groesse_m)
        kategorie = kategorie_bmi(bmi)

        print(f"\nDein BMI beträgt: {bmi:.1f}")
        print(f"Kategorie: {kategorie}")
    except ValueError:
        print("Ungültige Eingabe! Bitte Zahlen eingeben.")


if __name__ == "__main__":
    main()