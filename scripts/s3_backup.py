
import boto3
import logging
import argparse

from pathlib import Path
from datetime import datetime, timezone
from botocore.exceptions import ClientError, BotoCoreError


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

BUCKET_NAME = "infrasphere-backups-212105053119-ap-south-1"
REGION = "ap-south-1"

BACKUP_DIRECTORIES = [
    "scripts",
    "monitoring",
    "linux",
    "documentation",
    "tests",
    "screenshots"
]

BACKUP_FILES = [
    "README.md",
    "terraform/.terraform.lock.hcl"
]

# Terraform: upload only .tf configuration files.
TERRAFORM_DIR = "terraform"

EXCLUDED_DIRECTORIES = {
    ".venv",
    ".git",
    ".terraform",
    "__pycache__",
    "node_modules",
    "logs",
    "backups"
}

EXCLUDED_FILES = {
    ".env",
    "credentials",
    "config"
}

EXCLUDED_SUFFIXES = {
    ".tfstate",
    ".tfstate.backup",
    ".tfvars",
    ".pyc",
    ".pem",
    ".key"
}


# --------------------------------------------------
# LOGGING
# --------------------------------------------------

LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "s3-backup.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


# --------------------------------------------------
# AWS CONNECTION
# --------------------------------------------------

s3 = boto3.client(
    "s3",
    region_name=REGION
)


# --------------------------------------------------
# FILE FILTER
# --------------------------------------------------

def is_safe_file(file_path):

    if any(
        part in EXCLUDED_DIRECTORIES
        for part in file_path.parts
    ):
        return False

    if file_path.name.lower() in EXCLUDED_FILES:
        return False

    if file_path.name.lower().startswith(".env"):
        return False

    if any(
        file_path.name.lower().endswith(suffix)
        for suffix in EXCLUDED_SUFFIXES
    ):
        return False

    return True


# --------------------------------------------------
# COLLECT PROJECT FILES
# --------------------------------------------------

def collect_backup_files():

    selected_files = []

    for directory in BACKUP_DIRECTORIES:

        folder = BASE_DIR / directory

        if not folder.exists():
            logger.warning("Directory not found: %s", directory)
            continue

        for file_path in folder.rglob("*"):

            if file_path.is_file() and is_safe_file(file_path):
                selected_files.append(file_path)

    # Include only Terraform .tf files.
    terraform_folder = BASE_DIR / TERRAFORM_DIR

    if terraform_folder.exists():

        for file_path in terraform_folder.rglob("*.tf"):

            if is_safe_file(file_path):
                selected_files.append(file_path)

    # Include selected root-level files.
    for filename in BACKUP_FILES:

        file_path = BASE_DIR / filename

        if file_path.is_file() and is_safe_file(file_path):
            selected_files.append(file_path)

    return sorted(set(selected_files))


# --------------------------------------------------
# UPLOAD FILES TO S3
# --------------------------------------------------

def upload_backups(dry_run=False):

    timestamp = datetime.now(
        timezone.utc
    ).strftime("%Y%m%d-%H%M%S")

    backup_prefix = f"automated-backups/{timestamp}"

    files = collect_backup_files()

    if not files:
        print("No eligible files found.")
        logger.warning("No eligible backup files found.")
        return

    successful = 0
    failed = 0

    print(f"\nBackup files found: {len(files)}")
    print(f"S3 backup location: {backup_prefix}\n")

    for file_path in files:

        relative_path = file_path.relative_to(BASE_DIR)

        s3_key = f"{backup_prefix}/{relative_path.as_posix()}"

        if dry_run:
            print(f"[DRY RUN] {relative_path} -> {s3_key}")
            continue

        try:

            s3.upload_file(
                str(file_path),
                BUCKET_NAME,
                s3_key,
                ExtraArgs={
                    "ServerSideEncryption": "AES256"
                }
            )

            successful += 1

            print(f"SUCCESS: {relative_path}")

            logger.info(
                "Uploaded %s to s3://%s/%s",
                relative_path,
                BUCKET_NAME,
                s3_key
            )

        except (ClientError, BotoCoreError, OSError) as error:

            failed += 1

            print(f"FAILED: {relative_path} | {error}")

            logger.exception(
                "Upload failed: %s",
                relative_path
            )

    print("\n========== BACKUP SUMMARY ==========")
    print(f"Total files: {len(files)}")
    print(f"Successful uploads: {successful}")
    print(f"Failed uploads: {failed}")

    logger.info(
        "Backup completed. Total=%s Success=%s Failed=%s",
        len(files),
        successful,
        failed
    )


# --------------------------------------------------
# MAIN
# --------------------------------------------------

if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="InfraSphere automated S3 backup"
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview files without uploading"
    )

    args = parser.parse_args()

    try:
        upload_backups(dry_run=args.dry_run)

    except (ClientError, BotoCoreError) as error:

        print(f"AWS operation failed: {error}")
        logger.exception("AWS backup operation failed")
