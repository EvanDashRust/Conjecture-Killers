# Pass 246 — Gapped price absorption and wide-turn compatible circuits

**New concrete structural expansion.** Pass 245 required each selected turn to have its own interval with upper endpoint at least twice its lower endpoint. That is unnecessary. On the existing 160-template bank, call an augmented turn menu wide merely when its maximum is at least twice its minimum, even with large internal gaps. Every sequence of at least three such menus can be combined to an exact power of two. A finite list of six exceptional pairs is the only obstruction for sequences of length two. After deleting just three specified menu types to cover these exceptions, arbitrary loopless wiring of **21 cubic and 112 higher-degree six-port templates** is ruled out by the local-colour density theorem. (Pass 245: 19 cubic and 100 higher-degree.) With simple quotient wiring, the three deletions are unnecessary, giving 21 and 113. These are real structural exclusions, not a bound on all least counterexamples.

There is also a mixed case with actual triangle tiles: if triangles are an independent set in the connected quotient, selected simple circuits have at most as many triangle turns as wide turns. We give a universal finite test allowing these narrower triangle menus. The certified 3-edge-connected mixed class uses 17 cubic and 78 higher-degree full six-port types with local-class cap two, plus triangle tiles. The remaining requirement is structural supply in the unrestricted least counterexample.

The new binary price orders are from the principal branch, [binary_prices.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/8eb7ea45e8eb540ec0df682a9801b920dd7d4d45/Research/Erdos64/work/astra63/binary_prices.md). We combine that independently checkable arithmetic with [Pass 245's forced compatible simple quotient circuit](Pass-245.md). The second arithmetic tool here is a finite absorbing-interval seed certificate: once an adequate consecutive interval appears in a sum of prices, the remaining gapped menus cannot destroy it. The seed search uses arbitrary multisets of the actual menu types rather than a collection of sample graphs.

## 1. Actual turn menus and a general absorbing interval

For two incidences of a physical module let A contain the cardinalities of all its simple internal paths between those incidences, each **augmented by one** to count the outgoing physical boundary edge. This allows unequal lengths and gaps. In particular when two different incidences occur at one physical vertex a local path may have zero internal length, hence augmented length one. A vertex-simple loopless quotient circuit has exactly one turn in each visited module. Selecting any a_v in that actual turn menu and lifting the local simple paths gives a single simple physical cycle of length sum a_v; all choices are independent because the modules are disjoint and visited only once. A two-edge parallel quotient circuit is also admissible if its physical lift is simple; separate actual port incidences and simplicity of the physical host ensure this for the certified lengths.

For a finite positive integer menu A let l(A)=min A, u(A)=max A, slack s(A)=u(A)-2l(A), and maximum gap be the largest difference between successive prices (zero for a singleton). Call it wide if s(A)>=0, strictly wide if s(A)>0. This says nothing about interior consecutive-length runs.

**Interval absorption lemma.** Suppose every menu to be added has maximum gap at most G. If a partial sumset contains the full integer interval [L,U] with U-L>=G-1 then after adding menu A the sum contains the full interval

    [L+l(A), U+u(A)].

Indeed the translates [L+a,U+a] for successive a in A overlap or are consecutive. The interval width cannot decrease. Its doubling slack U-2L changes by precisely s(A). In particular once the seed interval also satisfies U>=2L, adding any number of wide menus preserves both properties. Every resulting interval with U>=2L and U>=4 contains a power of two at least four. This provides a sufficient interval invariant; it does not require the original sets to contain a wide interval individually.

There is a useful quantitative version. For a partial sumset B, choose a seed interval [L,U], and let

    loss = 2(L-min B) + (max B-U).

After adding all remaining menus (even narrow ones), the resulting guaranteed interval has doubling slack precisely S-loss, where S is the sum of all original per-menu slacks. If S>=loss it contains a dyadic. This formulation preserves the exact physical endpoint costs; it is not an estimate based on density alone.

## 2. Finite universal seed audit of the actual six-stub bank

The [replay](GappedMenus246.js) computes every two-port menu independently by a fresh vertex-simple DFS from the physical graphs of the 160-template bank (26 cubic and 134 higher-degree). Deduplicating the augmented menus gives **180 distinct menus, 158 wide, 150 strictly wide**. Maximum gap across **all 180**, not only wide, is G=8.

For every multiset of the 158 wide menu types, in increasing type order, form the total sumset. Stop expanding a prefix as soon as it contains a full interval [L,U] with U-L>=7 and U>=2L. Such a prefix is an absorbing seed; all further wide extensions are certified by §1. Any unseeded multiset must have all its ordered prefixes unseeded. This is a complete hereditary search, not a search over randomly sampled sequences. Here are the numbers of unseeded sorted multisets:

| number of wide menus | unseeded multisets |
|---:|---:|
| 1 | 101 |
| 2 | 282 |
| 3 | 66 |
| 4 | 7 |
| 5 | 1 |
| 6 | 0 |

Thus **any six** wide menus already contain an absorbing seed, and any larger collection does as well. Every residual unseeded multiset of length two through five is checked for a power directly. At lengths three, four, and five there are **zero exceptions**; at length two precisely the following six unordered pairs have no dyadic:
* [2,5,6,7] and [4,5,7,8];
* [5,6,7,8,9,10] and [4,5,12,13,14,15,16];
* [5,6,7,8,9,10] and [4,5,12,13,14,15];
* [5,6,7,8,9,10] and [4,5,13,14,15,16];
* [2,5,6] and [4,5,7,8,9];
* [2,5,6] and [4,5,7,8].

These lists already count physical boundary edges. In particular any sequence of at least three actual wide turn menus in this bank supplies an exact dyadic. For two-turn cycles, simply rule out these six pairs or check the actual pair.

Across 22,968 first-seed prefixes, the greatest minimum loss is 36. The extreme prefix is five copies of [4,5,13,14,15,16]; its minimum/maximum prices are 20/80, its seed is [38,80] with loss 36. Therefore an additional sufficient test for a larger collection of actual menus from this bank, possibly including narrow turns, is: at least six wide choices, and combined raw slack S>=36. Pick a six-wide submultiset, take the first seed (at most 36 loss) and absorb the other menus with G=8. This handles weighted tradeoffs on an already known compatible circuit; it is not itself a theorem that one can force a favourable weighted circuit in every quotient.

### Binary order cross-check, using the principal branch's arithmetic

For A define H(A) as the possible orders at z=1 of nonzero binary polynomials supported on A. The principal recurrence splits A by parity and takes double the union and odd double of the intersection of the two halved index sets. Multiplication adds available orders. Its test on a total enclosing interval [L,U] uses, for each power D therein, the maximum m<=U-L with D-L a submask of m and the D bit absent from m. Attaining that m from the sum of individual orders forces D or 2D. See the principal proof for the coefficient and forbidden-index arguments.

We independently recompute H for **all 180** menus by both the parity recurrence and direct binary elimination on the coefficient rows of (1+z)^a. For every residual short unseeded sequence we compute the sum of integer order sets (no joint polynomial cancellation inference is needed), evaluate the forbidden indices and compare to the exact reachable prices. Any positive binary test is required to correspond to a real power. For the 356 unseeded residual sequences of length two through five, binary orders certify 159 of the 350 true hits (191 true hits need direct enumeration), with no false positives; the remaining six are the exact pair exceptions. In the mixed triangle residuals eligible for t<=k, 242 of 248 tested prices hit a power, and 158 of these hits are also certified by binary orders; the six misses are the exceptions below. This confirms the methods are complementary: the algebra detects many gapped sums while absorbing seeds give the unbounded closure and the exact finite short test catches anything the sufficient algebraic criterion misses.

## 3. Widened local-colour theorem on actual circuits

Apply the local colour class / perfect matching machinery of [Pass 245](Pass-245.md) to the graph of **wide** two-port menus, rather than the graph of individually consecutive-interval turns. Group incidences into the connected components of the graph of non-wide turns. Every cross-class turn has an actual wide menu. If a compatible vertex-simple quotient cycle has at least three modules, Section 2 gives a dyadic, with physical path choices as in Section 1. For a simple quotient all cycles have at least three modules, so no further restriction is needed.

For arbitrary loopless multigraph wiring delete the three menu types

    [2,5,6,7],   [5,6,7,8,9,10],   [2,5,6]

from the wide family, treating these as bad as well. Each of the six exceptional pairs meets a deleted menu; the permitted family of 155 types therefore makes **every** simple compatible quotient circuit (including two-edge circuits) dyadic-bearing. This is a minimal-size cover of the exceptional-pair graph; no known physical configuration is excluded by the arithmetic.

The Pass 245 density lemma is independent of price arithmetic: if every module interface has local groups of size at most c and quotient |E|>=c|V| then there exists a vertex-simple cross-group circuit under arbitrary wiring, as proved by the local-colour unique-perfect-matching split and induction. On a full six-port quotient c=3 suffices because |E|=3|V|; on a retained four-regular carrier c=2 suffices. Under 2-vertex-connectivity, any module with at least two nonempty groups is allowed, by the same matching-bridge argument of Pass 245.

Across the actual bank, using all 158 wide menus, 21 of the 26 cubic six-stub fragments and 113 of the 134 higher-degree fragments have groups of size at most three. After deleting the three exceptional menu types, 21 cubic and 112 higher-degree fragments still qualify. These can be freely mixed as full six-port modules under arbitrary actual loopless wiring, regardless of size and connectivity. **21 instead of 19 cubic, and 112 instead of 100 higher-degree** is a genuine strengthened structural exclusion. The new cubic types are 28382 and 36123. The receipt lists every group assignment explicitly. The larger all-wide family also has group-size cap two on 318 of 390 cubic quartet subsets and 1,660 of 2,010 higher-degree quartet subsets (when used on an actual four-regular carrier with compatible two-edge circuit arithmetic). As before the theorem does not supply such a carrier in any arbitrary graph with these subsets.

## 4. Triangle tiles that individually have narrow price ratio

A triangle with three different corner ports has augmented menu {2,3} on every pair, with slack -1. Suppose in a physical module partition the triangle modules form an independent set of the quotient. Then any compatible simple quotient cycle has t triangle visits and k other visits with t<=k. Give each triangle three singleton local classes (all its turns permitted conditionally). For the other turns use **strictly wide** bank menus, each having integer slack at least one. The raw total slack is therefore nonnegative, even though triangles have negative slack.

When t>=7 the sum of the t triangle menus is [2t,3t] of width t>=7. It absorbs every other menu of gap at most 8, and the combined interval has slack sum_{other turns} s(A)-t >= k-t >=0. This forces a dyadic. For 1<=t<=6 start with the full triangle sum [2t,3t] and perform the identical hereditary absorbing-seed search over the **150** strictly wide bank types. At any nonnegative-slack prefix whose circuit length could qualify (k>=t), check the actual sumset for a power if no seed has yet appeared. Every longer extension after a seed is safe because it adds only positive-slack menus. The exact counts of unseeded prefixes by k are:

| t | counts by k=1,2,... until closure | eligible dyadic-free exceptions |
|---:|---|---:|
| 1 | 68,88,11,1,0 | 6 |
| 2 | 48,79,1,0 | 0 |
| 3 | 45,88,0 | 0 |
| 4 | 41,106,120,0 | 0 |
| 5 | 40,185,372,330,0 | 0 |
| 6 | 42,320,884,1170,792,0 | 0 |

The six exceptions have t=1, k=1 or2. Along with the single raw two-wide exception involving two strictly wide menus (the fifth pair in §2), they are all removed by excluding the following six actual menu types from the strict family:

    [3,4,8,9,11,12],
    [2,5,6],
    [4,5,11,12,13,14],
    [4,5,12,13,14,15,16],
    [4,5,12,13,14,15],
    [4,5,13,14,15,16].

The receipt gives the six short exceptions and true attainable totals, so this cover is auditable. With these exclusions every compatible simple quotient circuit with t<=k, including t=0 and the two-edge case, gives a dyadic. The local colour criterion now uses the triangle singleton classes and, on other modules, connected components of pairs that fail the permitted strict-wide test. If the quotient is 3-edge-connected and every such class has size at most two, the local-colour matching gadget has no matching bridge; it forces a compatible simple cycle. This yields a mixed structural exclusion even though a triangle by itself fails the individually-wide criterion. In the bank, **17 cubic and 78 higher-degree full six-port templates** meet this stricter local cap two, with other counts supplied in the receipt. They can be mixed with independently placed triangle tiles under the stated quotient connectivity. For 2-vertex-connected quotients one only needs at least two nonempty groups at each nontriangle module (22 cubic and 121 higher-degree templates using this exclusion choice). Triangle independence is essential to the stated t<=k guarantee; no claim is made for arbitrary adjacent triangle clusters. Section 2's weighted slack/loss test is an alternative for an actual circuit with known t and more complicated turns.

This ties a previously hard mixed-triangle case to the new arithmetic without requiring uniform-length subdivision. It does not establish an unconditional partition into these tiles.

## 5. Replay and remaining problem

[Replay source](GappedMenus246.js) is self-contained and independently computes actual simple two-port menus of the full bank. It includes the complete hereditary seed search, the principal binary index cross-check on all menus and residual multisets, the certified grouping classifications, and physical examples with gapped paths. For every physical fixture the compatible-circuit construction uses the local-colour perfect-matching gadget with an independent direct quotient-cycle search; exact reachable total lengths are computed by dynamic programming on the actual path menus, each selected path is found by DFS, and every consecutive physical edge and vertex distinctness is verified. Ninety general physical fixtures plus the explicit five-module ring, 91 in total, pass. Thirty each use cubic cut-lobe quotients, mixed six-port wide quotients, and 3-edge-connected-style independently placed triangle / strict-wide six-pole fixtures (the matching criterion is verified directly for the generated quotient). The ring of five copies of the gapped turn from 35062 uses augmented prices (4,4,4,4,16), thus a single physical 32-cycle although each turn individually fails the previous wide-interval rule. [Receipt](GappedMenus246Results.json).

These results rule out unbounded families of module assemblies and substantially broaden the exact arithmetic permitted on their circuits. They are not a way of silently treating all turns as wide. The remaining main gap is an actual structural supply theorem: a partition or retained carrier with enough wide (or compensated narrow) turns in any unrestricted least witness. No unrestricted proof, counterexample or Lean certification is claimed.
