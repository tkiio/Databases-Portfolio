# Module 1 — Databases and local-first data

This page collects my Module 1 notes and evidence for the HSBI Databases course.

## Personal profile
I'm Trevor Kiio, a Mechatronics and Automation student at HSBI. I'm from Kenya and have some experience with HTML, C and C++. I've also tried a bit of app development with AI help. In this class I want to get more comfortable with SQL and see how an app stores its data.

## Learning goals and evidence

1. Explain the project-based course and portfolio assessment. — [Course notes](#how-the-course-works)
2. Set up a personal portfolio from the template with clean Git history and ignored secrets. — [Repository and collaborator evidence](evidence/README.md)
3. Set up and verify the reproducible uv toolchain. — [Toolchain output](uv-check.txt) · [Project configuration](../pyproject.toml) · [Lockfile](../uv.lock)
4. Explain the difference between embedded and client/server databases with measured evidence. — [Timed local telemetry](evidence/telemetry-queries.txt) · [Shared-server test](../Module06b/README.md#concurrency-result)
5. Load telemetry and query it from Python using bound parameters. — [Generator](generate_telemetry.py) · [Loader](load_telemetry.py) · [Bound query](query_telemetry.py) · [Output](evidence/telemetry-queries.txt)
6. Run and verify an LLM-generated query. — [AI query and verification](llm-verification.md)

## How the course works

The labs are based on practical challenges. The portfolio records the code, results and explanations that demonstrate the learning goals, and the final project brings these skills together. The checkpoints give feedback on what I can improve before the final assessment.

[Course assessment](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/syllabus.md#assessment-project-work-20-points) · [Early project idea](story-seed.md)

## Setup and SQLite shell

- [Toolchain verification](uv-check.txt)
- [SQLite shell tour](shell-tour.txt)
- [SQL dump for rebuilding the shell-tour database](tour.sql)

I find `.schema` useful because it tells me how the table was defined before I start writing a query.

## Telemetry exercise

The scripts generate two days of machine readings and load them into a local SQLite database:

1. Generate the CSV: `uv run python module-01/generate_telemetry.py`
2. Load the database: `uv run python module-01/load_telemetry.py`

The generated dataset contains 172,800 readings. The local database measured 10 MB. The database and generated CSV are excluded from Git; the scripts can recreate them.

The script files are [generate_telemetry.py](generate_telemetry.py) and [load_telemetry.py](load_telemetry.py). The [timed SQLite queries](evidence/telemetry-queries.txt) show the counts and maximum vibration. [query_telemetry.py](query_telemetry.py) reads the same file with a bound threshold. Screenshots are in the [evidence gallery](evidence/README.md).

The 172,800 readings fit in a local 10 MB file. SQLite can query it from the app without running a separate service. A shared PostgreSQL server is useful when several people need the same central data, as in the [two-writer exercise](../Module06b/README.md#concurrency-result). A hosted database would add service costs that the team operating it would pay, even for this small dataset.

## Reflection

- [Reflection 1](../Reflections/ref01.md)

## Study notes and links

- [SQL Island](sql-island.md) — tutorial answers from the game examples.
- [LLM query verification](llm-verification.md) — prompt, result, plan and counterexample.
- [Course syllabus](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/syllabus.md) and [Module 1 handout](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/01-introduction-and-local-first.md).
- Pod portfolios for [Ryan](https://github.com/reilly-codes/Database-class) and [Trevor Fidel](https://github.com/TrevorFidel/Database-HSBI).
