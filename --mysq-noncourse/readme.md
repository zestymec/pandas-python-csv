# MySQL Queries, Joins, Subqueries & DDL/DML Practice

A hands-on collection of runnable MySQL scripts covering database setup, table alterations (`ALTER`, `DELETE`, `TRUNCATE`), aggregate queries (`GROUP BY`, `ORDER BY`, `LIMIT`), SQL joins and anti-joins, employee self joins, scalar and derived-table subqueries, and visual reference diagrams.

## Table of Contents

- [Repository Structure](#repository-structure)
- [SQL Scripts Overview](#sql-scripts-overview)
- [Quickstart](#quickstart)
- [Python Helper CLI (`main.py`)](#python-helper-cli-mainpy)
- [Visual Reference Diagrams](#visual-reference-diagrams)
- [Real-World Query Patterns](#real-world-query-patterns)
- [FAQ](#faq)
- [Audit / Notes](#audit--notes)

---

## Repository Structure

```text
--mysq-noncourse/
├── README.md
├── main.py
├── docs/
│   └── assets/
│       ├── mysql-data-types-reference.png
│       └── sql-command-types-ddl-dml-dcl-tcl.png
├── schema/
│   ├── 01_college_student_payment.sql
│   └── 02_classroom_joins_employee.sql
└── queries/
    ├── 01_ddl_alter_lifecycle.sql
    ├── 02_aggregations_and_practice.sql
    ├── 03_joins_and_anti_joins.sql
    ├── 04_self_join_hierarchy.sql
    └── 05_subqueries_and_filters.sql
```

---

## SQL Scripts Overview

### Schemas & Seed Data (`schema/`)

| File | Tables Created | Purpose |
| :--- | :--- | :--- |
| [schema/01_college_student_payment.sql](schema/01_college_student_payment.sql) | `student`, `payment`, `goodstudent` (plus scratch `bazaurapk.employes`) | Seeds `college` with student records, payment modes, and Delhi/Mumbai/Pune scores. |
| [schema/02_classroom_joins_employee.sql](schema/02_classroom_joins_employee.sql) | `student`, `course`, `employee` | Seeds matching/unmatched `student` and `course` IDs plus `employee.manager_id` hierarchy data. |

### Practice Queries (`queries/`)

| File | Topics Covered | Requires |
| :--- | :--- | :--- |
| [queries/01_ddl_alter_lifecycle.sql](queries/01_ddl_alter_lifecycle.sql) | `ALTER TABLE` (`ADD`, `MODIFY`, `CHANGE`, `DROP`, `RENAME`), `DELETE`, `TRUNCATE` | `schema/01` |
| [queries/02_aggregations_and_practice.sql](queries/02_aggregations_and_practice.sql) | `SELECT`, `ORDER BY`, `LIMIT`, `MAX`, `COUNT`, `AVG`, `GROUP BY` | `schema/01` |
| [queries/03_joins_and_anti_joins.sql](queries/03_joins_and_anti_joins.sql) | `INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`, `FULL OUTER JOIN` (`UNION`), Left/Right/Full Anti-Joins | `schema/02` |
| [queries/04_self_join_hierarchy.sql](queries/04_self_join_hierarchy.sql) | Self join mapping `employee.manager_id` to manager names | `schema/02` |
| [queries/05_subqueries_and_filters.sql](queries/05_subqueries_and_filters.sql) | `UPDATE` with `RAND()`, scalar `AVG` subquery, modulo filter, derived table on `goodstudent` | `schema/01` + `schema/02` |

---

## Quickstart

Run scripts directly with the `mysql` CLI from inside `--mysq-noncourse/`.

### 1. DDL Lifecycle & Aggregations

```bash
mysql -u root -p < schema/01_college_student_payment.sql
mysql -u root -p < queries/02_aggregations_and_practice.sql
mysql -u root -p < queries/01_ddl_alter_lifecycle.sql
```

> Note: `queries/01_ddl_alter_lifecycle.sql` ends with `TRUNCATE TABLE student`, so run `queries/02_aggregations_and_practice.sql` first or re-run `schema/01_college_student_payment.sql` afterward.

### 2. Joins, Anti-Joins, Self Joins & Subqueries

```bash
mysql -u root -p < schema/01_college_student_payment.sql
mysql -u root -p < schema/02_classroom_joins_employee.sql
mysql -u root -p < queries/03_joins_and_anti_joins.sql
mysql -u root -p < queries/04_self_join_hierarchy.sql
mysql -u root -p < queries/05_subqueries_and_filters.sql
```

---

## Python Helper CLI (`main.py`)

`main.py` uses only the Python standard library (`argparse`, `pathlib`) so you can browse scripts and verify assets without a live MySQL server:

```bash
# List all .sql scripts in schema/ and queries/
python3 main.py --list

# Print a specific script by relative path or filename
python3 main.py --show queries/03_joins_and_anti_joins.sql
python3 main.py --show 04_self_join_hierarchy.sql

# Verify all expected SQL files and docs/assets/ images exist
python3 main.py --check
```

---

## Visual Reference Diagrams

Tutorial notes referenced during study:
- [SQL Tutorial Part 1](https://www.youtube.com/watch?v=hlGoQC332VM)
- [SQL Tutorial Part 2](https://www.youtube.com/watch?v=LEx96-CkB1Q)

### SQL Command Types (DDL, DML, DQL, DCL, TCL)
![SQL Command Types](docs/assets/sql-command-types-ddl-dml-dcl-tcl.png)

### MySQL Data Types Reference
![MySQL Data Types Reference](docs/assets/mysql-data-types-reference.png)

---

## Real-World Query Patterns

- **Aggregated Reporting (`GROUP BY`):** Counting `payment` rows by `mode` or averaging `student.marks` by `city` demonstrates summary metrics for analytics queries.
- **Unmatched Record Detection (Anti-Joins):** `LEFT JOIN ... WHERE course.id IS NULL` and `RIGHT JOIN ... WHERE student.id IS NULL` locate orphan records or unassigned items; combining both with `UNION` produces a symmetric difference in MySQL.
- **Manager-Employee Hierarchies (Self Joins):** Joining `employee AS a` to `employee AS b` on `a.id = b.manager_id` resolves parent-child relationships within one table.
- **Dynamic Thresholds (Subqueries):** Filtering with `WHERE marks > (SELECT AVG(marks) FROM student)` and querying a derived table (`FROM (SELECT marks FROM goodstudent WHERE city = "Delhi") AS delhi_students`) avoids hardcoding threshold values.

---

## FAQ

**Why does `schema/02_classroom_joins_employee.sql` drop and recreate `student`?**  
`schema/01` defines `student` with `(rollno, name, marks, grade, city)` for aggregations and `ALTER TABLE` practice, whereas `schema/02` defines `student` with `(id, name)` to match `course.id` in join exercises.

**Why does `queries/05_subqueries_and_filters.sql` need `schema/01` as well as `schema/02`?**  
Its final derived-table query selects from `goodstudent`, which is created in `schema/01_college_student_payment.sql`.

**Why are `SET SQL_SAFE_UPDATES = 0` and `= 1` included in `queries/01` and `queries/05`?**  
MySQL safe-update mode blocks `DELETE` and `UPDATE` statements that do not filter by a key column in `WHERE`. Toggling it around those statements prevents `Error Code: 1175` in clients like MySQL Workbench.

---

## Audit / Notes

Summary of issues cleaned up when splitting the original `umer.sql` and `readme.md`:

- **Raw Duplicates:** Removed duplicated `college.student` setup blocks and the duplicated `student`/`course`/`employee` join block.
- **Stray `]` Syntax Error:** Fixed `CREATE database college;]` to `CREATE DATABASE IF NOT EXISTS college;`.
- **Missing Semicolons:** Added missing `;` terminators on `CREATE TABLE`, `INSERT INTO`, and `SELECT` statements.
- **Unused `s` Aliases:** Removed unused `s` table aliases from `SELECT rollno, name FROM student s` and `SELECT MAX(marks) FROM student s`.
- **Invalid `INTERSECT ... IS NULL` Anti-Join Attempt:** Kept commented out in [queries/03_joins_and_anti_joins.sql](queries/03_joins_and_anti_joins.sql) with a note explaining why `INTERSECT` and `WHERE student.id = course.id IS NULL` do not compute an anti-join; the working `UNION` anti-join queries follow right below it.
- **Un-scripted Views:** Original notes ended with `"learnend view and. extra"`, without any `CREATE VIEW` SQL statements written.
