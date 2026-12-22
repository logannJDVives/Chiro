import csv
from pathlib import Path
from service_layer.models import Aanwezigheid


def export_aanwezigheden_csv(
    aanwezigheden: list[Aanwezigheid],
    export_folder: str = "exports",
    bestandsnaam: str = "aanwezigheden_rapport.csv",
) -> Path:
    """Exporteert een lijst van Aanwezigheid-objecten naar een CSV-bestand."""
    folder = Path(export_folder)
    folder.mkdir(parents=True, exist_ok=True)
    file_path = folder / bestandsnaam

    with open(file_path, mode="w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(["ID", "Datum", "Activiteit", "Groep", "Naam", "Status"])

        for a in aanwezigheden:
            writer.writerow([
                a.id,
                a.datum,
                a.activiteit,
                a.groep,
                a.lid_naam,
                a.status_tekst(),
            ])

    return file_path