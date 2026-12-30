from tabulate import tabulate
from src.b_scan import scan_input_folder

from src.a_config import INPUT_FOLDER
from src.a_config import REQUIRED_COLUMNS

from src.a_cli_cmd import get_command
from src.c_read import read_file
from src.d_structure import verify_structure
from src.e_missing import check_missing_data

print(f"\n🏗️ WAREHOUSE INVENTORY RECONNAISSANCE PIPELINE🏗️\n")
print(f"🔎 Commencing folder scanning....\n")

arg = get_command()
raw = scan_input_folder(INPUT_FOLDER, arg.file_pattern)

print("📤Files discovered")

for file in raw:

    print(f"\n📂File name: {file.name}")
    print(f"🟰 file pattern used: {arg.file_pattern}")

    raw_data = read_file(file)
    print(f"\n📜 extracted table")
    print(tabulate(raw_data, headers="keys", tablefmt="grid"))

    df_data, file_info = verify_structure(raw_data)
    print(f"\n🗺️ file statistics")
    print(file_info)

    missing_records = check_missing_data(df_data, REQUIRED_COLUMNS)
    print(f"\n 🚫 missing records")
    print(tabulate(missing_records, headers="keys", tablefmt="grid"))
