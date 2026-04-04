# Changelog

All notable changes to this project will be documented in this file.

The format is based on Keep a Changelog and this project uses Semantic Versioning.

## [0.1.0] - 2026-03-30

### Added

- Initial public GUI release
- Local JSON storage for SSH server entries
- Terminal launcher flow for SSH connections
- Optional SSH key path support in the server form
- Example storage template for safe repository setup

### Changed

- GUI connect flow now launches directly via terminal integration
- Main window no longer depends on the internal `SSHService`

### Security

- Replaced repository storage data with a safe empty local file
- Added guidance to keep personal server data out of Git
