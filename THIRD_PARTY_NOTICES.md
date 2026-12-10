# Third-party notices

These are the direct Python dependencies pinned in `pyproject.toml` and `uv.lock`, plus the rclone binary downloaded by `make setup`. The Python licenses below come from the installed distributions' metadata.

| Software | License | Source | Note |
|---|---|---|---|
| boto3 | Apache-2.0 | https://github.com/boto/boto3 | 1.43.115, S3-compatible API client. |
| Flask | BSD-3-Clause | https://github.com/pallets/flask/ | 3.1.3, offline emulator tests. |
| Flask-CORS | MIT | https://github.com/corydolphin/flask-cors | 6.0.5, offline emulator tests. |
| moto | Apache-2.0 | https://github.com/getmoto/moto | 5.2.6 with the S3 extra, S3 emulator. |
| pytest | MIT | https://github.com/pytest-dev/pytest | 9.1.1, test runner. |
| rclone | MIT | https://github.com/rclone/rclone/releases/tag/v1.75.2 | v1.75.2, batch transfer and verification. |

The Python distributions include their license files. The setup script verifies the rclone release archive and installs the executable locally.
