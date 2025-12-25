import subprocess  # To run system commands like pg_dump and psql
import datetime    # To generate timestamps for backup files
import gzip        # For compressing and decompressing .sql files
import shutil      # For file operations like copy and move
import os          # For folder and path operations
import argparse    # To create the command-line interface
import logging     # For logging backup and restore actions

# ---------------- LOGGER SETUP ----------------
def setup_logger():
    """
    Sets up a logger to record backup and restore events.
    Logs are saved in 'logs/backup.log'.
    """
    os.makedirs("logs", exist_ok=True)  # Create logs folder if it doesn't exist
    logging.basicConfig(
        filename="logs/backup.log",     # Log file path
        level=logging.INFO,              # Log info and errors
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    return logging.getLogger()           # Return the logger instance

logger = setup_logger()  # Initialize logger

# ---------------- COMPRESSION ----------------
def compress_file(file_path):
    """
    Compresses a file using gzip and removes the original file.
    Returns the path to the compressed file.
    """
    compressed_file = file_path + ".gz"  # Name of compressed file

    # Open the original file in binary read mode
    with open(file_path, "rb") as f_in:
        # Open compressed file in binary write mode
        with gzip.open(compressed_file, "wb") as f_out:
            shutil.copyfileobj(f_in, f_out)  # Copy contents

    os.remove(file_path)  # Remove original .sql file after compression
    return compressed_file  # Return path of compressed file

# ---------------- LOCAL STORAGE ----------------
def save_locally(file_path, folder="backups"):
    """
    Moves a file to a specified local folder (default: backups/).
    Returns the final destination path.
    """
    os.makedirs(folder, exist_ok=True)  # Create folder if it doesn't exist
    destination = os.path.join(folder, os.path.basename(file_path))  # Destination path
    shutil.move(file_path, destination)  # Move file
    return destination

# ---------------- POSTGRES BACKUP CLASS ----------------
class PostgresBackup:
    """
    Class that handles PostgreSQL backup and restore operations.
    """

    def backup(self, host, port, user, dbname):
        """
        Creates a backup of the PostgreSQL database.
        Compresses the SQL file and stores it in backups/ folder.
        """
        logger.info("PostgreSQL backup started")  # Log start

        # Generate timestamp for backup file
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        sql_file = f"postgres_backup_{timestamp}.sql"

        # pg_dump command to create SQL backup
        cmd = [
            "pg_dump",
            "-h", host,
            "-p", str(port),
            "-U", user,
            dbname
        ]

        try:
            # Run pg_dump and save output to SQL file
            with open(sql_file, "w") as f:
                subprocess.run(cmd, stdout=f, check=True)

            # Compress the SQL file
            compressed = compress_file(sql_file)

            # Move compressed file to backups folder
            final_path = save_locally(compressed, folder="backups")

            logger.info(f"Backup completed: {final_path}")  # Log completion
            print(f"Backup completed: {final_path}")       # Print to console

        except Exception as e:
            logger.error(f"Backup failed: {e}")  # Log errors
            print("Backup failed")

    def restore(self, host, port, user, dbname, backup_file):
        """
        Restores a PostgreSQL database from a compressed backup file (.gz).
        The decompressed SQL file is stored in restore/ folder.
        """
        logger.info("PostgreSQL restore started")  # Log start

        # Create restore folder if it doesn't exist
        restore_folder = "restore"
        os.makedirs(restore_folder, exist_ok=True)

        # Generate SQL file path in restore folder
        sql_file_name = os.path.basename(backup_file).replace(".gz", "")
        sql_file = os.path.join(restore_folder, sql_file_name)

        try:
            # Decompress the .gz backup file
            with gzip.open(backup_file, "rb") as f_in:
                with open(sql_file, "wb") as f_out:
                    shutil.copyfileobj(f_in, f_out)

            # psql command to restore database
            cmd = [
                "psql",
                "-h", host,
                "-p", str(port),
                "-U", user,
                "-d", dbname
            ]

            # Run restore command using the SQL file
            with open(sql_file, "r") as f:
                subprocess.run(cmd, stdin=f, check=True)

            # Log success and keep SQL file in restore folder
            logger.info(f"Restore completed successfully. SQL file saved in {sql_file}")
            print(f"Restore completed successfully. SQL file saved in {sql_file}")

        except Exception as e:
            logger.error(f"Restore failed: {e}")  # Log errors
            print("Restore failed")

# ---------------- CLI ----------------
def run_cli():
    """
    Command-line interface for the database utility.
    Supports 'backup' and 'restore' commands.
    """
    parser = argparse.ArgumentParser(
        description="PostgreSQL Database Utility"
    )

    # Subparsers for backup and restore commands
    subparsers = parser.add_subparsers(dest="command")

    # Backup command
    backup = subparsers.add_parser("backup")
    backup.add_argument("--host", required=True)
    backup.add_argument("--port", default=5432)
    backup.add_argument("--user", required=True)
    backup.add_argument("--db", required=True)

    # Restore command
    restore = subparsers.add_parser("restore")
    restore.add_argument("--host", required=True)
    restore.add_argument("--port", default=5432)
    restore.add_argument("--user", required=True)
    restore.add_argument("--db", required=True)
    restore.add_argument("--file", required=True)

    # Parse CLI arguments
    args = parser.parse_args()
    postgres = PostgresBackup()

    # Execute commands based on CLI input
    if args.command == "backup":
        postgres.backup(args.host, args.port, args.user, args.db)
    elif args.command == "restore":
        postgres.restore(args.host, args.port, args.user, args.db, args.file)
    else:
        parser.print_help()  # Show help if no command provided

# ---------------- MAIN ----------------
if __name__ == "__main__":
    run_cli()  # Run CLI when executing the script
