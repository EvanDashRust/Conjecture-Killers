# Bridge ends in abelian covers of all-H7A networks

Let Q be a finite connected simple cubic quotient. Assume the preceding H7A voltage lemmas, including the spacing lemma without a girth restriction. We call a vertex active when its pole has nontrivial internal voltage. A first-active nonbacktracking walk starts at an active vertex, ends at an active vertex (possibly the starting one), and has no active internal vertex. Its length avoids 1,3,5,6,7. The two strong ports at each active pole also forbid two such ports meeting across a length-two route. This note finishes the case in which Q has a bridge.

The bridge-block tree has a leaf component B. It cannot be a singleton since that vertex would have only one edge in the whole cubic graph. B is 2-connected because it is bridgeless and has maximum degree three: a cut vertex in a bridgeless graph with two components off it would need two incidences into each component. Exactly one vertex z has degree two in B and every other vertex has degree three. Thus its order n is odd and at least five. Write t for its number of active vertices.

## Discharging at the boundary

Compute directed first-active message masks using only nonbacktracking walks inside B, through distance seven. Formally pad z with an empty branch, giving the missing incidence incoming state zero. All regular vertices satisfy precisely the permitted bulk star constraints in `work/parity/verify_twist_spacing.py`. In particular compatibility is valid across branches even if walks meet elsewhere: their concatenation at the star is nonbacktracking, reaches an active endpoint for the first time, and the spacing hypothesis applies also when its endpoints coincide. At z the two real branches and the fictitious empty one satisfy the bulk constraints too. For active z pad the strong/weak flag according to its absent physical port.

For each real edge, the two endpoint transfer contributions are opposites and cancel upon summing. In the original integer certificate each complete star satisfies 24 times its active indicator plus its total transfer at most 3. The discarded contribution of the fictitious incidence has absolute value at most 17. Therefore

    24t ≤ 3n + 17                  if z is active.

For ordinary z use the quarter-integer certificate verified in `work/parity/verify_twist_boundary.py`. In units scaled by four every full star has upper bound 12 with active cost 96, and the sum of just the two real transfers at an ordinary boundary star is at most 12+52. Dividing by four gives

    24t ≤ 3n + 13                  if z is ordinary.

Both tables have been reevaluated with the integer verifier. There are 20 messages, 597 bulk stars and 150 ordinary empty-branch contexts. An LP optimizer is unnecessary for certificate replay.

## From density to a closed turn sequence

Choose a uniformly random binary even edge set of B. At a degree-three vertex all three turn patterns and the empty pattern are equidistributed. Indeed B minus that vertex is connected, so each pair of its incidences occurs on a cycle. At z the nonempty pattern has probability one half. Denote the total integer turn score by W. Normal ordinary poles have their three scores summing to 1 and normal active poles have sum at least −6. At z the unique turn has score at least −1 if ordinary and −2 if active. It follows that

    4 E W ≥ n−7t−3                 if z is ordinary,
    4 E W ≥ n−7t+2                 if z is active.

The cycle-space dimension is (n+1)/2≥3. If every cycle had strictly negative score, then every nonempty even edge set, a vertex-disjoint union of cycles, would have score at most −1. This would give 4 E W ≤ −4 + 4·2^{−(n+1)/2} < −3. Hence the lower bound −3 already guarantees a simple quotient cycle of nonnegative score. Since adjacent actives are forbidden, that cycle contains an ordinary interval-producing pole. The established routing argument lifts it to a physical cycle of dyadic length.

At an active z the transfer inequality gives n−7t+2 ≥ (3n−71)/24 > −3 for all n≥5. For an ordinary z it suffices to have n≥7t. The bound with 13 implies this for n≥31 directly. For odd n in [5,29], computing floor((3n+13)/24) leaves just the exceptions (n,t)=(5,1),(13,2).

## The two small exceptions

At n=5 the complement of a graph with degree list 3,3,3,3,2 is a three-vertex path together with a disjoint edge. Equivalently B is K4 with one edge subdivided. It has a Hamiltonian 5-cycle. A single active anywhere on this cycle gives a forbidden first-active return of length five.

At n=13 there is an independent proof by finite exhaustion in `h7end_independent.py`, using only the standard Python library. Suppress z. The resulting K is a loopless bridgeless cubic multigraph on 12 vertices. It can have at most one pair of parallel edges since only one edge was created by suppression. K has a perfect matching: for every nonempty S each odd component of K−S has odd boundary size and thus at least three boundary edges, since K has no bridge. This gives at most |S| odd components, so Tutte's perfect-matching theorem applies. The complementary spanning 2-factor consists of cycles of lengths at least two, with at most one digon.

List every partition of 12 into cycle sizes of this kind and put the cycles on consecutive integer labels. List every perfect matching of the 12 labels by recursively pairing the smallest unused vertex with each remaining choice. Equivalent matchings may be omitted after a rotation or reflection of a cycle or a swap of equal cycles; the program checks these are genuine symmetries of the base edge multiset and checks the orbit union has exactly 11!! matchings per partition. For each row add the matching to the factor, discard excess parallel edges, and resubdivide each edge that results in a simple graph. Confirm biconnectivity by deleting each possible vertex, then test every pair of marked vertices. This enumerates every potential end; a graph with several perfect matchings may occur several times, which is harmless for impossibility.

The independent walk check simultaneously handles all possibilities for the second active b with first active a. For a nonbacktracking return to a at a forbidden length and without an earlier return to a, b must occur among that walk's internal vertices. Intersect the allowed b set with the internal vertices. For a path of forbidden length from a to b with neither a nor b internal, remove b. Stop exploring any walk at its first return to a and explore to depth seven otherwise. A pair passes only if both directions' surviving sets permit it.

| n | t | Cycle-size partitions | Matching representatives | End representations | Active assignments | Passing first-active rules |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 1 | 1 | 2 | 6 | 30 | 0 |
| 13 | 2 | 14 | 1,975 | 7,486 | 583,908 | 128 |

In **all 128** surviving representations the two marked vertices have the same three neighbours. Each marked vertex has only one weak port, so at least one of those three shared neighbours receives a strong port from both. This is the forbidden length-two route. Thus neither exceptional end exists in a dyadic-free cover.

As a separate cross-check, nauty's `geng -q -C -d2 -D3 13 19:19` gives 777 unlabelled graphs. The direct DFS in `h7end.py` checks all 60,606 active pairs, finds 15 first-active survivors, and detects a strong–strong path in all 15. The two enumerators use different graph-generation algorithms and different walk checkers. Either suffices together with the two transfer bounds and the preceding pole lemmas.

```
python work/parity/verify_twist_boundary.py
python work/reviewer/h7end_independent.py
python work/reviewer/h7end.py
```
