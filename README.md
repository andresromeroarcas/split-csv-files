# Split CSV Files

Splits every CSV file in a directory into a given number of roughly equal parts.
The header row is preserved in every part, rows are distributed as evenly as
possible, and the whole directory is processed in one run.

## Requirements

- Python 3.10+ (uses the `str | None` type-hint syntax)

No third-party dependencies — only the Python standard library (`csv`, `math`, `pathlib`).

---

## Usage

```
python split_csv_files.py <input_dir> [num_parts] [output_dir]
```

### Basic examples

| Goal | Command |
|---|---|
| Split every CSV in a folder into 4 parts (default) | `python split_csv_files.py ./data` |
| Split into a custom number of parts | `python split_csv_files.py ./data 10` |
| Write the parts to a separate output folder | `python split_csv_files.py ./data 4 ./out` |
| Use the current directory | `python split_csv_files.py .` |

---

## Arguments

| Argument | Required | Default | Description |
|---|---|---|---|
| `input_dir` | Yes | — | Directory containing the `.csv` files to split. |
| `num_parts` | No | `4` | Number of parts to split each file into. |
| `output_dir` | No | `input_dir` | Where the split files are written. Created if it doesn't exist. |

---

## Output

For each input file `name.csv`, the script writes:

```
name_part1.csv
name_part2.csv
...
name_partN.csv
```

Each part contains the original header followed by its share of the data rows.
When the row count doesn't divide evenly, the remainder is spread across the
first parts (so early parts may have exactly one extra row).

Output files are written alongside the originals unless an `output_dir` is given.

---

## How rows are distributed

- The header row is read once and re-written to **every** part.
- Data rows are divided into `num_parts` contiguous chunks.
- `base_size = floor(total_rows / num_parts)` rows go to each part.
- The leftover `total_rows % num_parts` rows are added one each to the first parts.

Example: 10 data rows into 4 parts → parts of 3, 3, 2, 2 rows.

---

## Encoding

Files are read and written as **UTF-8**. CSV quoting and newlines are handled by
Python's built-in `csv` module.

---

## Error handling

- If `input_dir` is not a directory, the script prints an error and exits with code `1`.
- If no `.csv` files are found in the directory, it prints a notice and exits with code `1`.
- Files with a header but no data rows are skipped with a message.

---

## License

Released under the **Creative Commons Attribution-NonCommercial 4.0 International**
license. See [LICENSE](LICENSE) for details.
