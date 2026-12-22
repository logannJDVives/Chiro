from service_layer.chiro_service import ChiroService
from service_layer.export_service import export_aanwezigheden_csv
from service_layer.models import Lid, Aanwezigheid


def run_menu(service: ChiroService, export_folder: str) -> None:
    while True:
        print("\n=== Chiro Leden & Aanwezigheden ===")
        print("1. Leden bekijken")
        print("2. Nieuw lid toevoegen")
        print("3. Lid wijzigen")
        print("4. Lid verwijderen")
        print("5. Aanwezigheid registreren")
        print("6. Aanwezigheden opzoeken")
        print("7. Rapport exporteren naar CSV")
        print("0. Afsluiten")

        keuze = input("Maak een keuze: ").strip()

        if keuze == "1":
            _toon_leden(service)
        elif keuze == "2":
            _lid_toevoegen(service)
        elif keuze == "3":
            _lid_wijzigen(service)
        elif keuze == "4":
            _lid_verwijderen(service)
        elif keuze == "5":
            _aanwezigheid_registreren(service)
        elif keuze == "6":
            _toon_aanwezigheden(service)
        elif keuze == "7":
            _exporteer_csv(service, export_folder)
        elif keuze == "0":
            print("Tot de volgende zondag!")
            break
        else:
            print("Ongeldige keuze, probeer opnieuw.")


def _toon_leden(service: ChiroService) -> None:
    groep = input("Filter op groep (laat leeg voor alle leden): ").strip() or None
    leden = service.get_leden(groep=groep)
    if not leden:
        print("Geen leden gevonden.")
        return
    print("\n--- Ledenlijst ---")
    for lid in leden:
        print(lid)


def _lid_toevoegen(service: ChiroService) -> None:
    naam = input("Naam: ").strip()
    groep = input("Groep (bv. ribbels, rakwi, aspi): ").strip()
    geboortedatum = input("Geboortedatum (YYYY-MM-DD, optioneel): ").strip()
    telefoon = input("Telefoon ouder (optioneel): ").strip()

    if not naam or not groep:
        print("Naam en groep zijn verplicht.")
        return

    nieuw_lid = service.add_lid(Lid(naam=naam, groep=groep, geboortedatum=geboortedatum, telefoon_ouder=telefoon))
    print(f"Lid toegevoegd: {nieuw_lid}")


def _lid_wijzigen(service: ChiroService) -> None:
    _toon_leden(service)
    lid_id_str = input("Geef het ID van het lid dat je wilt wijzigen: ").strip()
    if not lid_id_str.isdigit():
        print("Ongeldig ID.")
        return

    lid = service.get_lid_by_id(int(lid_id_str))
    if not lid:
        print("Lid niet gevonden.")
        return

    print("Laat een veld leeg om de huidige waarde te behouden.")
    nieuwe_naam = input(f"Naam ({lid.naam}): ").strip()
    nieuwe_groep = input(f"Groep ({lid.groep}): ").strip()
    nieuwe_geb = input(f"Geboortedatum ({lid.geboortedatum}): ").strip()
    nieuwe_tel = input(f"Telefoon ouder ({lid.telefoon_ouder}): ").strip()

    if nieuwe_naam:
        lid.naam = nieuwe_naam
    if nieuwe_groep:
        lid.groep = nieuwe_groep
    if nieuwe_geb:
        lid.geboortedatum = nieuwe_geb
    if nieuwe_tel:
        lid.telefoon_ouder = nieuwe_tel

    if service.update_lid(lid):
        print(f"Lid bijgewerkt: {lid}")
    else:
        print("Kon lid niet bijwerken.")


def _lid_verwijderen(service: ChiroService) -> None:
    _toon_leden(service)
    lid_id_str = input("Geef het ID van het lid dat je wilt verwijderen: ").strip()
    if not lid_id_str.isdigit():
        print("Ongeldig ID.")
        return

    bevestig = input("Ben je zeker? Dit verwijdert ook de aanwezigheden (j/n): ").strip().lower()
    if bevestig == "j":
        if service.delete_lid(int(lid_id_str)):
            print("Lid verwijderd.")
        else:
            print("Lid niet gevonden.")


def _aanwezigheid_registreren(service: ChiroService) -> None:
    groep = input("Voor welke groep wil je aanwezigheden ingeven? (laat leeg voor alle): ").strip() or None
    leden = service.get_leden(groep=groep)
    if not leden:
        print("Geen leden gevonden om aanwezigheden voor te registreren.")
        return

    datum = input("Datum (YYYY-MM-DD): ").strip()
    activiteit = input("Activiteit (bv. Zondagnamiddag): ").strip()
    if not datum or not activiteit:
        print("Datum en activiteit zijn verplicht.")
        return

    print("Geef per lid 'j' (aanwezig) of 'n' (afwezig) in:")
    for lid in leden:
        antwoord = input(f"  {lid.naam} ({lid.groep}) [j/n]: ").strip().lower()
        aanwezig = antwoord == "j"
        service.add_aanwezigheid(
            Aanwezigheid(lid_id=lid.id, datum=datum, activiteit=activiteit, aanwezig=aanwezig)
        )
    print("Aanwezigheden opgeslagen!")


def _toon_aanwezigheden(service: ChiroService) -> None:
    datum = input("Filter op datum YYYY-MM-DD (leeg voor alles): ").strip() or None
    groep = input("Filter op groep (leeg voor alles): ").strip() or None
    lijst = service.get_aanwezigheden(datum=datum, groep=groep)
    if not lijst:
        print("Geen aanwezigheden gevonden.")
        return
    print("\n--- Aanwezigheden ---")
    for item in lijst:
        print(item)


def _exporteer_csv(service: ChiroService, export_folder: str) -> None:
    groep = input("Filter op groep voor het rapport (leeg voor alles): ").strip() or None
    lijst = service.get_aanwezigheden(groep=groep)
    if not lijst:
        print("Geen aanwezigheden om te exporteren.")
        return

    bestandsnaam = f"aanwezigheden_{groep.lower()}.csv" if groep else "aanwezigheden_alle.csv"
    pad = export_aanwezigheden_csv(lijst, export_folder=export_folder, bestandsnaam=bestandsnaam)
    print(f"Rapport opgeslagen naar: {pad}")