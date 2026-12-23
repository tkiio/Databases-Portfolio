# Module 3 — SQL, query plans and indexes

This module uses a small warehouse database to check what a SQL query returns and how SQLite runs it.

## Learning goals and evidence

1. Build complex SQL queries using joins, aggregation, subqueries and window functions — [City report](Task-01.md) · [Query rewrites](Task-05.md).
2. Read EXPLAIN QUERY PLAN and distinguish a scan, search and covering index — [Dashboard plan](Task-01.md) · [Index plans](Task-02.md) · [Covering-index example](sql-notes.md#covering-index-example).
3. Benchmark indexes and explain when the planner ignores them — [Repeated timing results and negative case](Task-02.md).
4. Generate and verify SQL using an LLM, checking correctness, performance and edge cases — [Dashboard verification](Task-01.md) · [Benchmark](Task-02.md) · [Reflection](../Reflections/ref03.md).
5. Prevent SQL injection using bound parameters — [Injection demonstration](Task-03.md) · [Python script](injection_demo.py).

## Tasks

| Task | Evidence | What I learned |
| --- | --- | --- |
| 1 | [City dashboard and query plan](Task-01.md) | SQLite can start with a different table than I predicted. |
| 2 | [Index benchmark](Task-02.md) | The date index helped a single-day lookup. The dashboard still used its original plan. |
| 3 | [Bound parameters](Task-03.md) | SQL values should be passed separately from the query text. |
| 4 | [Relational algebra](Task-04.md) | Filtering, joining, projecting and grouping each do a different job. |
| 5 | [Optional query rewrites](Task-05.md) | The grouped, correlated and window queries returned the same counts. |

[Study notes and questions](sql-notes.md) · [Reflection 3](../Reflections/ref03.md) · [Portfolio home](../README.md)

[The setup script](setup.sql) builds the local warehouse database. From the portfolio root, run `sqlite3 Module03/warehouse.db < Module03/setup.sql` to create it. The database file stays local.
