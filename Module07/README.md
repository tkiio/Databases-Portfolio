# Module 7 – Final project: ZimScout

[Team repository](https://github.com/tmuswere/zimfootball-data) · [My Member 2 pull request](https://github.com/tmuswere/zimfootball-data/pull/2) · [Evidence](docs/evidence.md) · [Reflection 7](../Reflections/ref07.md)

## The story and project idea

Our final project was ZimScout, a database and website for exploring Zimbabwean football and player statistics. The target user is a football scout who needs to compare players and understand their club history before deciding who to look at more closely. For example, a fictional scout called Brian could shortlist forwards with high goal and assist totals in the 2026 season, then compare their appearances and previous clubs. The other users could be a team coach and a club analyst.

Our first query is to find players with the highest goals in a selected season, with appearances and club information to put the numbers in context. The website also supports checking team standings, match results, player history and comparing two players. I found this idea interesting because the numbers from individual matches can be turned into useful information with SQL.

The club names are real labels. All player profiles, registrations, fixtures and results are synthetic and are generated using Python. We use these records for the academic demo and clearly identify them as fictional.

## Learning goals and evidence

1. Turn a named user’s problem into a schema, a first query and an interface. — [Project story](#the-story-and-project-idea) · [Team ER diagram](https://github.com/tmuswere/zimfootball-data/blob/main/docs/erd.md) · [Application queries](https://github.com/tmuswere/zimfootball-data/blob/main/queries.py)
2. Build a reproducible, idempotent ingestion pipeline. — [Dataset generator](#my-contribution-as-member-2) · [Personal repeat-import proof](docs/replay-results.txt) · [Replay script](replay_seed.py)
3. Prove a performance decision with EXPLAIN QUERY PLAN and timing. — [Index proof](docs/evidence.md#1-index)
4. Enforce a domain rule and secure external inputs. — [Integrity evidence](docs/evidence.md#3-integrity) · [Bound-input evidence](docs/evidence.md#2-injection)
5. Demo the system and defend my own contribution. — [My merged pull request](https://github.com/tmuswere/zimfootball-data/pull/2) · [My reflection](../Reflections/ref07.md) · [Application rebuild and test output](docs/test-results.txt)

## Team and roles

Two pods came together to work on one project. We divided the work as follows.

| Pod | Member | Responsibility |
| --- | --- | --- |
| My pod | Trevor Kiio (me) | Member 2 – synthetic data generation and dataset testing |
| My pod | Trevor Nyongesa | Member 3 – integrity rules, triggers and tests |
| My pod | Ryan Reilly Oduory | Member 4 – SQL reporting and player statistics |
| Other pod | Trevor Muswere | Member 1 – schema design, relationships and validation models |
| Other pod | Tinashe Chigasa | Member 5 – indexing, normalization and frontend contributions |
| Other pod | Rachel Machiya | Member 6 – analytical exports, DuckDB, Parquet and JSON |
| Other pod | Tashinga Chiketa | Member 7 – integration, dependencies and application delivery |

Trevor Muswere provided the schema and project repository. Tashinga Chiketa coordinated integration as part of his assignment. The team repository records technical responsibilities; separate Product Owner, process keeper and pod lead appointments are not listed there. [Team contributions](https://github.com/tmuswere/zimfootball-data#14-collaborative-development)

## The plan and outcome

These are the seven system requirements mapped to the team contributions and recorded development milestones. They describe the finished work and its evidence; the dates are milestones from the repository and class schedule.

| Requirement | Contributor(s) | Milestone |
| --- | --- | --- |
| Relational schema and foreign keys | Trevor Muswere | Schema in place before data integration on 10 Dec |
| Reproducible data generation and loading | Trevor Kiio | Generator and seed committed 10 Dec |
| Measured indexes and query plans | Tinashe Chigasa | Performance experiments 12 Dec |
| Parameterized queries and safe input | Ryan Reilly Oduory, Tashinga Chiketa | Integrated queries and frontend 14 Dec |
| Integrity rules and automation | Trevor Nyongesa | Eight-table integrity rules integrated 13 Dec |
| Performance and storage evaluation | Tinashe Chigasa, Rachel Machiya | Analytical integration and verification by 15 Dec |
| Accessible interface and integration | Tashinga Chiketa and the team | Website and unified tests 14–15 Dec |

We kept the operational data in one local SQLite file. The analytical copy is exported to Parquet for DuckDB experiments. We left live scores, external football APIs, authentication, production hosting and administrative data entry out of the scope.

## My contribution as Member 2

My part was to populate the database using a Python generator. The script uses a fixed random seed of 42, so the same version produces the same data. The generator creates the SQL seed file with the tables and column names from Member 1's schema.

| Data | Result |
| --- | ---: |
| Clubs | 6 |
| Unique players | 120 |
| Seasons | 2 (2025 and 2026) |
| Matches | 60 |
| Appearances | 1,320 |
| Registration records | 132 |
| Transferred players | 12 |
| Goals / assists | 168 / 124 |
| Yellow / red cards | 171 / 7 |

Each club has 20 registered players at the start of each season. The double round-robin scheduling gives 30 matches per season, and each match has 22 starters. Each goal has an event attached to an appearance, and the tests check that the goals for both teams agree with the stored score. Players have historical registrations in `player_spell`, so a transfer can be recorded without creating another player identity.

My files:

- [Python data generator](https://github.com/tmuswere/zimfootball-data/blob/main/scripts/generate_data.py)
- [SQL seed](https://github.com/tmuswere/zimfootball-data/blob/main/sql/02_seed.sql)
- [Dataset tests](https://github.com/tmuswere/zimfootball-data/blob/main/tests/test_dataset.py)
- [Dataset documentation](https://github.com/tmuswere/zimfootball-data/blob/main/docs/dataset.md)
- [Dataset verification](https://github.com/tmuswere/zimfootball-data/blob/main/docs/dataset-verification.md)

Ten dataset tests passed against the eight-table schema. My contribution was merged into the team's main branch through [pull request 2](https://github.com/tmuswere/zimfootball-data/pull/2).

## Problems we faced

Our main issue was getting the parts that we worked on separately to run together. Some of the initial reference packages, including the reporting work and my original seed, used a twelve-table schema. The team's main repository had eight core tables. The seed tried to insert into `source`, which did not exist in the shared schema. Other reports and triggers referred to tables like `competition_season` and columns such as `match.status` that were also missing.

We had to agree on the schema in the main repository as our source of truth. My generator and tests were adapted to use the existing table names, direct season and competition IDs, and the required registration type. Member 4 also adapted the reporting queries and Member 3 adapted the integrity rules. I learned that we should check the shared schema before generating records or writing queries. Otherwise each part can pass its own tests but fail during integration.

The finished application also has a ninth table for optional JSON metadata. This is a separate extension to the eight football tables. The final integration needed the schema, triggers, seed, views and indexes to be loaded in the correct order.

## Running the project

In a fresh clone of the [team repository](https://github.com/tmuswere/zimfootball-data), the three database build commands are:

~~~sh
uv sync
uv run python scripts/init_db.py
uv run python scripts/export_parquet.py
~~~

The build creates the operational SQLite database and analytical snapshots. Both initialization scripts protect existing outputs from being overwritten. The team currently uses a reproducible fresh-database build; the SQL seed itself has primary-key conflicts if loaded twice into the same populated database.

### Repeat-import verification

I also tested a separate replay of the team seed. [replay_seed.py](replay_seed.py) loads the same eight-table data in a disposable database twice. The second run compares existing rows with the expected rows before writing. My first attempt at using ON CONFLICT DO NOTHING hit the overlapping-registration BEFORE INSERT trigger even for an existing row. Checking equality before writing avoided that problem. The [actual results](docs/replay-results.txt) show all eight row counts unchanged on replay and no foreign-key violations. This is a personal demonstration alongside the team's fresh database build.

From the personal portfolio root with the team repository next to it:

~~~sh
demo_dir="$(mktemp -d)"
uv run python Module07/replay_seed.py ../zimfootball-data "$demo_dir/replay.db"
uv run python Module07/replay_seed.py ../zimfootball-data "$demo_dir/replay.db"
~~~

To verify and open the application (from the team project directory):

~~~sh
uv run python -m unittest discover -s tests -v
uv run python app.py
~~~

The Flask website runs on [localhost:5000](http://127.0.0.1:5000). A local Datasette view can also be opened with `uv run datasette data/zimfootball.db -p 8000 -o`.

The final team repository contains the project README, code and component verification files. My [evidence page](docs/evidence.md) brings the professor's five evidence categories together for this personal portfolio, including a fresh build and 83 passing tests. For the pitch, my part is to explain the data generator, the fixed seed, transfer records and the checks against scores and registrations.

[Module 7 handout](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/07-final-project-studio.md) · [Portfolio home](../README.md)
