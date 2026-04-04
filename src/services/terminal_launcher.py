import subprocess
import platform
import logging
import shlex
from shutil import which

logger = logging.getLogger(__name__)

class TerminalLauncher():
    def __init__(self):
        self.system = platform.system()

    def _build_ssh_command(
        self,
        host: str,
        port: int,
        username: str,
        key_path: str = "",
    ) -> str:
        command_parts = ["ssh", f"{username}@{host}", "-p", str(port)]
        if key_path:
            command_parts.extend(["-i", key_path])
        return " ".join(shlex.quote(part) for part in command_parts)
  

    # === Launch Terminal with SSH ===
    # --------------------------------------------------------------------------------------------

    def open_sshterminal(
        self,
        host: str,
        port: int,
        username: str,
        password: str,
        key_path: str = "",
    ):

        # build command
        command = self._build_ssh_command(
            host=host,
            port=port,
            username=username,
            key_path=key_path,
        )
        try:    
            # === Windows 🪟 ===
            if self.system == "Windows":
                subprocess.Popen(["powershell", "-NoExit", "-Command",command])


            # === Mac 🍎 ===
            elif self.system == "Darwin":
                apple_script = f'tell application "Terminal" to do script "{command}"'
                subprocess.Popen(["osascript", "-e", apple_script])


            # === Linux 🐧 ===
            elif self.system == "Linux":
                terminals = [
                    ["gnome-terminal", "--", "bash", "-c", f"{command}; exec bash"],
                    ["konsole", "-e", "bash", "-c", f"{command}; exec bash"],
                    ["xterm", "-e", command]
                ]
                for terminal_command in terminals:
                    if which(terminal_command[0]):
                        subprocess.Popen(terminal_command)
                        return True
                logger.error("Kein unterstütztes Terminal gefunden")
                return False
                
            else:
                print("Unbekanntes System")
                print(self.system)
                return False

            return True

        except Exception as e:
            logger.info(f"Connection error : {e}")
            return False
