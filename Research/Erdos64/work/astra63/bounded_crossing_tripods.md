# Short true crossings with a unit arm at the first logical site

30 December 2026 UTC. A finite rank argument followed by the [two-rail tail bound](two_rail_tails.md). This revisits [the short-crossing reduction](short_crossing_reduction.md) at bounded degree with **fixed** price bounds. All constants of the pricing results are unevaluated. No universal bound on M follows here.

## 1. A rank bound without a coloring loss

Let A be any set of at least three sites in a simple 3-connected graph F. Take k vertex-disjoint paths
\[
                R_i=t_i\,x_i\,\ldots\,u_i
\]
between sites of A with open interiors nonempty and off A. Suppose each has at most b edges. The following alternatives will be useful.

1. Suppose r is the maximum number of centers \(x_i\) for which one can link three sites each from \(N_F[x_i]\) to A, simultaneously disjoint on the whole family, using distinct starts and targets, including trivial paths. There are at least
\[
                           r/(2b+5)                            \tag{1}
\]
pairwise vertex-disjoint **tripods** centered at original \(x_i\), with first arm the actual edge \(x_i t_i\), second arm to the original \(u_i\) and third arm to a different A site. They meet A exactly at the three feet. Arms other than the first need not follow the old path. A single specified edge outside these first edges can be forbidden at a cost of one tripod.
2. Some set S of size at most \(15r\) satisfies
\[
                         k\le16r+|\partial_F S| .              \tag{2}
\]
In particular if the degree bound is \(\Delta\), at least \(k/((16+15\Delta)(2b+5))\) tripods are guaranteed before the one-edge loss. Neither (1) nor (2) requires a degree bound.

Take the r triples, trimming all links at first hits on A. Thin them so the entire old path of each retained index misses all retained links of other indices. Indeed draw an arrow for each conflict caused by an old path. Its outdegree is at most \(b+1\), since links are disjoint. Every induced subgraph has a vertex of undirected degree at most \(2b+2\), so greedy coloring gives at least the amount in (1).

At each surviving index start three arms at \(x_i\). If one link already passes through the center, trim it there. Prepend the incidence to each of the other starts. The arms avoid each other except at the center. Use \(x_i t_i\) for the first, replacing the arm to \(t_i\) if present or one arbitrary arm if absent. To force \(u_i\) follow the old tail from \(u_i\) back to the first hit on the other two arms. Replace the part beyond that hit on the indicated arm by this approach. If the hit is at the center itself use the old tail for one arm. The unused arm cannot end at \(u_i\) since then \(u_i\) would already have been a hit. The earlier thinning protects these simultaneous changes. Disjointness proves the one-edge assertion.

For (2) apply the [three-start cut](three_start_cut.md#statement) to this r-family. The resulting S reduces every unchosen closed neighborhood to rank at most two toward \(A-S\) in \(F-S\). Set aside the r chosen indices and every old path touching S, at most \(16r\) indices together.

For each remaining i, choose a separator of size at most two in \(F-S\) between \(N_F[x_i]-S\) and \(A-S\), allowing terminal deletions. It has to include \(t_i\) because of the trivial link. It has to include a vertex \(y_i\) strictly after \(x_i\) on \(R_i\) because the next site (possibly \(u_i\)) can link to \(u_i\) along the remaining tail. These account for the entire separator. In particular \(x_i\) survives.

Let \(D_i\) be the component of \(x_i\) in \(F-(S\cup\{t_i,y_i\})\). It misses A. No \(D_i\) meets any other \(R_j\) under consideration. A hit would reach a surviving foot along \(R_j\), avoiding \(t_i,y_i,S\). It follows also that all \(D_i\) are disjoint, since an intersection would join \(x_j\) to \(D_i\) inside \(D_j\) without touching the two deleted sites of \(R_i\). Each \(D_i\) touches S by 3-connectivity. Indeed there is a site of A outside \(\{t_i,y_i\}\), and this site is not in \(D_i\). Thus each accounts for a distinct member of \(\partial_F S\), proving (2).

## 2. Application at the scale of M

Consider the [actual proper or enclosed setting](two_rail_tails.md#1-statement) of (2) there with a bound \(\Delta\) on the opening's logical degree. On a simple logical circuit C of length at least \(cM\), with \(c>0\) fixed, one of the following occurs for every sufficiently large M. The constants can depend on \(\Delta,c\).

* There are \(\Omega(M)\) disjoint crossing paths between two fixed separated arcs of C. Each is a unit edge or has an actual unit increment available. Every maximum on these paths is bounded by an absolute constant at fixed \(\Delta,c\).
* There are \(\Omega(M)\) vertex-disjoint bare tripods with three different C feet each, all other sites off C, and with one arm a **single edge**. Its foot and a second foot are on two fixed separated arcs of C. All arms have bounded length.

Separation here means a distance of at least \(\epsilon M\) in the shorter cyclic metric for some \(\epsilon>0\). For the second alternative the third foot might lie near one of the other two.

Start with [the macroscopic application](two_rail_tails.md#4-consequences-at-a-long-circuit). If a positive fraction has nonbare support or is direct we are done by the unit pair on every nonbare edge. Otherwise apply §1 with \(A=V(C)\) to a positive fraction of bounded bare paths in the full skeleton, forbidding the marker in the conclusion. We obtain linearly many tripods with the two original, separated feet \(t_i,u_i\) and one further foot \(v_i\), with no length control yet on their other two arms. The first arm, incident with \(t_i\), is the original single bare unit.

Partition C into a fixed bounded number of disjoint vertex intervals of lengths below \(\epsilon M/10\), using the separation of t,u. For each tripod take the two pair paths t to u, and v to whichever of t,u is farther from v on C. Both pairs have span at least \(\epsilon M/2\) by the triangle inequality. Fix a positive fraction with the same interval choices and identities of these two pairs. Within **each** test the indicated paths are disjoint between records. Use (2) of [the tail bound](two_rail_tails.md#1-statement) on each, discarding fewer than one quarter of this fraction for each test at a sufficiently large constant cutoff. The tests need not be used together on a circuit. Their union covers each tripod, so every true maximum on the retained arms is bounded. If one of the two routes has a nonbare slot we can use it as the adjustable crossing, with positive density if that case occurs at positive density. Otherwise the whole tripod is bare. This proves the alternatives.

## 3. A bounded cycle bank in the first case

In the unit or adjustable alternative there are \(\Omega(M)\) vertex-disjoint **physical** cycles of bounded length, each using two of the macroscopic crossings and short rail portions. This strengthens the order and length scales of the [Vivian 538 addendum](https://github.com/EvanDashRust/Conjecture-Killers/blob/f207bcf9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-538-addendum.md) for this type.

Take a subfamily of just one of the two types at positive density. Cut the two rail arcs into bins of at most B physical sites at full true maxima, leaving out crossing slots between bins and retaining all constituents that lie within a bin. There are \(O(1+M/B)\) bins by clipping and greedy subdivision. Choose B larger than all crossing prices, then sufficiently large depending on the density. Use the [unit-edge bound](unit_path_saving.md) or [adjustable projection](adjustable_projection.md) on the simple graph of occupied pairs, taking a single crossing per pair. The number of pairs is
\[
                  O\big((1+M/B) B^{.999}\big)
\]
in either case. For large fixed B this is less than half the crossing count, for all sufficiently large M. Therefore \(\Omega(M)\) crossings occur on pairs used at least twice. Greedy selection gives \(\Omega(M/B)\) disjoint such bin pairs, since each bin can have at most B crossing tips. On each pair lift two crossings together with the two intervening bin intervals. These are the required simple cycles. The same witnesses work with any simultaneous prices in the chosen slots.

## 4. Bounded cycles in the tripod case

Here too there are \(\Omega(M)\) disjoint physical cycles of bounded length. They can lie near just one of the two original arcs. Cut **all of C** into disjoint bins as above, first respecting the fixed intervals in §2. Realize the retained portions at their true maxima. Name the three physical arm lengths \(1,a,b\), so the pair prices have the signed identity
\[
                         (1+a)+(1+b)-(a+b)=2 .
\]
If a positive proportion already have two feet in one bin, the indicated two-arm route and the intervening bin portion form a simple cycle. Selecting one per such bin costs at most a factor B. Otherwise take the subfamily with three distinct bins, still of positive density.

Discard temporarily all records containing any repeated pair of bins, that is, a pair also present in another record. The remaining triples have pair multiplicity one and private open supports. The [signed tripod projection](SignedTripodSaving.md#statement) at \(h=1\), with B chosen large enough for its logarithmic condition, gives \(O((1+M/B)B^{.999})\) remaining records. Thus there were linearly many with a repeated pair. For each such pair we can use two of its tripod passages to close a cycle on the two bins, exactly as in §3. To keep the partners intact, fix one pair and one different witnessing record per counted triple in advance, then take a disjoint subfamily of these **two-record systems**. Each system meets at most six bins, each bin appears on at most B records, and each record can be selected by at most \(3B\) other records. Greedy selection loses only a bounded factor. The remaining systems meet pairwise disjoint bins and have distinct open supports. This proves the asserted number and privacy of actual cycles.

These are lower bounds on a packing inside the physical derivation, with specific paths still available individually from the packed supports. No upper bound on such a packing follows here, and no price on an unused arm is asserted to occur on the same simple cycle. See [finite checks](check_two_rail_tails.py) with [receipt](check_two_rail_tails.txt).
