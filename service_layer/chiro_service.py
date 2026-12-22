from data_layer.database import Database
from service_layer.models import Lid, Aanwezigheid


class ChiroService:
    def __init__(self, db: Database):
        self.db = db

    # --- leden ---

    def add_lid(self, lid: Lid) -> Lid:
        with self.db.get_connection() as conn:
            cursor = conn.execute(
                """
                INSERT INTO leden (naam, groep, geboortedatum, telefoon_ouder)
                VALUES (?, ?, ?, ?)
                """,
                (lid.naam, lid.groep, lid.geboortedatum, lid.telefoon_ouder),
            )
            lid.id = cursor.lastrowid
            return lid

    def get_leden(self, groep: str | None = None) -> list[Lid]:
        with self.db.get_connection() as conn:
            if groep:
                rows = conn.execute(
                    "SELECT * FROM leden WHERE LOWER(groep) = LOWER(?) ORDER BY naam",
                    (groep,),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM leden ORDER BY groep, naam"
                ).fetchall()

        return [
            Lid(
                id=row["id"],
                naam=row["naam"],
                groep=row["groep"],
                geboortedatum=row["geboortedatum"] or "",
                telefoon_ouder=row["telefoon_ouder"] or "",
            )
            for row in rows
        ]

    def get_lid_by_id(self, lid_id: int) -> Lid | None:
        with self.db.get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM leden WHERE id = ?", (lid_id,)
            ).fetchone()

        if not row:
            return None
        return Lid(
            id=row["id"],
            naam=row["naam"],
            groep=row["groep"],
            geboortedatum=row["geboortedatum"] or "",
            telefoon_ouder=row["telefoon_ouder"] or "",
        )

    def update_lid(self, lid: Lid) -> bool:
        with self.db.get_connection() as conn:
            cursor = conn.execute(
                """
                UPDATE leden
                SET naam = ?, groep = ?, geboortedatum = ?, telefoon_ouder = ?
                WHERE id = ?
                """,
                (lid.naam, lid.groep, lid.geboortedatum, lid.telefoon_ouder, lid.id),
            )
            return cursor.rowcount > 0

    def delete_lid(self, lid_id: int) -> bool:
        with self.db.get_connection() as conn:
            conn.execute("DELETE FROM aanwezigheden WHERE lid_id = ?", (lid_id,))
            cursor = conn.execute("DELETE FROM leden WHERE id = ?", (lid_id,))
            return cursor.rowcount > 0

    # --- aanwezigheden ---

    def add_aanwezigheid(self, aanwezigheid: Aanwezigheid) -> Aanwezigheid:
        with self.db.get_connection() as conn:
            cursor = conn.execute(
                """
                INSERT INTO aanwezigheden (lid_id, datum, activiteit, aanwezig)
                VALUES (?, ?, ?, ?)
                """,
                (
                    aanwezigheid.lid_id,
                    aanwezigheid.datum,
                    aanwezigheid.activiteit,
                    1 if aanwezigheid.aanwezig else 0,
                ),
            )
            aanwezigheid.id = cursor.lastrowid
            return aanwezigheid

    def get_aanwezigheden(
        self, datum: str | None = None, groep: str | None = None
    ) -> list[Aanwezigheid]:
        query = """
            SELECT a.id, a.lid_id, a.datum, a.activiteit, a.aanwezig,
                   l.naam AS lid_naam, l.groep AS groep
            FROM aanwezigheden a
            JOIN leden l ON a.lid_id = l.id
            WHERE 1=1
        """
        params: list[str] = []

        if datum:
            query += " AND a.datum = ?"
            params.append(datum)
        if groep:
            query += " AND LOWER(l.groep) = LOWER(?)"
            params.append(groep)

        query += " ORDER BY a.datum DESC, l.groep, l.naam"

        with self.db.get_connection() as conn:
            rows = conn.execute(query, params).fetchall()

        return [
            Aanwezigheid(
                id=row["id"],
                lid_id=row["lid_id"],
                datum=row["datum"],
                activiteit=row["activiteit"],
                aanwezig=bool(row["aanwezig"]),
                lid_naam=row["lid_naam"],
                groep=row["groep"],
            )
            for row in rows
        ]