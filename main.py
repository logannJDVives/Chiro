from data_layer.config import load_config
from data_layer.database import Database
from service_layer.chiro_service import ChiroService
from ui_layer.menu import run_menu


def main() -> None:
    try:
        config = load_config()
    except FileNotFoundError as error:
        print(f"Fout: {error}")
        return

    db_path = config.get("database_path", "data/chiro.db")
    export_folder = config.get("export_folder", "exports")

    db = Database(db_path)
    service = ChiroService(db)
    run_menu(service, export_folder)


if __name__ == "__main__":
    main()