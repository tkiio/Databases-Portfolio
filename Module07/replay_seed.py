"""Demonstrate repeatable ingestion of the project's synthetic seed in a separate database."""
import argparse
import sqlite3
from contextlib import closing
from pathlib import Path

TABLES = (
    "team", "player", "competition", "season",
    "player_spell", "match", "appearance", "match_event",
)


def ingest(team_repo: Path, destination: Path) -> None:
    schema = (team_repo / "sql/01_schema.sql").read_text()
    integrity = (team_repo / "sql/03_integrity.sql").read_text()
    seed = (team_repo / "sql/02_seed.sql").read_text()

    with closing(sqlite3.connect(":memory:")) as source:
        for script in (schema, integrity, seed):
            source.executescript(script)

        with closing(sqlite3.connect(destination)) as target:
            target.execute("PRAGMA foreign_keys = ON")
            # Refuse to use an unrelated or partially initialized database.
            present = {row[0] for row in target.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'"
            )}
            if not present:
                target.executescript(schema)
                target.executescript(integrity)
            elif present != set(TABLES):
                raise ValueError("Choose a separate demonstration database with the eight core tables.")

            with target:
                target.execute("BEGIN IMMEDIATE")
                for table in TABLES:
                    columns = source.execute(f'PRAGMA table_info("{table}")').fetchall()
                    names = ", ".join(f'"{column[1]}"' for column in columns)
                    key = ", ".join(f'"{column[1]}"' for column in columns if column[5])
                    values = ", ".join("?" for _ in columns)
                    select = f'SELECT {names} FROM "{table}" ORDER BY {key}'
                    expected = source.execute(select).fetchall()
                    current = target.execute(select).fetchall()
                    before = len(current)
                    # BEFORE INSERT triggers execute even on a primary-key conflict.
                    # Skip already matching records before any write is attempted.
                    if current and current != expected:
                        raise ValueError(f"{table} differs from the seed; the import will be rolled back.")
                    if not current:
                        target.executemany(
                            f'INSERT INTO "{table}" ({names}) VALUES ({values})',
                            expected,
                        )
                    actual = target.execute(select).fetchall()
                    if actual != expected:
                        raise ValueError(f"{table} differs from the seed; the import will be rolled back.")
                    print(f"{table}: {before} -> {len(actual)}")

                if target.execute("PRAGMA foreign_key_check").fetchall():
                    raise ValueError("Foreign key violations")
                print("All imported records match the seed; no foreign-key violations.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("team_repo", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    ingest(args.team_repo, args.destination)
