import json
import logging
from pathlib import Path

from models.server_models import ServerModel

logger = logging.getLogger()


class ServerStorage:

    # === Konstruktor ===
    def __init__(self):
        # relativer Pfad zur JSON-Datei innerhalb von src/data
        self.storagePath = Path(__file__).resolve().parents[1] / "storage" / "ssh.json"

        # JSON Server speicher erstellen, falls er nicht exestiert
        if not self.storagePath.exists():
            with open(self.storagePath, "w", encoding="utf-8") as file:
                json.dump([], file)
                logger.info("Server Storage wurde erstellt")

        
    # === Daten laden ===
    # --------------------------------------------------------------------------------------------
    def load(self) -> list[ServerModel]:
        with open(self.storagePath, "r", encoding="utf-8") as file:
            data = json.load(file)
        return [ServerModel.from_dict(server) for server in data]
    
    
    # === Daten speichern ===
    # --------------------------------------------------------------------------------------------    
    def save(self, data: list[ServerModel]):
        with open(self.storagePath, "w", encoding="utf-8") as file:
            json.dump(
                [server.to_dict() for server in data],
                file,
                indent=4,
                ensure_ascii=False,
            )


    # === Server hinzufügen und speichern ===
    # --------------------------------------------------------------------------------------------
    def add_server(
        self,
        name: str,
        host: str,
        username: str,
        password: str,
        key_path: str = "",
        port: int = 22,
    ):
        data = self.load() # daten hollen aus JSON und speichern -> siehe load() Methode

        # Wenn host also IP leer ist
        if host == "":
            logger.error("Host is empty")
            print("error host")
            return

        
        # holt die ID raus von der data Liste
        new_id = max((server.id for server in data), default=0) + 1

        new_Server = ServerModel(
            id=new_id,
            name=name,
            host=host,
            port=port,
            username=username,
            password=password,
            key_path=key_path,
        )

        data.append(new_Server)
        self.save(data)


    # === Edit Server ===
    # --------------------------------------------------------------------------------------------
    def edit_server(
        self,
        id: int,
        name: str,
        host: str,
        username: str,
        password: str,
        port: int,
        key_path: str | None = None,
    ):
        data = self.load()

        for server in data:
            if server.id == id:
                server.name = name
                server.host = host
                server.port = port
                server.username = username
                server.password = password
                if key_path is not None:
                    server.key_path = key_path
                break
        self.save(data)


    # === Get Server by ID ===
    # --------------------------------------------------------------------------------------------
    def get_server_by_id(self, server_id: int) -> ServerModel | None:
        data = self.load()

        for server in data:
            if server.id == server_id:
                return server

        return None


    # === Server löschen ===
    # --------------------------------------------------------------------------------------------
    def delete_server(self, server_id: int):
        data = self.load()
        filtered_data = [server for server in data if server.id != server_id]
        self.save(filtered_data)


    # === Alle Server anzeigen ===
     # --------------------------------------------------------------------------------------------
    def list_servers(self):
        data = self.load()

        if not data:
            print("Keine Server gespeichert")
            return

        for i, server in enumerate(data, start=1):
            print(f"{server.id}. ({server.host}:{server.port}) - {server.username}")




    
