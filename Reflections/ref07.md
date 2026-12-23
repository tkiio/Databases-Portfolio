# Reflection 7

For our final project we worked on ZimScout, a football database and website. My part was generating synthetic data for the clubs, players, matches and transfers. I found it interesting how the other members could use the same dataset to create player profiles, standings and comparisons.

The most difficult part was integrating everything. Some of the reference files were made for a twelve-table schema while our main repository used eight tables. This meant that queries and the seed could work separately and still fail when we put them together. My pod mates were Trevor Nyongesa and Ryan Reilly Oduory. Working with the other pod made it clear why we needed to agree on the same schema and test our work against it.

I had some AI help with adapting the generator and tests. The original seed failed because it tried to use a table that did not exist. The updated version was checked against the shared schema, and all ten of my dataset tests passed. The final project also passed 83 tests after a fresh rebuild. My main takeaway is to agree on the table names early and check the whole system before integrating a new part.

I feel comfortable explaining why we used a fixed seed, how transfers are stored and how the match scores are checked. Our shared seed is designed for a fresh database. In a separate replay check, the overlap trigger rejected my first attempt at using ON CONFLICT DO NOTHING. Comparing the existing rows before inserting let the same dataset be loaded twice without increasing its size. [Replay results](../Module07/docs/replay-results.txt)

[Module 7](../Module07/README.md) · [My contribution](https://github.com/tmuswere/zimfootball-data/pull/2)
