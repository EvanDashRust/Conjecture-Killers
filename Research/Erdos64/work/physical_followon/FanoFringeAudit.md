# Signed exclusions for the Heawood graph minus two points

In the cyclic Fano labeling, remove points 0 and 1. The retained twelve branch sites are relabeled in increasing order from 0 to 11. All private weight-one, two and three routes, physical branch colors, and matching restrictions use the same hypotheses as HeawoodMatchingAudit.md. The independent weight enumerator obtains 7,024 labeled profiles without a crossing dyadic after the local restrictions. It compares the complete set with the separate producer output, not just its cardinality.

The verifier verify_fano_fringe.py checks all 1,004 orbits of that set under the eight-element stabilizer. For each profile it expands the physical crossing graph. With each choice of two disjoint same-color candidate mates it checks the appropriate affine coset of the ordinary binary cycle space, rejecting connected dyadic edge sets: details are in verify_heawood_matching.py. Pairs making triangles are omitted. These checks determine exactly which matchings avoid crossing or two-mate dyadics in the specified patch.

For any internally compatible matching, fix the boundary signs needed for its branch and marked sites. With flip indicator xᵥ, define Cᵥ as the number of missing crossing incidences. It is three minus present crossing degree at branches and two minus that degree at marked sites, including the end of an added stub. The signed flip gain is

$$
\sum_v (\mathbf 1_{v\ \mathrm{marked}}-C_v)x_v
-\sum_{uv\in T}|x_u-x_v|-2\sum_{uv\in M}x_ux_v .
$$

The verifier maximizes this expression by exact binary variable elimination, independently of the flow test. It records each chosen maximizing flip and recomputes its score from the literal internal cut and signed external incidences. A violating subset can serve against multiple different candidate matchings; every such reuse checks the score with the actual chosen mates. It enumerates every compatible matching at or above the necessary cardinality until finding a feasible prescription or exhausting the possibilities.

| Outcome | Representatives | Labeled profiles |
|---|---:|---:|
| Too few mutually compatible mates | 948 | 6,660 |
| Whole-patch budget met, but a signed subset flip improves every candidate | 46 | 300 |
| Some compatible matching passes all signed flips | 10 | 64 |

The 46 negative representatives in the middle row give 291 candidate matchings meeting the whole-patch budget. All are ruled out by explicit flips. For the ten positive representatives the signed checks also agree with the prior direct replay of every physical subset. The 100 tests obtained by independently adding one or two consecutive fresh crossing subdivision sites to each of the five available branch ports agree with all 50 individual caps in fano_fringe.json. Each new site must still have a unique monochromatic incidence; the final new site also has a missing crossing incidence. All caps are single-port feasibility results.

## Joint obstruction for (4064,1153)

At the separate ports 10 and 11 require two new subdivision sites each, corresponding to the initial portions of two weight-three exits. In that port order their site labels are 18,19 and 20,21. This patch has ten marked sites and six missing crossing incidences, hence requires at least two internal mates. Its exact compatible matching capacity is two. The six candidate pairs and a signed flip gaining two on each are:

| First mate | Second mate | Subset bit mask |
|---|---|---:|
| (12,14) | (13,17) | 4046235 |
| (12,14) | (19,21) | 2080155 |
| (13,15) | (17,20) | 4054427 |
| (13,17) | (14,16) | 4046235 |
| (13,18) | (15,17) | 4054427 |
| (14,16) | (19,21) | 2080155 |

Bit v selects physical vertex v. The two distinct length-three exits cannot both occur in a genuine maximum cut avoiding all local zero- or two-mate dyadics. The argument does not prescribe remote endpoints for the new sites. Files verify_fano_fringe.json and verify_fano_fringe.log contain all per-orbit capacities, checked fringe witnesses and the violating masks with counts.
