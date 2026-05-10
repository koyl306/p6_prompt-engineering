import os
import subprocess
import datetime
import sys

# =========================
# CONFIG
# =========================

POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", "5432"))
POSTGRES_DB = os.getenv("POSTGRES_DB", "app_db")
POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")

BACKUP_BUCKET = os.getenv("BACKUP_BUCKET", "s3://pg-backups")
WAL_ARCHIVE_PATH = f"{BACKUP_BUCKET}/wal"
FULL_BACKUP_PATH = f"{BACKUP_BUCKET}/full"

PG_DUMP_BIN = os.getenv("PG_DUMP_BIN", "pg_dump")
PG_RESTORE_BIN = os.getenv("PG_RESTORE_BIN", "pg_restore")


# =========================
# BACKUP
# =========================

def run_full_backup():
    """Create full PostgreSQL backup using pg_dump"""
    timestamp = datetime.datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    backup_file = f"/tmp/full_backup_{timestamp}.dump"

    cmd = [
        PG_DUMP_BIN,
        "-h", POSTGRES_HOST,
        "-p", str(POSTGRES_PORT),
        "-U", POSTGRES_USER,
        "-F", "c",
        "-b",
        "-f", backup_file,
        POSTGRES_DB
    ]

    print(f"[BACKUP] Starting full backup: {backup_file}")
    subprocess.run(cmd, check=True)

    upload_cmd = [
        "aws", "s3", "cp",
        backup_file,
        f"{FULL_BACKUP_PATH}/full_backup_{timestamp}.dump"
    ]

    subprocess.run(upload_cmd, check=True)
    print("[BACKUP] Upload completed")


# =========================
# RESTORE
# =========================

def restore_backup(backup_file: str):
    """Restore PostgreSQL backup"""
    cmd = [
        PG_RESTORE_BIN,
        "-h", POSTGRES_HOST,
        "-p", str(POSTGRES_PORT),
        "-U", POSTGRES_USER,
        "-d", POSTGRES_DB,
        "-c",
        backup_file
    ]

    print(f"[RESTORE] Restoring: {backup_file}")
    subprocess.run(cmd, check=True)


# =========================
# WAL ARCHIVING
# =========================

def archive_wal(wal_path: str):
    """Archive WAL file to object storage"""
    cmd = [
        "aws", "s3", "cp",
        wal_path,
        f"{WAL_ARCHIVE_PATH}/{os.path.basename(wal_path)}"
    ]

    print(f"[WAL] Archiving: {wal_path}")
    subprocess.run(cmd, check=True)


# =========================
# VALIDATION
# =========================

def check_db():
    """Check PostgreSQL availability"""
    cmd = [
        "pg_isready",
        "-h", POSTGRES_HOST,
        "-p", str(POSTGRES_PORT)
    ]
    return subprocess.run(cmd).returncode == 0


def verify_backup(file_path: str):
    """Verify backup file exists locally"""
    try:
        subprocess.run(["ls", "-lh", file_path], check=True)
        print("[VERIFY] Backup exists")
    except subprocess.CalledProcessError:
        print("[VERIFY] Backup missing")


# =========================
# CLI ENTRYPOINT
# =========================

def main():
    if len(sys.argv) < 2:
        print("""
Usage:
  python db_design_prompts.py backup
  python db_design_prompts.py restore <file>
  python db_design_prompts.py wal <path>
  python db_design_prompts.py check
""")
        sys.exit(1)

    command = sys.argv[1]

    if command == "backup":
        run_full_backup()

    elif command == "restore":
        restore_backup(sys.argv[2])

    elif command == "wal":
        archive_wal(sys.argv[2])

    elif command == "check":
        print("DB ready:", check_db())

    else:
        print("Unknown command")


if __name__ == "__main__":
    main()