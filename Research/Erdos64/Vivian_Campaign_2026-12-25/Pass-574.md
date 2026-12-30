# Pass 574 — lead transport forces exterior path variation

30 December 2026 UTC. Strengthens the common-receiver physical fusion of [Pass 573](Pass-573.md): a comparison need not retain the same outer placement of the unit interfaces, or even the same raw body, if its complete transit menu is safely contained in the old one. Two different valid placements force different offset power tests on the **same exterior path menu**. A more general mixed-interface comparison gives an exact finite implication obstruction. This concerns actual one-defect minima and is not an unconditional vertex ceiling.

## 1. The physical transport lemma

Use the true one-defect minimum N from [terminal comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/terminal_comparison.md#exact-reduction). Let G be simple and dyadic-free, of order at most N, with minimum degree at least two and at most one bivalent vertex. Select k>=2 actual private two-port slots with pairwise distinct exterior bases x_i, one common actual receiver y, and the same **entire slot price menu A**. Their open interiors are disjoint and miss all outside anchors. Let H be the original exterior after removing all these open interiors and their slot edges, retaining x_i and y and all other original vertices/edges. No new exterior edge is supplied.

Consider a genuine simple connected ordinary two-port core Q with distinct bivalent poles a,b and full other degrees, dyadic-free internally, of order n_Q and exact terminal menu L_Q. It may be a serial chain. It need not be one of the original raw bodies, or have the same exact raw spectrum, if the following containment is verified. Choose new access bits epsilon_i in {0,1} and one receiver connector length h in {0,1,2}. Attach x_i to a by identification when epsilon_i=0 and a single unit edge otherwise. Use identification to y for h=0, a unit edge for h=1, or two unit edges and **one new actual vertex** for h=2. Require for each selected base
~~~
                     L_Q + epsilon_i + h subseteq A.       (1)
~~~
All interfaces here are physical, with zero an identification and not a zero-length edge one can traverse again.

The comparison degree and order guard is explicit:
* A positive-bit base has its H degree plus one, and a zero-bit merged hub has raw degree two plus its surviving exterior incidences and positive leads. The original y has H degree plus two for h=0 and plus one for h>0. For h=2 there is one new bivalent spacer. All other exterior degrees are unchanged absent unintended loops/duplicates. Require minimum degree two and at most one bivalent vertex in the clean graph. It suffices, for h<=1, that all selected bases have H degree at least two, y has H degree at least two, and all other exterior vertices have full degree except at most one already bivalent.
* The comparison has order at most
~~~
       |H| + n_Q-2 + 1_{there is no zero-bit base} + h,
~~~
with further savings when distinct zero-bit anchors actually merge. Require the true resulting order <N, or the displayed upper bound <N to certify this without measuring the quotient. No unknown larger replacement is implicitly licensed.

All unintended loops and duplicates from identifying zero-bit bases have the following tiny exterior witnesses. An H edge between two distinct zero anchors gives an exterior length-one path. Two H edges from two distinct zero anchors to a common external vertex give a length-two path. An H edge from a zero base to a positive base duplicates its lead and gives an exterior length-one path plus the latter lead. The bases are distinct, so these are the only exterior duplications involving their new hub. The core interior is fresh. If h=0 and the retained core has a terminal edge, an H edge from a zero base to y could otherwise duplicate it; but (1) implies 1 belongs to the original slot menu at that very base, contradicting original simplicity. Other raw or receiver-connector edges cannot duplicate an H edge. A loop/duplicate of the types just described therefore gives a power of two equal to 1 or 2 in the indicated actual exterior price plus access bits, not a fictitious dyadic cycle in a nonsimple graph.

If none of these tiny outcomes occurs, the degree-guarded comparison is a simple graph strictly below N, and must contain a dyadic. A cycle using Q as a transit, including its receiver connector, can lift to the actual old slot at the chosen base by (1), with the same exterior path from y. This also covers a core terminal edge. A cycle wholly in Q or wholly in unchanged H is old in lengths. If a cycle does not use Q but visits the shared base hub, it joins two distinct original bases by a simple path in H and uses their two access bits. Two incidences coming from the same former zero anchor would instead lift to an old H cycle. A receiver spine of positive length cannot be used by a cycle that avoids Q, because its private end b is then a dead end. If h=0 the receiver y is simply unchanged in H.

Consequently **some two distinct selected bases have an actual simple exterior path of length t such that**
~~~
                    D=t+epsilon_i+epsilon_j                (2)
~~~
is a power of two, tiny cases included. Its interior avoids all removed slots and the other merged zero-bit base anchors; any positive-bit base may be an ordinary exterior vertex along it. This conclusion does not require the chosen Q to have the original cost or shape, only the checked order, degrees and exact transit containment. It applies in an actual N-minimum or another separately degree-licensed graph; it is not a comparison one may freely make inside a two-defect ordinary body below N.

## 2. Exact hole tests, including paths through the receiver

Write s=epsilon_i+epsilon_j. If the exterior path of (2) avoids y, the two original slots and that exterior path form a simple original cycle with the menu t+A+A. For D>=2 this implies
~~~
                            D+s notin A+A,                  (3)
~~~
since selecting that total price would close an actual 2D-cycle. For a path visiting y internally, let t_i,t_j be its two actual leg lengths to y, so t_i+t_j=t. These legs miss the original selected open slots. If D>=4, then
~~~
                          t_i+s, t_j+s notin A.              (4)
~~~
For instance the old slot at x_j at price t_i+s would close a true D-cycle with the exterior leg of price t_j. This test uses only one old slot and one exterior leg, never revisits the common receiver. It is a further restriction even when (3) cannot be used because the receiver is in the path.

## 3. Swapping a single lead forces two exterior offset tests

A direct application does not need to find a new Q. Suppose the repeated type has a single genuine outer lead, originally at the bases: alpha=1, beta=0 in Pass 573. Thus A=L+1. On the common-receiver balanced subbank of that pass, delete any selected subfamily of at least two such slots and use their cheapest equal-spectrum core. There are two distinct transport comparisons:
~~~
             base access all 1, receiver connector 0;
             base access all 0, receiver connector 1.
~~~
Both preserve the entire transit menu A. Each original selected base is distinct. Its remaining exterior degree lost one old lead; restoring one lead preserves its old degree, and merging all bases into a single zero-bit hub gives a full hub by the degree count. If the original unique defect is a merged base, it goes away. At the common receiver the old slots each contributed two physical incidences. By the balanced-bank selection, deleting at least two chosen slots leaves exterior degree at least two there. Thus either new receiver placement gives full degree. Both comparisons have order less than G: one replacement core and one relocated unit interface, rather than at least two such independent cores and interfaces. Unintended collisions have the tiny witnesses of §1 and neither comparison needs a fictitious lead.

In particular choose a **pair** from this bank. The actual H obtained by removing these two selected slots is the same in both comparisons. Their fixed exterior x_i-to-x_j menu T must contain prices t_0,t_2 with
~~~
                         t_0=D_0,     t_2+2=D_2,            (5)
~~~
where both D's are powers. These can be different physical paths and different dyadic scales.

No simple x_i-to-x_j exterior path of length two is possible in this pair setting. Indeed L+2 has a dyadic D' by the genuine ordinary core comparison with one extra bivalent spacer vertex (there is strict order room because the two original private cores are present). Then A contains D'-1. A length-two exterior path avoiding y closes the old two-slot cycle of price 2+2(D'-1)=2D'. If the length-two path visits y, its two legs are original unit edges; either old slot at price D'-1 closes a D'-cycle. Both are forbidden. In (5) it follows that T cannot be a singleton: the only positive power t for which t+2 is also a power is t=2, which has just been excluded. This is a true exterior variation condition, not merely the existence of a long path.

Write d=min T and p=max T. More precisely either **T contains two prices differing by two**, or
~~~
                              p+2 >= 2d.                    (6)
~~~
Indeed if p+2<2d, the interval [d,p+2] can contain at most one power of two. Thus D_0=D_2; (5) gives the required difference. This does not imply that the two paths lie on the old bare side. However if in an application that particular exterior menu is known to have no difference-two pair (e.g. a correctly extended local congruence restriction), (6) gives a concrete mandatory large spread. A fixed-price or low-relative-spread exterior connector then cannot be that pair's entire exterior menu.

For the opposite original placement alpha=0,beta=1 the same two tests hold whenever changing to unit access at the bases is degree-safe, for example if every selected base has retained exterior degree at least two. The balanced-bank guarantee alone need not give this at a singleton degree-three zero-interface base: it may have retained only one exterior edge. Do not infer the alternate comparison there without its guard. Similarly an original two-lead type A=L+2 admits both the natural placement (base lead 1, receiver lead 1) and the base-identified, two-edge receiver-spine placement **if** the latter has room for its one new bivalent spacer (no other remaining defect). For example this can apply if the old unique defect is one of the bases merged into a full hub. In a genuine two-lead application the singleton t=2 would not in general be excluded by the preceding one-lead cycle calculation; that conclusion uses A=L+1.

## 4. A stronger finite discriminator for a fixed stopped type

Suppose a small real core Q is found, with h=0 or 1, satisfying both exact shift inclusions
~~~
                   L_Q+h subseteq A,
                   L_Q+h+1 subseteq A.                      (7)
~~~
If the bank's removed volume gives the strict order bound in §1 for even the all-positive access, and every selected base has exterior degree at least two and the receiver keeps the required degree, the comparison is valid for **any assignment** of zero or one access bits. This is a new finite test on the actual stopped-type menu and a possible replacement core, not merely a demand for a raw interval.

There is also a useful consequence of (7) before any fusion. The set L_Q+h+1 contains a power P>=2 by the actual ordinary core comparison. For h=0, add the missing terminal edge if needed (or 1 already in L_Q yields P=2); for h=1 use a fresh bivalent spacer and strict order room. Therefore A contains the consecutive actual prices P-1 and P. Two distinct bases cannot have an exterior path of length one or two:
* If the cost is one, the path avoids y and would close a 2P-cycle using the two old arm prices P-1 and P.
* If the cost is two and avoids y, use P-1 on both old arms. If it visits y, a direct exterior unit edge and the old slot price P-1 give a P-cycle. For P=2 the latter is instead prohibited by simplicity: price one is already the direct x-y edge in the original slot. It cannot also be a distinct H edge.

Hence the unintended tiny collisions in §1 cannot occur for this stronger discriminator. All its comparisons are clean in the indicated degree-safe setting, and (2) uses a genuine dyadic D>=4. For a pair of selected bases, if its two-body removal itself satisfies the order/degree guard, choosing the bit sums 0,1,2 forces each of T,T+1,T+2 to contain a power. If p+2<2d, the same power works in all three: T contains three consecutive prices D-2,D-1,D. In particular an exact or locally congruent fixed-endpoint exterior menu cannot survive this narrow-price branch. The word "narrow" here refers to this pair's actual exterior path extrema, not an original rim separation.

If Q is larger than one stopped slot but bounded for a fixed physical type, a sufficiently large private bank still pays its order cost; it is the whole-bank comparison that matters, not necessarily the pair case. The obstruction for that case can be expressed exactly without demanding any simultaneous path choices.

## 5. A finite implication certificate on the actual exterior

For a bank admitting (7) and the all-assignment degree/order guard, form three labeled pair relations on its actual base set:
~~~
   E_s = { {i,j}: i!=j and T_H(x_i,x_j)+s contains a power },
                                      s=0,1,2.
~~~
Here T_H is computed in the *same fixed exterior with the entire selected bank removed*. It can be an overcollection of the actual directed witness choices, since a witnessing path must also miss the merged zero anchors internally. Completeness of the fusion result suffices: for every assignment of bits to base sites, some pair has a power at its assigned sum. Thus the following 2-CNF formula with variables epsilon_i is **unsatisfiable**:
~~~
  {i,j} in E_0  ->   (epsilon_i OR epsilon_j)
  {i,j} in E_1  ->   (NOT epsilon_i OR epsilon_j)
                     AND (epsilon_i OR NOT epsilon_j)
  {i,j} in E_2  ->   (NOT epsilon_i OR NOT epsilon_j).
~~~
These clauses forbid exactly the bit pairs that would admit the exterior power witness. If there were a satisfying assignment, its valid physical transport graph would have no novel dyadic of the possible family (2), contradicting the strict smaller-order comparison. The constraints are independent of which witnesses are chosen in different hypothetical graphs. This is not a claim of a simultaneous exterior route installation.

One can certify unsatisfiability by saving two directed implication paths from a literal to its negation and back in the usual 2-SAT implication graph (a strongly connected contradictory pair). For k variables, simple paths use at most 2k-1 implications each; every implication originates in a pair relation and can carry the exact exterior path and power that certified that relation. The resulting finite ledger need not use every pair in a big bank. It does **not** mean that all the paths in the ledger are disjoint, nor that a cycle in the implication graph is an actual physical cycle.

A small structural corollary: either some exterior pair belongs to at least two different E_s, or the simple pair graph E_0 union E_1 union E_2 contains a cycle. Indeed if each pair has just a single relation type and the pair graph is a forest, choose each root bit arbitrarily, and assign bits outward. Each one edge type permits some child choice for either parent's bit (type 0 forbids only 00, type 2 forbids only 11, type 1 requires equality). This gives a satisfying assignment. If a doubly labeled pair has actual T with p+2<2d, then the two witnessed powers are identical and one obtains an actual price difference of one or two at that pair (two distinct offsets). Thus under narrow-menu congruence restrictions the implication witness must instead contain a pair-graph cycle. Closing that cycle using strictly disjoint physical supports is a distinct remaining problem.

The available tests from Pass 570–571 can search for finite actual cores satisfying (7) for particular stopped types, or certify their absence through a specified physical comparison catalogue. Even a successful search would still require localization/degree guards and an actual exterior obstruction, not just a numerical menu. A core in a guessed spectrum table is not a physical replacement.

## 6. Controls and status

[check_pass_574.js](check_pass_574.js) contains independent graph and arithmetic tests. In 206 valid synthetic exteriors it checks 1,876 mixed-access choices, including 752 simple comparisons, 434 loops, 690 duplicates, and 17 novel cycle lengths; every novel length or tiny collision was classified. The 34 exteriors rejected for a direct-edge clash are explicit. In 240 other synthetic exteriors, 480 actual core-interface transport comparisons (including 240 two-lead comparisons) yield 314 simple smaller graphs, 134 loops, 32 duplicates and 14 novel lengths, all classified. The original/target core graphs may contain dyadics and are not minimum witnesses. The clause control checks 800 synthetic formulas (400 single-type forests), 39,680 exhaustive assignments, with 291 unsatisfiable formulas; the implication algorithm agrees on every case, all single-type forests satisfiable. [Receipt](check_pass_574.txt).

Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7 (restart 38), Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged at start. The new direct result is genuine exterior path variation across two distinct interface transports of one-lead repeated common-receiver pieces, with exact receiver-path price holes. The mixed transport criterion creates a new, finitely checkable type-specific route to actual geometric switches. It remains to establish enough eligible repeated types, localize exterior tests to controlled sides, or close the implication witness with legitimate physical routes. No unconditional ceiling, counterexample or end-to-end Lean proof.
