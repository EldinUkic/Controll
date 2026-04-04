import logging
import sys

from PySide6.QtWidgets import QApplication

from logging_config import setup_logging
from gui.MainWindow import MainWindow
from services.serverStorage_service import ServerStorage
from services.terminal_launcher import TerminalLauncher


logger = logging.getLogger(__name__)


def main():
    # Logging
    setup_logging()

    # Server Storage
    storage = ServerStorage()

    # Terminal Client
    terminal_client = TerminalLauncher()

    app = QApplication(sys.argv)
    window = MainWindow(storage=storage, terminal_client=terminal_client)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
