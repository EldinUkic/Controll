from pathlib import Path
from typing import Any

from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

# Pop up fenster
class ServerFormDialog(QDialog):
    def __init__(self, parent: QWidget | None = None, server: Any = None):
        super().__init__(parent)
        self.setWindowTitle("Server")

        layout = QVBoxLayout()
        form_layout = QFormLayout()

        # Daten anzeige in dem Right Panel
        self.name_input = QLineEdit(server.name if server else "")
        self.host_input = QLineEdit(server.host if server else "")
        self.port_input = QLineEdit(str(server.port) if server else "22")
        self.username_input = QLineEdit(server.username if server else "")
        self.password_input = QLineEdit(server.password if server else "")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.key_path_input = QLineEdit(server.key_path if server else "")
        self.key_path_button = QPushButton("Browse")
        self.key_path_button.clicked.connect(self.select_key_path)

        key_path_layout = QHBoxLayout()
        key_path_layout.addWidget(self.key_path_input)
        key_path_layout.addWidget(self.key_path_button)

        form_layout.addRow("Name", self.name_input)
        form_layout.addRow("Host", self.host_input)
        form_layout.addRow("Port", self.port_input)
        form_layout.addRow("Username", self.username_input)
        form_layout.addRow("Password", self.password_input)
        form_layout.addRow("SSH Key", key_path_layout)

        button_box = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)

        layout.addLayout(form_layout)
        layout.addWidget(button_box)
        self.setLayout(layout)

    def select_key_path(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "SSH Key auswählen")
        if file_path:
            self.key_path_input.setText(file_path)

    def get_data(self) -> dict[str, str]:
        return {
            "name": self.name_input.text().strip(),
            "host": self.host_input.text().strip(),
            "port": self.port_input.text().strip(),
            "username": self.username_input.text().strip(),
            "password": self.password_input.text(),
            "key_path": self.key_path_input.text().strip(),
        }

#
class MainWindow(QMainWindow):

    def __init__(self, storage: Any, terminal_client: Any):
        super().__init__()

        self.storage = storage # Server storage
        self.servers = storage.load()
        self.terminal_client = terminal_client

        # === Window ===
        # --------------------------------------------------------------------------------------------
        # Window titel
        self.setWindowTitle("SSH Manager")
        # Window Size
        self.resize(800, 500)

        central_widget = QWidget()
        self.setCentralWidget(central_widget) # übergibt das komplette QWidget and CentralWidget

        self.main_layout = QVBoxLayout()
        central_widget.setLayout(self.main_layout) # übergeben das Layout an central_widget


        # ===  TOP BAR ===
        # --------------------------------------------------------------------------------------------

        self.topbar = QWidget()
        topbar_layout = QHBoxLayout()
        self.topbar.setLayout(topbar_layout)
        self.add_server = QPushButton("❇️ add New Server")

        topbar_layout.addWidget(self.add_server)

        self.main_layout.addWidget(self.topbar)


        # === MAIN CONTENT ===
        # --------------------------------------------------------------------------------------------

        self.content = QWidget()
        self.content_layout = QHBoxLayout()
        self.content.setLayout(self.content_layout)
        self.main_layout.addWidget(self.content)


        # === Left Panel: Server List  ===

        self.server_list = QListWidget()
        self.server_list.setMaximumWidth(300)
        self.server_list.setAlternatingRowColors(True)
        self.content_layout.addWidget(self.server_list)


        # === Right Panel: Details  ===

        self.server_details = QWidget()
        self.detail_layout = QVBoxLayout()
        self.server_details.setLayout(self.detail_layout)

        self.content_layout.addWidget(self.server_details)

        self.name_label = QLabel("Name: -")
        self.host_label = QLabel("Host: -")
        self.user_label = QLabel("User: -")
        self.port_label = QLabel("Port: -")
        self.auth_label = QLabel("Auth: -")

        self.connect_button = QPushButton("Connect")
        self.edit_button = QPushButton("Edit")
        self.delete_button = QPushButton("Delete")
        self.status_label = QLabel("Bereit")

        self.add_server.clicked.connect(self.handle_add_server)
        self.connect_button.clicked.connect(self.handle_connect_server)
        self.edit_button.clicked.connect(self.handle_edit_server)
        self.delete_button.clicked.connect(self.handle_delete_server)

        self.detail_layout.addWidget(self.name_label)
        self.detail_layout.addWidget(self.host_label)
        self.detail_layout.addWidget(self.user_label)
        self.detail_layout.addWidget(self.port_label)
        self.detail_layout.addWidget(self.auth_label)
        self.detail_layout.addSpacing(20)
        self.detail_layout.addWidget(self.connect_button)
        self.detail_layout.addWidget(self.edit_button)
        self.detail_layout.addWidget(self.delete_button)
        self.detail_layout.addSpacing(12)
        self.detail_layout.addWidget(self.status_label)
        self.detail_layout.addStretch()
        self.server_list.currentRowChanged.connect(self.show_server_detail)
        self.refresh_servers()
        self.update_action_state()


    def refresh_servers(self):
        self.servers = self.storage.load()
        self.load_server()


    def load_server(self):
        self.server_list.clear()
        for server in self.servers:
            item = QListWidgetItem(f"{server.name}\n{server.username}@{server.host}:{server.port}")
            item.setToolTip(f"{server.name} ({server.host}:{server.port})")
            self.server_list.addItem(item)

        if self.servers:
            current_row = min(
                self.server_list.currentRow() if self.server_list.currentRow() >= 0 else 0,
                len(self.servers) - 1,
            )
            self.server_list.setCurrentRow(current_row)
        else:
            self.clear_server_detail()


    def show_server_detail(self, index: int):
        if index < 0:
            self.clear_server_detail()
            return
        server = self.servers[index]
        # Überschreibt es mit den Server
        self.name_label.setText(f"Name: {server.name}")
        self.host_label.setText(f"Host: {server.host}")
        self.user_label.setText(f"User: {server.username}")
        self.port_label.setText(f"Port: {server.port}")
        auth_mode = f"Key ({server.key_path})" if server.key_path else "Password / Prompt"
        self.auth_label.setText(f"Auth: {auth_mode}")
        self.status_label.setText("Bereit")
        self.update_action_state()


    def clear_server_detail(self):
        if not hasattr(self, "name_label"):
            return
        self.name_label.setText("Name: -")
        self.host_label.setText("Host: -")
        self.user_label.setText("User: -")
        self.port_label.setText("Port: -")
        self.auth_label.setText("Auth: -")
        self.status_label.setText("Kein Server ausgewählt")
        self.update_action_state()


    def get_selected_server(self):
        index = self.server_list.currentRow()
        if index < 0 or index >= len(self.servers):
            return None
        return self.servers[index]


    def update_action_state(self):
        if not hasattr(self, "connect_button"):
            return
        has_selection = self.get_selected_server() is not None
        self.connect_button.setEnabled(has_selection)
        self.edit_button.setEnabled(has_selection)
        self.delete_button.setEnabled(has_selection)


    def handle_add_server(self):
        dialog = ServerFormDialog(self)
        if dialog.exec() != int(QDialog.DialogCode.Accepted):
            return

        data = dialog.get_data()
        if not self._validate_form_data(data):
            return

        self.storage.add_server(
            name=data["name"],
            host=data["host"],
            port=int(data["port"]),
            username=data["username"],
            password=data["password"],
            key_path=data["key_path"],
        )
        self.refresh_servers()
        self.status_label.setText("Server hinzugefügt")


    def handle_edit_server(self):
        server = self.get_selected_server()
        if server is None:
            return

        dialog = ServerFormDialog(self, server=server)
        if dialog.exec() != int(QDialog.DialogCode.Accepted):
            return

        data = dialog.get_data()
        if not self._validate_form_data(data):
            return

        self.storage.edit_server(
            id=server.id,
            name=data["name"],
            host=data["host"],
            port=int(data["port"]),
            username=data["username"],
            password=data["password"],
            key_path=data["key_path"],
        )
        self.refresh_servers()
        self.status_label.setText("Server aktualisiert")


    def handle_delete_server(self):
        server = self.get_selected_server()
        if server is None:
            return

        answer = QMessageBox.question(
            self,
            "Server löschen",
            f"Soll '{server.name}' wirklich gelöscht werden?",
        )
        if answer != QMessageBox.StandardButton.Yes:
            return

        self.storage.delete_server(server.id)
        self.refresh_servers()
        self.status_label.setText("Server gelöscht")


    def handle_connect_server(self):
        server = self.get_selected_server()
        if server is None:
            return

        ok = self.terminal_client.open_sshterminal(
            host=server.host,
            port=server.port,
            username=server.username,
            password=server.password,
            key_path=server.key_path,
        )
        if ok:
            self.status_label.setText(f"SSH-Terminal gestartet für {server.host}")
        else:
            QMessageBox.warning(
                self,
                "Verbindung fehlgeschlagen",
                "Das Terminal konnte nicht gestartet werden.",
            )
            self.status_label.setText("Terminal-Start fehlgeschlagen")


    def _validate_form_data(self, data: dict[str, str]) -> bool:
        if not data["name"] or not data["host"] or not data["username"]:
            QMessageBox.warning(
                self,
                "Ungültige Eingabe",
                "Name, Host und Username sind Pflichtfelder.",
            )
            return False

        if not data["port"].isdigit():
            QMessageBox.warning(
                self,
                "Ungültiger Port",
                "Der Port muss eine Zahl sein.",
            )
            return False

        key_path = data["key_path"]
        if key_path and not Path(key_path).exists():
            QMessageBox.warning(
                self,
                "Ungültiger SSH Key",
                "Der angegebene SSH-Key-Pfad existiert nicht.",
            )
            return False

        return True
