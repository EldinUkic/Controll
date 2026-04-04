from dataclasses import dataclass
from typing import Any

# Server Model
@dataclass
class ServerModel:
    id: int
    name: str
    host: str
    port: int
    username: str
    password: str
    key_path: str

    # bekommt jeden einzelnen Server und macht daraus eine Liste aus Server objekten
    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ServerModel":
        return cls(
            id=int(data["id"]),
            name=str(data["name"]),
            host=str(data["host"]),
            port=int(data.get("port", 22) or 22),
            username=str(data["username"]),
            password=str(data.get("password", "")),
            key_path=str(data.get("key_path", "")),
        )
    
    # wandelt objekt in einem Dict um
    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "host": self.host,
            "port": self.port,
            "username": self.username,
            "password": self.password,
            "key_path": self.key_path,
        }
