from pathlib import Path


def scan_input_folder(input_dir, file_pattern):

    folder_dir = Path(input_dir)

    if not folder_dir.exists:
        raise FileNotFoundError(f"{input_dir} not found")

    if not folder_dir.is_dir:
        raise NotADirectoryError(f"{input_dir} is not a folder")

    files = sorted(file for file in folder_dir.glob(file_pattern) if file.is_file())

    if not files:
        raise ValueError(f"no files found matching {file_pattern}")

    return files
