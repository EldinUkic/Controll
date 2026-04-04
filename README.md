<p align="center">
  <img src="./assets/readme/banner.svg" alt="SSH Manager banner" width="100%" />
</p>

<p align="center">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-28C7A7?style=for-the-badge" alt="MIT License"></a>
  <img src="https://img.shields.io/badge/version-v0.1.0-0B1B2F?style=for-the-badge" alt="Version v0.1.0">
  <img src="https://img.shields.io/badge/python-3.11%2B-0EA5E9?style=for-the-badge" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/gui-PySide6-F7C948?style=for-the-badge" alt="PySide6">
</p>

<p align="center">
  Lightweight desktop app for saving SSH targets and launching them directly in your real system terminal.
</p>

`SSH Manager` is built for a simple workflow: save hosts once, click `Connect`, and jump straight into a native terminal session. No overloaded dashboard, no fake terminal widget, no extra ceremony.

## Highlights

- Native desktop GUI with a lightweight footprint
- Direct SSH launch into Terminal, PowerShell, or Linux terminal emulators
- Optional SSH key path per server
- Local JSON storage for fast editing and simple portability
- Built for terminal-first workflows, not against them

## Why this project exists

Most SSH tools are either:

- too heavy
- too enterprise
- too far away from the real terminal workflow

This project stays simple:

- native desktop window
- local JSON storage
- direct terminal launch
- optional SSH key support

No embedded terminal emulation is required for the GUI flow. The actual session runs where it belongs: in your terminal.

## Flow

<p align="center">
  <img src="./assets/readme/flow.svg" alt="SSH Manager connection flow" width="100%" />
</p>

## Features

- Store SSH servers with name, host, port, and username
- Optional password field for metadata or future flows
- Optional SSH key path per server
- Open the connection directly in your default system terminal
- Edit and delete saved hosts
- Small, local-first setup with no backend

## Current Status

This repository is prepared for `v0.1.0`.

What is stable in this version:

- Basic GUI for managing SSH entries
- JSON-based local storage
- Terminal-based SSH launch
- Optional `-i <key>` support for SSH keys

What is intentionally still simple:

- no encrypted credential store
- no packaging for installers yet
- no automated tests yet
- no GitHub Actions yet

## Preview

Current README visuals are generated as lightweight SVG assets so the repository already has a stronger GitHub presentation before app screenshots are added.

Good next step for the public repo:

- add one screenshot of the server list
- add one screenshot of the server edit dialog
- optionally add a short GIF showing `Connect` opening a real terminal

## Tech Stack

- Python 3.11+
- PySide6
- Paramiko
- colorlog

## Project Structure

```text
src/
  config/
  gui/
  models/
  services/
  storage/
```

Important files:

- `src/main.py` starts the desktop app
- `src/gui/MainWindow.py` contains the main GUI
- `src/services/terminal_launcher.py` launches `ssh` in the system terminal
- `src/services/serverStorage_service.py` loads and saves local server entries
- `src/storage/ssh.json` is your local runtime storage and should stay private
- `src/storage/ssh.example.json` is the repository-safe example file

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/SSH_Manager.git
cd SSH_Manager
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

On Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
python3 src/main.py
```

## How It Works

When you click `Connect`, the app launches a normal SSH command in your external terminal.

Without SSH key:

```bash
ssh user@host -p 22
```

With SSH key:

```bash
ssh user@host -p 22 -i ~/.ssh/id_ed25519
```

What that means:

- the GUI stores connection metadata
- the real shell session opens in Terminal, PowerShell, or a Linux terminal emulator
- password prompts still happen in the terminal unless your SSH key or agent handles auth

## SSH Keys

SSH key support is the recommended setup for this app.

To use it:

1. Create or use an existing SSH key.
2. Add the public key to your target server.
3. Save the private key path in the `SSH Key` field in the app.
4. Click `Connect`.

If the key is protected by a passphrase, your system may still ask for it depending on your SSH agent configuration.

## Security Notes

Important for users and contributors:

- `src/storage/ssh.json` is local runtime data
- do not commit your real server list
- do not commit real passwords
- prefer SSH keys over stored passwords

`v0.1.0` does not implement encrypted credential storage. If you publish this project, treat passwords as non-secure local metadata for now.

## Example Storage File

Use [`src/storage/ssh.example.json`](./src/storage/ssh.example.json) as a safe template.

Example entry:

```json
[
  {
    "id": 1,
    "name": "Production",
    "host": "203.0.113.10",
    "port": 22,
    "username": "deploy",
    "password": "",
    "key_path": "~/.ssh/id_ed25519"
  }
]
```

## Roadmap

Planned next steps after `v0.1.0`:

- secure credential handling
- host groups or tags
- search and filtering
- better validation and inline error states
- packaged desktop builds for macOS, Linux, and Windows
- tests for storage and launcher logic

## Release `v0.1.0`

Suggested GitHub release title:

```text
SSH Manager v0.1.0
```

Suggested release summary:

```text
First public release of SSH Manager.

Highlights:
- desktop GUI built with PySide6
- save SSH targets locally
- launch connections directly in your system terminal
- optional SSH key support

This version is intentionally small and focused on the core workflow.
```

## Nice Additions For GitHub

If you want the repo to feel more complete right after publishing, these are the next useful additions:

- real app screenshots in `assets/readme/`
- a GitHub Actions workflow for linting and startup checks
- an issue template for bugs and feature requests
- a release template for future versions
- packaged binaries for macOS, Linux, and Windows

## Contributing

Small improvements are welcome, especially around:

- validation
- packaging
- UI polish
- cross-platform terminal launching
- credential security

## License

This project is licensed under the MIT License. See [`LICENSE`](./LICENSE).
