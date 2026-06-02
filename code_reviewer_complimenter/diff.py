from __future__ import annotations

import subprocess


def read_diff(path: str | None) -> str:
    if path:
        with open(path, "r", encoding="utf-8") as handle:
            return handle.read()
    try:
        result = subprocess.run(
            ["git", "diff"],
            check=True,
            capture_output=True,
            text=True,
        )
        return result.stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""


def extract_files(diff_text: str) -> list[str]:
    files: list[str] = []
    for line in diff_text.splitlines():
        if line.startswith("diff --git"):
            parts = line.split()
            if len(parts) >= 4:
                file_path = parts[3]
                if file_path.startswith("b/"):
                    file_path = file_path[2:]
                files.append(file_path)
    return files
