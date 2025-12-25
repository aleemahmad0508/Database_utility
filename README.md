# PostgreSQL Database Utility – Backup & Restore Tool (Python)

A command-line PostgreSQL Database Utility built with Python that allows users to backup, compress, restore, log, and manage local storage for databases.

This utility uses native PostgreSQL commands (pg_dump and psql) and provides a simple, clean CLI interface for database administrators and learners.

# Feature

✅ Backup PostgreSQL databases using pg_dump

🗜️ Automatic compression of SQL backups (.gz)

💾 Local backup storage in the backups/ folder

🔄 Restore databases from compressed backups

🧾 Logging of all operations in logs/backup.log

⏱️ Timestamp-based backup file naming for unique backups

🖥️ Command-line interface (CLI) using argparse

# Technology

Python 3.8+

PostgreSQL

pg_dump and psql utilities

Python modules: argparse, subprocess, gzip, shutil, os, logging

# Project Structure
databases_utility/
│
├── databases_utility.py        # Main single-file CLI application
├── requirements.txt            # Project dependencies
├── README.md                   # Project documentation
│
├── .env/                       # Virtual environment (DO NOT push to GitHub)
│
├── backups/                    # Auto-created backup storage
│   └── postgres_backup_YYYYMMDD_HHMMSS.sql.gz
│
├── restore/                    # Auto-created restored SQL files
│   └── postgres_backup_YYYYMMDD_HHMMSS.sql
│
├── logs/                       # Auto-created logs
│   └── backup.log
│
├── .gitignore                  # Ignore venv, logs, backups



All folders (backups/, restore/, logs/) are automatically created when you run the script.

# How It Works
# Backup Process

Execute the backup CLI command

pg_dump generates a .sql file

The SQL file is compressed to .gz

Compressed file is moved to the backups/ folder

Operation is logged in logs/backup.log

# Restore Process

Execute the restore CLI command with the backup file path

Compressed file is decompressed to .sql in the restore/ folder

psql restores the database from the SQL file

SQL file remains in restore/ for record

Operation is logged in logs/backup.log

# Backup File Naming Format
postgres_backup_YYYYMMDD_HHMMSS.sql.gz


# Example:

postgres_backup_20250102_143015.sql.gz

# Requirements

Python 3.8 or higher

PostgreSQL installed

pg_dump and psql must be available in system PATH

Check PostgreSQL utilities:

pg_dump --version
psql --version

# How to Run
# Backup Database
# python3 databases_utility.py backup --host localhost --port 5432 --user postgres --db project

# Restore Database
# python3 databases_utility.py restore --host localhost --port 5432 --user postgres --db project --file backups/postgres_backup_YYYYMMDD_HHMMSS.sql.gz

# Logging

Logs are stored in:

logs/backup.log


# Information logged includes:

Backup start & completion

Restore start & completion

Errors and failures

Timestamps

# Local Storage

All backups are stored in backups/

Restored SQL files are stored in restore/

Folders are created automatically if missing

Prevents accidental overwrites

# Error Handling

Handles common errors such as:

Invalid database credentials

Missing backup file

Backup or restore failure

File permission issues

All errors are logged in logs/backup.log for troubleshooting.

# Security

PostgreSQL password is requested by pg_dump / psql

Avoid hardcoding credentials

For production, use environment variables for security

# Future Plan

Support for MySQL & SQLite

Scheduled automatic backups

Encrypted backup files

Cloud storage (AWS S3 / Google Drive)

GUI interface

Multi-database support

Author

# Aleem Ahmad
Python Developer | Database Utilities | Automation

# License

This project is open-source and intended for learning, practice, and educational purposes.