Project: SecureVault (B207 Assessment)

GITHUB LINK : https://github.com/kisilumusau/B207-Cyber-Sec
VIDEO LINK: https://gismauniversity-my.sharepoint.com/personal/samuel_musau_gisma-student_com/_layouts/15/stream.aspx?id=%2Fpersonal%2Fsamuel%5Fmusau%5Fgisma%2Dstudent%5Fcom%2FDocuments%2FAttachments%2FB207%20Assessment%20Live%20Demo%20SS0326%2Emp4&referrer=StreamWebApp%2EWeb&referrerScenario=AddressBarCopied%2Eview%2E51b3d59c%2Dc6a6%2D469e%2D9cf4%2D76c50cca88de&isDarkMode=true

Overview:
- SecureVault is a small desktop application to store and manage encrypted secrets (passwords, keys, notes) locally.

How to Use:

- Launch the application:
	- Windows: run app.py in the project root to start the GUI.
	- Python: run main.py (python main.py) to start the same UI when developing.

- First-time setup / login:
	- On first run create a master password. The master password is used to derive the encryption key via PBKDF2 in crypto.py.
	- On subsequent runs enter the master password to unlock the vault.db file.

- Storing and retrieving secrets:
	- Use the GUI to Create, Read, Update, and Delete entries. Entries are stored encrypted in vault.db.
	- Encryption and decryption of entry payloads is handled by crypto.py (AES-256 with derived keys).

- Development notes:
	- crypto.py contains all cryptographic primitives; unit tests live in tests/crypto_test.py.
	- Database access and schema logic are implemented where vault.db is managed (see main.py / app logic) and tested in tests/db_test.py.


Key Components:
- vault.db: Encrypted SQLite database storing entries.
- app.exe / main.py: Application entry point (UI and business logic).
- crypto.py: Encryption and decryption utilities (AES-256, PBKDF2 key derivation).
- cli.py: Command-line helper for importing/exporting entries.

Features Implemented:
- Create, read, update, delete (CRUD) secret entries.
- Master password authentication with salted key derivation.
- Local encrypted backup and restore.
- Basic search and tagging of entries.

Testing:
- Unit tests for crypto routines and database access (tests/crypto_test.py, tests/db_test.py).
- Manual end-to-end testing for login, CRUD, and backup flows.

Deployment:
- Windows executable bundled with PyInstaller.
- Configuration: README.md contains setup and master-password recovery instructions.

Next Steps / Recommendations:
- Add automated CI tests and code signing for releases.
- Implement secure clipboard handling and auto-lock on inactivity.
- Add optional cloud sync with end-to-end encryption.

Author: Samuel Kisilu Musau, GH1045984
Date: 2026-07-03

# End of report
