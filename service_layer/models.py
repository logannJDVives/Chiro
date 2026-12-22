class Lid:
    def __init__(
        self,
        naam: str,
        groep: str,
        geboortedatum: str = "",
        telefoon_ouder: str = "",
        id: int | None = None,
    ):
        self.id = id
        self.naam = naam
        self.groep = groep
        self.geboortedatum = geboortedatum
        self.telefoon_ouder = telefoon_ouder

    def __str__(self) -> str:
        return (
            f"[{self.id}] {self.naam} | Groep: {self.groep} | "
            f"Geb: {self.geboortedatum or '-'} | Tel: {self.telefoon_ouder or '-'}"
        )


class Aanwezigheid:
    def __init__(
        self,
        lid_id: int,
        datum: str,
        activiteit: str,
        aanwezig: bool,
        id: int | None = None,
        lid_naam: str = "",
        groep: str = "",
    ):
        self.id = id
        self.lid_id = lid_id
        self.datum = datum
        self.activiteit = activiteit
        self.aanwezig = bool(aanwezig)
        self.lid_naam = lid_naam
        self.groep = groep

    def status_tekst(self) -> str:
        return "Aanwezig" if self.aanwezig else "Afwezig"

    def __str__(self) -> str:
        naam_info = f"{self.lid_naam} ({self.groep})" if self.lid_naam else f"Lid ID {self.lid_id}"
        return f"{self.datum} | {self.activiteit} | {naam_info} -> {self.status_tekst()}"