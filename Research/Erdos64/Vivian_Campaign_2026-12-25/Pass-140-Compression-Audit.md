# Pass 140 addendum — Ordered triangle enumeration audit

**Correction to the finite contraction catalogue in Pass 137, not a change to the external theorem or the general conjecture.** The prior 36 four-port catalogue was independently replayed exactly. In the higher-port triangle enumeration, an ordering restriction on oriented module modes was not justified: reflection of the three-module triangle changes which indexed link ports are paired, so sorting oriented modes and retaining only the sorted order can miss canonical signatures. Remove that restriction and enumerate every ordered orientation tuple before canonical deduplication.

The unrestricted ordered replay gives:

| degree | seeds | closed under preserving operations | distinct single-turn menus | maximum order |
|---|---:|---:|---:|---:|
| 5 |42|46|66|25|
| 6 |118|118|108|34|
| 7 |345|345|222|35|

In degree six the old number 116 is corrected to 118: the two additional signatures are both order18. (A second, differently ordered incomplete replay had yielded117.) The full ordered seed histogram is 18:7,24:8,26:18,28:61,30:8,32:8,34:8. All degree-six preserving extensions had no new state; degree-five and seven preserving closure counts reproduce the prior figures. The high-port SINGLE-menu replay with full ordered tuples gives 87 distinct menus at degree8 and55 at degree10; accepted oriented constructions by descending tuple 644:672,554:1440,743:1920,754:720; aggregate size histogram30:672,32:480,34:2880,64:720. Counts of oriented constructions differ with symmetry conventions and repeated equivalent orientations; the earlier orientation filter was unsafe for full signature enumeration.

The complete exact pair/triangle compatibility scan on the corrected single-turn menus reproduces every nonzero degree-pattern count in §1070, including zero interactions involving port degree8 or10. This supports the previously proposed terminality bound, but the complete corrected catalogue's downward IDENTICAL-SIGNATURE membership tests and simultaneous three-parallel-link tests must be rerun before the global grammar closure is treated as fully verified. Downward counts still 8 canonical degree5→4 and40 degree7→6, zero degree6→5; count agreement alone does not establish identical signatures. The other proof layers and bounded-core problem remain conditional/open.

Reproduction: use full matching signatures and two-link composition in §§1058,1065–1066. Enumerate all ordered choices of degree-appropriate modules and ordered link-port pairs, including all permutations for repeated-degree corners; use exact Minkowski sum plus triangle length3, retain only if no power. Canonicalize whole output signatures by port relabelling AFTER composition, record physical order, compare to exact closure catalogue. Do not sort oriented input triples. Subsequent work should retain the corrected full states, recheck downward identities and triple-link constraints, then explore new square contractions. No claim of an unrestricted theorem or formal certificate.
