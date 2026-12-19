"""CLI helper to inspect and validate the SQL scripts and assets in this folder."""

import argparse
from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent

EXPECTED_FILES = (
    "README.md",
    "docs/assets/mysql-data-types-reference.png",
    "docs/assets/sql-command-types-ddl-dml-dcl-tcl.png",
    "schema/01_college_student_payment.sql",
    "schema/02_classroom_joins_employee.sql",
    "queries/01_ddl_alter_lifecycle.sql",
    "queries/02_aggregations_and_practice.sql",
    "queries/03_joins_and_anti_joins.sql",
    "queries/04_self_join_hierarchy.sql",
    "queries/05_subqueries_and_filters.sql",
)


def list_sql_files() -> int:
    """List all .sql files under schema/ and queries/."""
    for folder_name in ("schema", "queries"):
        folder = BASE_DIR / folder_name
        print(f"{folder_name}/")
        if not folder.is_dir():
            print("  (missing)")
            continue
        files = sorted(folder.glob("*.sql"))
        if not files:
            print("  (no .sql files)")
            continue
        for file_path in files:
            print(f"  - {file_path.relative_to(BASE_DIR)}")
    return 0


def show_sql_file(target: str) -> int:
    """Print the contents of a .sql file by relative path or filename."""
    candidate = (BASE_DIR / target).resolve()
    try:
        candidate.relative_to(BASE_DIR)
    except ValueError:
        print(f"Error: path must stay inside {BASE_DIR.name}/", file=sys.stderr)
        return 1

    if candidate.is_file() and candidate.suffix == ".sql":
        print(candidate.read_text(encoding="utf-8"), end="")
        return 0

    matches = [
        path
        for folder in ("schema", "queries")
        for path in (BASE_DIR / folder).glob("*.sql")
        if path.name == target
    ]
    if len(matches) == 1:
        print(matches[0].read_text(encoding="utf-8"), end="")
        return 0

    print(f"Error: SQL file not found: {target}", file=sys.stderr)
    return 1


def validate_package() -> int:
    """Verify expected docs, assets, schemas, and query files exist and are non-empty."""
    missing = []
    empty = []

    for rel_path in EXPECTED_FILES:
        full_path = BASE_DIR / rel_path
        if not full_path.is_file():
            missing.append(rel_path)
        elif full_path.stat().st_size == 0:
            empty.append(rel_path)

    if not missing and not empty:
        print(f"OK: all {len(EXPECTED_FILES)} expected files and assets are present.")
        return 0

    for rel_path in missing:
        print(f"MISSING: {rel_path}", file=sys.stderr)
    for rel_path in empty:
        print(f"EMPTY: {rel_path}", file=sys.stderr)
    return 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Browse and validate MySQL schemas, queries, and reference assets."
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--list",
        action="store_true",
        help="List all .sql files in schema/ and queries/ (default).",
    )
    group.add_argument(
        "--show",
        metavar="FILE",
        help="Print a .sql file (e.g. schema/01_college_student_payment.sql or 04_self_join_hierarchy.sql).",
    )
    group.add_argument(
        "--check",
        action="store_true",
        help="Validate that all expected SQL files and docs/assets/ images exist.",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.check:
        return validate_package()
    if args.show:
        return show_sql_file(args.show)
    return list_sql_files()


if __name__ == "__main__":
    raise SystemExit(main())
