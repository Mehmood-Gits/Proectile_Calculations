#!/usr/bin/env python3
"""One-command downloader — copies EVERY file from the Projectile_Calculations
GitHub repository into the folder you run it in.

No git, curl, or tar needed — only Python 3 (which the project requires anyway).
Works on Windows, macOS, and Linux.

Usage:
    python download_project.py            # downloads the default "main" branch
    python download_project.py <branch>   # download a specific branch

Run it inside the folder where you want the files to appear.
"""

import io
import os
import sys
import urllib.request
import zipfile

REPO_OWNER = "Mehmood-Gits"
REPO_NAME = "Projectile_Calculations"
DEFAULT_BRANCH = "main"


def download_repo(branch: str, target_dir: str) -> int:
    """Download the repo zipball and extract all files into target_dir.

    Returns the number of files copied.
    """
    zip_url = (
        f"https://github.com/{REPO_OWNER}/{REPO_NAME}/"
        f"archive/refs/heads/{branch}.zip"
    )
    print(f"Downloading {REPO_OWNER}/{REPO_NAME} ({branch}) ...")
    try:
        with urllib.request.urlopen(zip_url, timeout=120) as response:
            data = response.read()
    except Exception as exc:  # noqa: BLE001 - report any network/HTTP failure
        print(f"ERROR: could not download the repository: {exc}")
        print("Check your internet connection and that the branch name is right.")
        sys.exit(1)

    copied = 0
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        for name in zf.namelist():
            # GitHub zips are wrapped in a top-level folder like
            # "Projectile_Calculations-main/..." — strip it off.
            rel_path = name.split("/", 1)[1] if "/" in name else ""
            if not rel_path:
                continue
            dest = os.path.join(target_dir, rel_path)
            if name.endswith("/"):
                os.makedirs(dest, exist_ok=True)
            else:
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                with zf.open(name) as src, open(dest, "wb") as out:
                    out.write(src.read())
                copied += 1

    return copied


def main() -> None:
    branch = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_BRANCH
    target_dir = os.getcwd()
    copied = download_repo(branch, target_dir)
    print(f"Done! {copied} file(s) copied into: {target_dir}")
    print("Everything from the repository is now in this folder.")


if __name__ == "__main__":
    main()
