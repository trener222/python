import pathlib


def folder_size(path: str | pathlib.Path) -> tuple[int, int]:
    count = 0
    size = 0

    for item in pathlib.Path(path).iterdir():
        if item.is_file():
            count += 1
            size += item.stat().st_size

    return count, size