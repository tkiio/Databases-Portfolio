# Reflection 2

The legacy-schema audit helped me see why a database needs more than tables and columns: keys and relationships need to be enforced. I ran the queries and found an orphan job, a duplicated part number, and a comma-separated parts list that caused a join to miss a job. 

I also learned that storing prices as text can give incorrect comparison results, and that checking a date’s format does not prove it is a valid date. The most difficult part was tellling the difference between what the data seemed to mean from what the schema actually guaranteed.My pod helped me understand cardinality,entities, attributes, relationships, inheritance and generalization and I helped by explaining why a comma-separated list breaks 1NF during the pod discussion which was really helpfull.

 I verified the findings by running the SQL queries and reviewing the schema. My unanswered question would be how can someone ensure every machine belongs to exactly one subtype in the separate-table inheritance design?

The [study log](../module-02/study-log.md) records the AI explanation of a failed join and the check against actual SQL results. I can now identify a foreign-key problem and explain why a list of parts needs its own table.
