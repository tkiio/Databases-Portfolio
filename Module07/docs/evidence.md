# Module 7 – Evidence

The team project is [ZimScout](https://github.com/tmuswere/zimfootball-data). Results identified as team measurements come from its committed evidence. A fresh copy of the integrated commit `dc89f49` was rebuilt on my Mac for the final portfolio check. See the [actual output](test-results.txt).

## 1. Index

The team's lookup benchmark uses 66,000 replicated appearances and 23,500 events. The query looks up appearances for one player.

~~~sql
SELECT appearance_id, match_id, minutes_played
FROM bench_appearance
WHERE player_id = ?
ORDER BY appearance_id;
~~~

| State | Plan | Median time |
| --- | --- | ---: |
| Before the player index | SCAN bench_appearance | 8.5139 ms |
| After the index on player_id | SEARCH bench_appearance USING INDEX ix_bench_player (player_id=?) | 1.1129 ms |

The result stays the same. The unrelated minutes index did not change the lookup plan. Both plans also use a temporary B-tree for ordering. This is a team benchmark on an expanded sample, not the size of the original dataset. [Recorded benchmark](https://github.com/tmuswere/zimfootball-data/blob/main/docs/local-index-results.txt) · [Benchmark script](https://github.com/tmuswere/zimfootball-data/blob/main/scripts/benchmark.py)

## 2. Injection

For a separate local check on the rebuilt synthetic database, a string-built player-name lookup and the equivalent bound query were compared. Both performed SELECT only.

~~~python
# Unsafe string construction
sql = "SELECT player_id FROM player WHERE full_name = '" + name + "'"
rows = conn.execute(sql).fetchall()

# Bound parameter
rows = conn.execute(
    "SELECT player_id FROM player WHERE full_name = ?", (name,)
).fetchall()
~~~

A test name containing an SQL quote and OR condition returned all 120 players in the unsafe example. The bound version returned 0 rows for the same input and 1 for the valid name Demo Player 001.

The production player directory binds search terms and filters. Sort expressions come from an allowlist. [Application queries](https://github.com/tmuswere/zimfootball-data/blob/main/queries.py) · [Actual security check output](test-results.txt)

## 3. Integrity

Member 3 created a trigger to prevent overlapping registrations. Player 1 already has a registration beginning in January 2025. The integrity test attempts to insert a second one during that period:

~~~sql
INSERT INTO player_spell(player_id, team_id, from_date, spell_type)
VALUES (1, 2, '2025-06-01', 'permanent');
~~~

The statement is rejected with the overlapping registration error. The integrated tests also check match dates, eligibility and score/event consistency. [Integrity triggers](https://github.com/tmuswere/zimfootball-data/blob/main/sql/03_integrity.sql) · [Integrity tests](https://github.com/tmuswere/zimfootball-data/blob/main/tests/test_integrity.py)

## 4. AI log

AI helped with my data generation, adaptation and verification. These are three concrete examples from my Member 2 work.

| AI-assisted suggestion or draft | Problem | Change and how it was verified |
| --- | --- | --- |
| Initial generator for a twelve-table reference schema | It inserted into source, which did not exist in the team schema. | Adapted the insert statements to the eight-table schema and loaded the generated seed. |
| Initial tests could fall back to the separate reference schema | Passing the reference tests did not prove that the shared schema worked. | Changed them to load the actual team SQL file. The ten dataset tests passed, including regeneration equality. |
| Initial assist check only compared the number of assists and goals at a given minute | The count could agree even if the scorer assisted himself. | Added a check for a different scorer on the same team, in the same match and minute. The updated assist test passed. |

[Original dataset verification and AI disclosure](https://github.com/tmuswere/zimfootball-data/blob/main/docs/dataset-verification.md)

The personal repeat-import demonstration also caught a trigger interaction. ON CONFLICT DO NOTHING still ran the BEFORE INSERT overlap check. The revised script checks the actual rows before deciding whether to write. [Replay results](replay-results.txt) · [Replay script](../replay_seed.py)

## 5. Size and final checks

| Item | Observed value |
| --- | ---: |
| Players | 120 |
| Matches | 60 |
| Appearances | 1,320 |
| Match events | 470 |
| Operational SQLite file | 241,664 bytes |
| Analytical SQLite file | 65,536 bytes |
| Parquet file | 8,321 bytes |
| Foreign-key violations | 0 |
| Full integrated test suite | 83 passed |

The analytical export contains one row per appearance. The two analytical snapshots have matching records and football event totals. The separate JSON table exists in the operational database but is empty in this freshly built seed. All data files are rebuilt from the team code.

[Fresh build and test output](test-results.txt) · [Team analytics verification](https://github.com/tmuswere/zimfootball-data/blob/main/docs/analytics-verification.md) · [Module 7](../README.md)
