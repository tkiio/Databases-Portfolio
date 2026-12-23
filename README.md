# Trevor Kiio — HSBI Databases Portfolio

Mechatronics and Automation · HSBI

My database course portfolio contains the core modules, evidence of the experiments, my reflections and our final group project.

## Final project — ZimScout

Our seven-member team built a football statistics website using SQLite, Python and Flask, with DuckDB and Parquet for analytics. My contribution was the reproducible synthetic dataset and its tests: **120 players, 60 matches, 1,320 appearances and 12 transfers**.

| Project documentation | Links |
| --- | --- |
| Project overview and my contribution | [Module 7](Module07/README.md) · [Reflection 7](Reflections/ref07.md) |
| Measured results | [Project evidence](Module07/docs/evidence.md) · [83-test verification](Module07/docs/test-results.txt) |
| Team repository and source code | [ZimScout](https://github.com/tmuswere/zimfootball-data) · [My merged contribution](https://github.com/tmuswere/zimfootball-data/pull/2) |

## Course modules

Each module contains its learning goals with links to the corresponding evidence.

| Module | Topics | Main evidence | Reflection |
| --- | --- | --- | --- |
| [01](module-01/README.md) | SQLite, local-first databases, toolchain | [Telemetry and queries](module-01/evidence/telemetry-queries.txt) · [AI query check](module-01/llm-verification.md) | [01](Reflections/ref01.md) |
| [02](module-02/README.md) | ER models, keys and data contracts | [ER audit](module-02/er-audit.md) · [Integrity audit](module-02/integrity-audit.md) | [02](Reflections/ref02.md) |
| [03](Module03/README.md) | SQL queries, indexes, query plans | [Index benchmark](Module03/Task-02.md) · [Bound parameters](Module03/Task-03.md) | [03](Reflections/ref03.md) |
| [04](Module04/README.md) | Constraints, triggers and UPSERT | [CSV replay and rollback](Module04/evidence/upsert.txt) · [Constraint tests](Module04/evidence/constraints.txt) | [04](Reflections/ref04.md) |
| [05](Module05/README.md) | Normalization and denormalization | [FDs and diagrams](Module05/fd-comparison.md) · [Benchmark](Module05/benchmark-results.md) | [05](Reflections/ref05.md) |
| [06a](Module06a/README.md) | DuckDB, Parquet and analytics | [Engine benchmark](Module06a/timings.md) · [Refresh memo](Module06a/memo.md) | [06a](Reflections/ref06a.md) |
| [06b](Module06b/README.md) | JSON, key/value models and shared PostgreSQL | [Decision record](Module06b/README.md#task-3--my-decision-record) · [Concurrency evidence](Module06b/README.md#concurrency-result) | [06b](Reflections/ref06b.md) |
| [07](Module07/README.md) | Final project: ZimScout | [Final project evidence](Module07/docs/evidence.md) | [07](Reflections/ref07.md) |

## Additional material

- [Reflection log](Reflections/README.md)
- [Toolchain verification](module-01/uv-check.txt) · [Module 1 screenshots](module-01/evidence/README.md)
- [Hardware inventory](Hardware/README.md)
- [Course syllabus](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/syllabus.md) · [Course modules](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/00-index.md)

## My pod

- Trevor Kiio (me)
- [Trevor Nyongesa](https://github.com/TrevorFidel/Database-HSBI)
- [Ryan Reilly Oduory](https://github.com/reilly-codes/Database-class)

[All seven final-project members and roles](Module07/README.md#team-and-roles)
