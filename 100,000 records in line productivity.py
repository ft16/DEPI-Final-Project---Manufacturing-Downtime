from __future__ import annotations

import random
from copy import copy
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font


INPUT_FILE = Path(
    r"F:\Fady\Courses\DEPI\R5_Projects\Data Analytics\Junior Data Analyst\16. [S40] Capstone Project\Datasets\Manufacturing Downtime\Manufacturing_Line_Productivity.xlsx"
)
OUTPUT_FILE = INPUT_FILE.with_name("Manufacturing_Line_Productivity_100000.xlsx")
TARGET_RECORDS = 100_000
RANDOM_SEED = 42  
SOURCE_SHEET = "Line productivity"
FLAG_COLUMN = "Data Type"


def main() -> None:
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input workbook not found: {INPUT_FILE}")

    source_book = load_workbook(INPUT_FILE, data_only=False, read_only=True)
    if SOURCE_SHEET not in source_book.sheetnames:
        raise ValueError(
            f"Worksheet {SOURCE_SHEET!r} was not found. Available sheets: "
            + ", ".join(source_book.sheetnames)
        )

    source_sheet = source_book[SOURCE_SHEET]
    source_rows = list(source_sheet.iter_rows(values_only=True))
    if not source_rows:
        raise ValueError("The source worksheet is empty.")

    headers = list(source_rows[0])
    while headers and headers[-1] is None:
        headers.pop()
    if not headers or all(value is None for value in headers):
        raise ValueError("Could not find column headers in the first row.")

    records = []
    for row in source_rows[1:]:
        values = list(row[: len(headers)])
        values.extend([None] * (len(headers) - len(values)))
        if any(value is not None for value in values):
            records.append(values)

    if not records:
        raise ValueError("No production records were found below the headers.")
    if len(records) > TARGET_RECORDS:
        raise ValueError(
            f"The source already has {len(records):,} records, more than the "
            f"requested {TARGET_RECORDS:,}."
        )


    if FLAG_COLUMN in headers:
        flag_index = headers.index(FLAG_COLUMN)
    else:
        flag_index = len(headers)
        headers.append(FLAG_COLUMN)


    batch_index = headers.index("Batch") if "Batch" in headers else None
    batch_values = [
        row[batch_index]
        for row in records
        if batch_index is not None and isinstance(row[batch_index], (int, float))
    ]
    next_batch = int(max(batch_values)) + 1 if batch_values else None

    rng = random.Random(RANDOM_SEED)
    output_rows = []
    for row in records:
        output_row = row[:]
        output_row.extend([None] * (len(headers) - len(output_row)))
        output_row[flag_index] = "Real"
        output_rows.append(output_row)

    while len(output_rows) < TARGET_RECORDS:
        template = list(rng.choice(records))
        template.extend([None] * (len(headers) - len(template)))
        template[flag_index] = "Dummy"
        if batch_index is not None and next_batch is not None:
            template[batch_index] = next_batch
            next_batch += 1
        output_rows.append(template)

    result_book = Workbook()
    result_sheet = result_book.active
    result_sheet.title = SOURCE_SHEET
    result_sheet.append(headers)
    for row in output_rows:
        result_sheet.append(row)

    result_sheet.freeze_panes = "A2"
    result_sheet.auto_filter.ref = result_sheet.dimensions
    for cell in result_sheet[1]:
        cell.font = copy(cell.font) + Font(bold=True)
    for column_cells in result_sheet.columns:
        letter = column_cells[0].column_letter
        max_width = max(len(str(cell.value or "")) for cell in column_cells[:200])
        result_sheet.column_dimensions[letter].width = min(max(max_width + 2, 12), 28)

    result_book.save(OUTPUT_FILE)
    source_book.close()
    print(f"Created: {OUTPUT_FILE}")
    print(f"Total records: {len(output_rows):,}")
    print(f"Real records: {len(records):,}")
    print(f"Dummy records: {TARGET_RECORDS - len(records):,}")


if __name__ == "__main__":
    main()
