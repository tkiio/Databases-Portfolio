# Module 2 — ER modeling and schema auditing

This module studies entities, keys, relationships, cardinality, normalization, and integrity constraints by auditing a deliberately flawed maintenance database.

## Learning goals and evidence

1. Reconstruct an ER/EER model, including entities, attributes, keys, relationships and cardinalities. — [ER audit](er-audit.md) · [Study sketches](study-log.md)
2. Prove integrity defects, including missing foreign keys, orphan rows, redundant data and normalization violations. — [Integrity audit findings](integrity-audit.md) · [SQL checks](integrity-audit.sql)
3. Distinguish entities, attributes, relationships and natural versus surrogate keys. — [Study log](study-log.md) · [Key design](contract-notes.md)
4. Express a schema as a code-first contract with Pydantic and SQLAlchemy. — [Python contract](contract.py) · [Corrected DDL](contract-ddl.sql)
5. Write the business requirements that the original schema failed to enforce. — [ER audit](er-audit.md) · [Repaired contract](contract-notes.md)

## Portfolio evidence

- [Study log](study-log.md) — references, findings, four ER sketches, and a verified sensor-count proof.
- [ER audit](er-audit.md) — entities, intended keys, reconstructed diagram, and observed cardinalities.
- [Rebuild the legacy database](setup_legacy.sql) — run with `sqlite3 module-02/legacy.db < module-02/setup_legacy.sql`.
- [Cardinality queries](cardinality.sql) and [integrity queries](integrity-audit.sql) — reproducible SQL evidence.
- [Integrity audit findings](integrity-audit.md) — query results and production impact.
- [Pydantic and SQLAlchemy contract](contract.py), [emitted DDL](contract-ddl.sql), and [design notes](contract-notes.md).
- [Inheritance comparison](inheritance.md) and [Mermaid lab](mermaid-lab.md).
- [Evidence notes](evidence/README.md) and [SQLite round-trip schema](roundtrip-schema.txt).
- [Reflection 2](../Reflections/ref02.md).

The generated `legacy.db` is local and ignored by Git; rebuild it from the setup script when needed.
