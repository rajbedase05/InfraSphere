
from pathlib import Path
from unittest.mock import patch

import pytest
from botocore.exceptions import ClientError

from scripts import s3_backup as backup


# ==========================================
# FILE FILTER TESTS
# ==========================================

def test_safe_python_file():
    assert backup.is_safe_file(Path("scripts/example.py")) is True


@pytest.mark.parametrize(
    "filename",
    [
        ".env",
        ".env.local",
        "credentials",
        "config",
        "terraform.tfstate",
        "terraform.tfstate.backup",
        "terraform.tfvars",
        "private.pem",
        "private.key",
        "module.pyc",
    ]
)
def test_sensitive_files_are_excluded(filename):
    assert backup.is_safe_file(Path(filename)) is False


@pytest.mark.parametrize(
    "directory",
    [
        ".venv",
        ".git",
        ".terraform",
        "__pycache__",
        "node_modules",
        "logs",
        "backups",
    ]
)
def test_excluded_directories_are_rejected(directory):
    path = Path(directory) / "example.py"

    assert backup.is_safe_file(path) is False


# ==========================================
# FILE COLLECTION TEST
# ==========================================

def test_collect_backup_files(tmp_path, monkeypatch):

    scripts = tmp_path / "scripts"
    scripts.mkdir()

    (scripts / "app.py").write_text("print('hello')")
    (scripts / ".env").write_text("SECRET=value")

    excluded = scripts / ".venv"
    excluded.mkdir()

    (excluded / "hidden.py").write_text("excluded")

    terraform = tmp_path / "terraform"
    terraform.mkdir()

    (terraform / "main.tf").write_text("resource {}")
    (terraform / "terraform.tfvars").write_text("secret = true")
    (terraform / "state.tfstate").write_text("{}")

    (tmp_path / "README.md").write_text("# InfraSphere")

    monkeypatch.setattr(backup, "BASE_DIR", tmp_path)
    monkeypatch.setattr(
        backup,
        "BACKUP_DIRECTORIES",
        ["scripts"]
    )
    monkeypatch.setattr(
        backup,
        "TERRAFORM_DIR",
        "terraform"
    )
    monkeypatch.setattr(
        backup,
        "BACKUP_FILES",
        ["README.md"]
    )

    result = backup.collect_backup_files()

    relative_files = {
        file.relative_to(tmp_path).as_posix()
        for file in result
    }

    assert relative_files == {
        "scripts/app.py",
        "terraform/main.tf",
        "README.md"
    }


# ==========================================
# DRY-RUN TEST
# ==========================================

@patch.object(backup.s3, "upload_file")
def test_dry_run_does_not_upload(
    mock_upload,
    tmp_path,
    monkeypatch,
    capsys
):

    test_file = tmp_path / "example.py"
    test_file.write_text("print('test')")

    # Keep the test file inside the configured backup root.
    monkeypatch.setattr(
        backup,
        "BASE_DIR",
        tmp_path
    )

    monkeypatch.setattr(
        backup,
        "collect_backup_files",
        lambda: [test_file]
    )

    backup.upload_backups(dry_run=True)

    output = capsys.readouterr().out

    assert "[DRY RUN]" in output
    assert "example.py" in output

    # Dry-run must never upload files.
    mock_upload.assert_not_called()


# ==========================================
# SUCCESSFUL S3 UPLOAD TEST
# ==========================================

@patch.object(backup.s3, "upload_file")
def test_successful_s3_upload(
    mock_upload,
    tmp_path,
    monkeypatch,
    capsys
):

    test_file = tmp_path / "example.py"
    test_file.write_text("print('InfraSphere')")

    monkeypatch.setattr(
        backup,
        "BASE_DIR",
        tmp_path
    )

    monkeypatch.setattr(
        backup,
        "collect_backup_files",
        lambda: [test_file]
    )

    backup.upload_backups()

    output = capsys.readouterr().out

    assert "Successful uploads: 1" in output
    assert "Failed uploads: 0" in output

    mock_upload.assert_called_once()

    args, kwargs = mock_upload.call_args

    assert args[0] == str(test_file)
    assert args[1] == backup.BUCKET_NAME
    assert "automated-backups/" in args[2]

    assert kwargs["ExtraArgs"]["ServerSideEncryption"] == "AES256"


# ==========================================
# FAILED S3 UPLOAD TEST
# ==========================================

@patch.object(backup.s3, "upload_file")
def test_failed_s3_upload(
    mock_upload,
    tmp_path,
    monkeypatch,
    capsys
):

    test_file = tmp_path / "example.py"
    test_file.write_text("print('test')")

    mock_upload.side_effect = ClientError(
        {
            "Error": {
                "Code": "AccessDenied",
                "Message": "Test permission denied"
            }
        },
        "PutObject"
    )

    monkeypatch.setattr(
        backup,
        "BASE_DIR",
        tmp_path
    )

    monkeypatch.setattr(
        backup,
        "collect_backup_files",
        lambda: [test_file]
    )

    backup.upload_backups()

    output = capsys.readouterr().out

    assert "Failed uploads: 1" in output
    assert "Successful uploads: 0" in output
    assert "FAILED:" in output


# ==========================================
# EMPTY BACKUP TEST
# ==========================================

@patch.object(backup.s3, "upload_file")
def test_no_files_found(mock_upload, monkeypatch, capsys):

    monkeypatch.setattr(
        backup,
        "collect_backup_files",
        lambda: []
    )

    backup.upload_backups()

    output = capsys.readouterr().out

    assert "No eligible files found." in output

    mock_upload.assert_not_called()
