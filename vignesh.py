from typing import Iterable, Union
import csv
import sys
import os

Number = Union[int, float]

class InvalidNumberError(Exception):
    """Raised when input contains non-numeric values."""
    pass

def parse_numbers_from_line(line: str) -> Iterable[Number]:
    """Parse numbers from a line (space or comma separated)."""
    for tok in line.replace(",", " ").split():
        tok = tok.strip()
        if not tok:
            continue
        try:
            if "." in tok or "e" in tok.lower():
                yield float(tok)
            else:
                yield int(tok)
        except ValueError:
            raise InvalidNumberError(f"Invalid number: {tok!r}")

def parse_numbers_from_csv(file_path: str) -> Iterable[Iterable[Number]]:
    """Yield numbers per row from a CSV file."""
    with open(file_path, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            numbers = []
            for cell in row:
                cell = cell.strip()
                if not cell:
                    continue
                try:
                    if "." in cell or "e" in cell.lower():
                        numbers.append(float(cell))
                    else:
                        numbers.append(int(cell))
                except ValueError:
                    raise InvalidNumberError(f"Invalid number: {cell!r}")
            yield numbers

def add_numbers(numbers: Iterable[Number]) -> Number:
    """Memory-efficient addition of numbers from any iterable."""
    total: Number = 0
    for n in numbers:
        total += n
    return total

def process_file_per_testcase(file_path: str) -> None:
    """Process file and print sum for each test case (line)."""
    try:
        if file_path.endswith('.csv'):
            # CSV: each row is a test case
            for idx, row_numbers in enumerate(parse_numbers_from_csv(file_path), start=1):
                try:
                    total = add_numbers(row_numbers)
                    print(f"Test case {idx}: {total}")
                except InvalidNumberError as e:
                    print(f"Test case {idx} ERROR: {e}", file=sys.stderr)
        else:
            # Plain text file: each line is a test case
            with open(file_path, encoding='utf-8') as f:
                for idx, line in enumerate(f, start=1):
                    if not line.strip():
                        continue
                    try:
                        numbers = parse_numbers_from_line(line)
                        total = add_numbers(numbers)
                        print(f"Test case {idx}: {total}")
                    except InvalidNumberError as e:
                        print(f"Test case {idx} ERROR: {e}", file=sys.stderr)
    except FileNotFoundError:
        print(f"ERROR: File not found: {file_path}", file=sys.stderr)
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)

def save_new_file(file_path: str):
    """Prompt user to create a new file line by line."""
    print("Enter numbers line by line. Type 'done' to finish:")
    with open(file_path, "w", encoding="utf-8", newline='') as f:
        writer = csv.writer(f)
        while True:
            line = input()
            if line.strip().lower() == "done":
                break
            row = [x.strip() for x in line.replace(",", " ").split() if x.strip()]
            writer.writerow(row)
    print(f"File saved as '{file_path}'.")

def main():
    print("Choose option:")
    print("1. Create new file and add numbers (multiple test cases)")
    print("2. Use existing file to sum numbers per line")
    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        file_path = input("Enter new file name (e.g., numbers.csv): ").strip()
        if os.path.exists(file_path):
            overwrite = input("File exists. Overwrite? (y/n): ").strip().lower()
            if overwrite != "y":
                print("Operation cancelled.")
                return
        save_new_file(file_path)
        process_file_per_testcase(file_path)

    elif choice == "2":
        file_path = input("Enter existing file name: ").strip()
        if not os.path.exists(file_path):
            print(f"ERROR: File '{file_path}' does not exist.")
            return
        process_file_per_testcase(file_path)

    else:
        print("Invalid choice. Exiting.")

if __name__ == "__main__":
    main()
