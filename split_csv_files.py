import csv
import math
import sys
from pathlib import Path


def split_csv(input_file: Path, num_parts: int, output_dir: Path) -> None:
    with open(input_file, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = list(reader)

    total_rows = len(rows)
    if total_rows == 0:
        print(f"  Skipping {input_file.name}: no data rows.")
        return

    base_size = math.floor(total_rows / num_parts)
    remainder = total_rows % num_parts

    splits = []
    start = 0
    for i in range(num_parts):
        extra = 1 if i < remainder else 0
        end = start + base_size + extra
        splits.append(rows[start:end])
        start = end

    stem = input_file.stem
    suffix = input_file.suffix

    print(f"  {input_file.name}  ({total_rows} rows  ->  {num_parts} parts)")

    for i, chunk in enumerate(splits, start=1):
        out_path = output_dir / f"{stem}_part{i}{suffix}"
        with open(out_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(chunk)
        print(f"    Part {i}: {len(chunk):>6} rows  ->  {out_path.name}")


def split_directory(input_dir: str, num_parts: int = 4, output_dir: str | None = None) -> None:
    dir_path = Path(input_dir)
    if not dir_path.is_dir():
        print(f"Error: '{input_dir}' is not a directory.")
        sys.exit(1)

    csv_files = sorted(dir_path.glob("*.csv"))
    if not csv_files:
        print(f"No .csv files found in '{input_dir}'.")
        sys.exit(1)

    # Resolve output directory
    out_path = Path(output_dir) if output_dir else dir_path
    out_path.mkdir(parents=True, exist_ok=True)

    print(f"Input dir  : {dir_path}")
    print(f"Output dir : {out_path}")
    print(f"Parts      : {num_parts}")
    print(f"Files found: {len(csv_files)}\n")

    for csv_file in csv_files:
        split_csv(csv_file, num_parts, out_path)

    print("\nDone.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python split_csv_files.py <input_dir> [num_parts] [output_dir]")
        print("       num_parts   defaults to 4")
        print("       output_dir  defaults to input_dir (splits written alongside originals)")
        sys.exit(1)

    input_dir = sys.argv[1]
    parts = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    out_dir = sys.argv[3] if len(sys.argv) > 3 else None

    split_directory(input_dir, parts, out_dir)
