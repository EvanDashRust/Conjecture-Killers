# Pass 440 — Finite exact physical cells: price or order growth without V

29 December 2026 UTC. **Written finite transfer of the exact-line method to bounded physical spans.** This strengthens [Pass 439](Pass-439.md) by producing a bank of private power arms in the *exact* local case rather than assuming it. It uses Mabel's [no-raw exact line](https://github.com/EvanDashRust/Conjecture-Killers/blob/5ccb6eed337fda9f8b7d200f1025fea82aa069ef/Research/Erdos64/work/astra63/no_raw_exact_line.md), [constant-turn decomposition and count](https://github.com/EvanDashRust/Conjecture-Killers/blob/44390383505d43ded5b9eb6fd3ead2596723d9f1/Research/Erdos64/work/astra63/exact_line.md#parallel-parts-and-the-unused-branch), and [terminal omission with a degree deficit](https://github.com/EvanDashRust/Conjecture-Killers/blob/5ccb6eed337fda9f8b7d200f1025fea82aa069ef/Research/Erdos64/work/astra63/terminal_omission.md#proof-along-one-fixed-end-longest-path). No raw interval hypothesis, size moment for arbitrary decorations, or stationarity is needed in this restricted finite configuration. The cutoff on exact bare spans matters.

## 1. Setting and decomposition into exact cells

Let G be the one-defect order minimum if it exists, C a longest **physical** cycle of m unit edges, and H a set of h actual labels including the original defect if present. Take \(h\ge1\). Cut C at H into linear intervals, making one arbitrary opening if H misses C. Consider the following particular case after a cut:

**Exact bounded return hypothesis.** Every proper path in \(G-H\) between two distinct surviving rim sites, with open interior off the rim and not using a rim edge, lies between two sites of the same linear interval. Its length equals the distance of its endpoints along that interval, and that distance is at most B. All paths and supports discussed here are actual unit-edge physical paths. The hypothesis can also be stated with designated consecutive bins, provided every such proper path stays within some bin of at most B edges. Require \(m>h+B+2\), ensuring every local comparison below omits actual nonlabel rim sites.

Every off-rim component of \(G-(C\cup H)\) meeting at least two retained rim sites has exactly two such contacts: three contacts yield a tripod with those contacts as leaves and other sites off the rim. Its two longer/shorter rail differences add exactly at the ordered middle contact, while the two tree path lengths via that middle leaf have sum strictly greater than the third tree distance. Exactness is contradicted. The terminal core of each two-contact component consists of its two contacts and all vertices on proper passages between them. As for the ordinary terminal core, any remainder in the component attaches to this core at one joint. The remainder has a contact with H in the original graph by 2-connectivity.

The two-contact closed spans cannot strictly interlace. For spans \(a<b<c<d\) of two different components, substitute the ear from a to c, the reversed rail segment c to b, and the ear from b to d for the arc a to d. The ears have private interiors, and this single replacement gains \(2(c-b)>0\) physical edges on C. Equal or nested spans and contact sharing at an endpoint are still permitted.

Use the distinct maximal closed spans. Their open rail intervals are disjoint; they can share successive endpoints, with duplicate identical spans kept as one. For a maximal span \([x,y]\) of length \(d\le B\), its **bare cell** W is the rail interval and all passage cores and contact edges of two-contact components whose spans lie in it. Every simple x-to-y path in W has length exactly d: a longer path could replace the arc of C, while any such path decomposes into rail steps and proper ears of lengths equal to the corresponding absolute index differences, so cannot have length less than d. W is 2-connected: the original arc and one spanning ear give a cycle, and all additional proper ears with endpoints on this rail interval extend the 2-connected union. Every edge of the passage core lies on some proper terminal passage. There can be no spanning ear of length one (duplicate) or two (square). Thus each cell has \(d\ge3\). At internal sites of W, every original core incidence of \(G-H\) is present: otherwise a component would have a strictly interlacing span or a span strictly containing the maximal one. All other original incidences go to H or to components attached to a single core joint. The latter are entirely retained as private physical decorations when required. Each such component reaches H by 2-connectivity of G, since it otherwise hangs behind one site in G. All such groups are disjoint off their bases and labels.

For each cell fold all its **internal-site** decorations, including direct H edges, to a common new label z, without the two outer-end decorations. A duplicate or new dyadic gives a genuine power opening between distinct old labels (a same-label cycle was old). Maximal spans on each linear interval can share only consecutive endpoints and hence can be two-colored to ensure disjoint folds including their endpoints. Within each such class the fixed-power projection argument of Pass 437 bounds failed cells by \((2h-3)\) per possible power (zero h=1). Since the host is 2-connected with circumference m, actual simple physical paths have length at most \(m^2\) by the vine bound. Put \(J=1+\lceil\log_2(2m^2)\rceil\). There are \(O(hJ)\) failed cells, independently of their orders or degrees. Each costs at most B+1 rail sites. Also fold the complete one-joint decorations at rim sites not belonging to any maximal closed span; their failures cost \(O(hJ)\) by the same projection, since their supports and bases are private. Successful outside sites with an original nonrim incidence have a power access by the ordinary terminal identification comparison (unit/common neighbor use one/two). Their entire complete decorations are full off their two terminals. No two such terminals can have degree above two in their dyadic-free folded graph below N: prune the other if it is a leaf, and otherwise there is already at most one bivalent. At every outside site outside H there is such an incidence because its physical degree in G is at least three.

## 2. Binary exact cells and their physical arm supply

Consider one successful cell. Use the fixed-length series/parallel decomposition of Mabel's exact-line proof, recalling its essential steps. In a 2-connected exact two-terminal subpart, two internally disjoint terminal paths have equal length at least three. A connection between their interiors avoiding the poles gives two crossed paths with total length strictly exceeding twice the common length, impossible. Thus the interiors of distinct branches are disconnected after deletion of the poles. Every component between those poles is a serial block-and-bridge chain, and every nonbridge block in it is again exact between its two contacts. Recurse. All interiors of the recursive pieces preserve their bare W incidences except at the two poles.

Every branch of a parallel part contains at least two bare bivalent interior sites along any chosen route, by induction on the decomposition: a pure path has length at least three, and a serial branch with a nonbridge block has those sites inside that block. They remain bivalent in the bare W away from its outer endpoints. Therefore every parallel part, keeping all its internal-site decorations to z, has degree at least four at z (two branches, at least two marked interior sites each), min degree at least three at every nonpole, and pole degrees at least two. It is a dyadic-free subgraph of the successful folded cell. If either pole were of degree at least three, it would be a smaller one-defect graph. Both poles have degree exactly two; there are two branches with one incidence at each pole of each branch. This comparison counts the complete private decorations, not the chosen price paths.

Two consequences, both uniform in the orders of the decorations:

**Bare size.** A terminal route of length d has at most d successive binary parallel decisions. Its traversed parallel parts have distinct left poles on that route, because every nested branch starts with a single ordinary bridge before another parallel decision at a different site. Every choice has two branches, and the terminal routes cover all vertices. There are at most \(2^d\) routes and
\[
                          |W|\le (d+1)2^d \le S_B:=(B+1)2^B .
\tag{1}
\]
This is a bound on bare W only, not on any attached private decoration.

**Service count.** Use the original rail segment as route through W. Select a power arm at each of its V bare bivalent interior sites from its own complete decoration. For every one of its R parallel decisions, also select an arm at its left pole by using the unused branch and **not** its far pole. In the unused branch, include all internal-site decorations, omit the far pole, and keep the left pole. The left pole has degree one, z degree at least two, and the old neighbor of the omitted far pole is the only possible further deficient site, losing exactly one edge. A common neighbor of the left pole and z gives length two. Otherwise identify those two sites; the merger has degree at least three and all remaining vertices have degree at least two with at most one bivalent. The forced new dyadic opens to a power arm. Its unmerged realization ends at an actual label and meets the entire rail only at its start. The open unused branches of different traversed parts, including their decorations, are private. Their left poles differ, and no decoration at a selected bivalent rail site is reused.

The serial decomposition gives \(V\ge2,\ d-1\le V+2R-2\): every nonbivalent interior route site is a pole of a proper traversed parallel decision. Hence
\[
                             2(V+R)\ge d+3.                    \tag{2}
\]
The selected powers reside at distinct sites of the half-open interval \([x,y)\) of d sites. In particular none uses the right outer endpoint of W. Across neighboring cells the supports of all selected arms are private away from their actual H labels, including distinct bases. The comparison at z gives one genuine route per chosen price, with no need to identify old labels in a real cycle.

## 3. A quantitative service excess and two-image cutoff

Outside all maximal closed spans, use the unit or power access supplied by each successful complete one-joint group. Count the service on all surviving linear rail intervals of C. In a successful cell its closed span has d+1 sites; by (2), double service exceeds even this closed-span size by at least two. Counting overlaps of adjacent endpoints against us only weakens the inequality. Outside cells each successful site has one arm, contributing one excess. The bad cells and failed outside groups cost \(O((B+1)hJ)\) sites, plus the h labels themselves. A closed span covers at most B+1 sites. It follows that the total number s of private selected power arms satisfies
\[
             2s\ \ge\ m+\frac{m}{B+1}-O((B+1)hJ).
\tag{3}
\]
In particular we have a **quantitative** excess over one-half service, even if all the parallel decisions nest deeply and just one minimal span occurs in a cell. This avoids relying on the frequency at which minimal spans occur in an infinite law.

For a power cutoff K, retain selected powers at most K. Use Pass 439's two images \(i+p_i,\ i-p_i+4K\) in each linear rail interval. Any collision gives a power opening of length at most 4K, on a span of at most 4K. A maximal disjoint family across all rail intervals projects on H and has size \(O(h\log(2K))\), zero for h=1. Removing its padded spans costs \(O(Kh\log(2K))\) starts. Image capacity of at most h+1 intervals gives, for the number of retained small powers,
\[
                         s_{\le K}\le m/2+O(K(h+1)+Kh\log(2K)).
\tag{4}
\]
No assumption is made on the arm prices that were cut out. From (3) and (4), if
\[
                    B^2 hJ=o(m),\qquad B K(h+1)\log(2K)=o(m),
\tag{5}
\]
then \(\Omega(m/(B+1))\) selected arms have power exceeding K. For bounded fixed B and a fixed small label set this already forces divergent routes instead of requiring tightness of the decorations.

## 4. The expensive spare arms force genuine internal cycles

The large arms include those taken from unused parallel branches, so we cannot simply pretend each is an ordinary two-terminal piece with no further defect. We instead extend the terminal-omission argument using its connected-graph version with a deficit count.

A selected complete decoration is already a terminal-omission input. For a spare arm, keep its whole unused branch and the private internal-site decorations; omit the far pole exactly as in Section 2. This folded graph has at most one low site apart from the base and apex (the old far-pole neighbor). By (1), at most \(S_B\) bare internal sites contribute decorations, each with at most two incidences to z. The latter bound follows by comparing the individual complete folded group below N and pruning a possible leaf at its opposite terminal. Thus after prescribing the actual final label, fixing the first and last edge of a longest transit with that exit and deleting both terminal sites, the remaining component has at most \(2S_B+3\) sites of degree below three. Every other incidence is retained. It is a genuine subgraph of G, not a graph with a fictitious apex. The prescribed transit's remaining price is the true maximum between the selected inner ends, since any substitution keeps the two fixed edges and the same actual exit.

Use the auxiliary estimate (2) of terminal_omission.md on this connected component if its internal circumference is below g. The original full route menu then offers an interval, for the same real label, of signed cost at most
\[
                   C(g\log(2g)+2S_B+3)-c\,p+O(1),
\tag{6}
\]
where p is the prescribed-exit maximum, at least the selected power. Complete decorations have a smaller constant deficit. Choose \(K\gg S_B+1\) (with the absolute constants of this estimate) and \(g=\lfloor c'K/\log(2K)\rfloor\) with sufficiently small absolute \(c'>0\), \(g\ge4\). If the inner circumference is below g, (6) is at most \(-cK/2\) after reducing c by a fixed factor. Pair the arms of this short-interior type within disjoint linear bins of length at most \(cK/4\) on the actual rails. Every pair produces a genuine power opening (or forbidden cycle) by adding the two actual signed intervals and its rail segment. Thus by the same proof as Pass 439 Section 4, at most
\[
                             O(m/K+h+hJ)
\tag{7}
\]
such expensive arms have short internal circumference. The private interiors of the remaining arms each contain an actual cycle of length at least g, avoiding the whole rim and all labels. In particular these cycles are pairwise disjoint; unused branches belonging to different decisions or cells were never counted twice.

Under (5), \(K/(S_B+1)\to\infty\), \(K/(B+1)\to\infty\), we have \(O(m/K+h+hJ)=o(m/(B+1))\). Hence the exact bounded return case forces
\[
            \Omega\bigl(m/(B+1)\bigr)\ \text{disjoint internal cycles of
            length at least } c'K/\log(2K),
\tag{8}
\]
and consequently \(|G|\ge m+\Omega(mK/((B+1)\log(2K)))\). For example take \(h\le m^{1-\epsilon}\) with fixed \(\epsilon>0\), \(B\le(\epsilon/20)\log_2 m\), and a power \(K\) comparable to \(m^{\epsilon/3}\); the conditions hold for sufficiently large m. The excess order is polynomial relative to m up to logarithmic factors.

This is a direct physical **exact-case dichotomy** rather than a finite-order ceiling. It complements the previously verified sparse-cut case (no inter-base returns at all), and replaces the need to prove that every arm price is tight in the exact stationary law. It still assumes bounded exact contact spans on all the tested rails. In a maximal family of primary rims one can apply the same cell proof on each rim with exact returns confined to its own intervals; the image capacity then has \(q+h\) intervals, and the additional error \(O(qK)\) must be \(o(m/(B+1))\). Internal cycle additions can be charged to the smaller cutoff \(g\) in the disjoint packing objective of Pass 439. In an unrestricted host there may instead be nonexact or inter-bin return components; generating the requisite independent bounded changes or a successful growth schedule remains open.

## 5. Bounded-return dichotomy: many independent shortenings or exact cells

The exactness hypothesis in Section 1 can be isolated by an explicit finite interval cut. Suppose initially just the bounded-return hypothesis holds: in \(G-H\) every proper return off C between two retained rim sites stays in one linear rail interval and the endpoints have positional distance at most B. Do not assume its length equals that distance. Regard each component of \(G-(C\cup H)\) with at least two retained contacts as one resource; also regard each nonrim chord between retained sites as a resource with empty interior. Its closed contact span is the interval between its extreme contacts. Its length in rail edges is at most B. Because C is longest, every proper ear through it has travel price at most the corresponding positional distance (close to the complementary rim arc). Call a resource nonexact if some such passage is strictly shorter. In particular every component with at least three contacts is nonexact by the tripod calculation of Section 1.

Take a maximal family of nonexact resources with disjoint **closed contact spans**. Let k be its size. Each has one genuine shortening witness, with distinct endpoints in its span and two alternatives: its real proper ear and the original rim arc. These alternatives differ by an integer in \([1,B]\). The selected closed spans are disjoint and the off-rim interiors belong to distinct original components (or chords), so all k changes are independent. Substituting any combination into C gives one genuine simple cycle. Along an opened rail the changes are likewise usable simultaneously. Nothing about their signs beyond shortening the original arc, or common difference gcd, is needed.

Every other nonexact resource has a closed span intersecting a selected one. Add to H all actual rim sites in the selected spans enlarged by B in both directions within their rails. Call the new set H'. It has size
\[
                              h'\le h+(3B+1)k .
\tag{9}
\]
Every contact of **every** nonexact resource has now been deleted as a rail site. The nonexact resources themselves are not claimed to disappear as vertices; they simply cannot supply a return between two surviving contacts. Each new gap lying strictly inside an old rail has more than B sites, so no old resource can have surviving contacts on both sides of that gap. Gaps touching old rail ends need no such test. Removing rail sites into H' rather than concatenating the absent pieces is essential. Thus every remaining return between surviving sites of a new rail is exact and spans at most B. No new return can use a deleted site, and no new component can be made by traversing H'. The old graph and its functions of full degrees are unchanged; the additional sites are just counted as labels in the folds.

We may now apply Sections 1–4 with H'. In particular whenever \((h+(3B+1)k)\) satisfies (5) at the chosen K, all the exact-cell conclusions hold. If it does not, (9) explicitly identifies the additional class of **independent bounded changes** that must be investigated; no per-vertex count of an unbounded-degree hub is being silently treated as a disjoint change. For example in a growing regime with \(K\gg S_B\) and the initial h within the error budgets, if
\[
                k=o\left(\frac{m}{B^3J+B^2 K\log(2K)}\right),
\]
then the exact-case growth conclusion (8) follows after this one enlarged label cut. Otherwise, on a subsequence of failure of this smallness condition, there is a bank at least of the displayed order of independent real shortenings with local costs at most B. This bank is suitable for the variable-step, rather than common-step, test of Pass 439 once compatible power-arm marks are available at positive enough density between its changes. Those marks are a further requirement, not implied merely by many shortenings.

This connects the two physical routes in a single bounded-bin reduction. The earlier unconditional physical tile inequality supplies many **edge-disjoint nonlocal** crossings at some scales, not the initial bounded-return hypothesis here. Controlling vertex cuts or constructing usable ordered witnesses directly from those crossings remains necessary.

## 6. Starting from an arbitrary physical longest cycle

One can express the initial bounded-return hypothesis as a quantitative nonlocal path/cut alternative, without guessing a cut or supposing bounded-degree H. Partition the m physical rim sites into consecutive bins of at most B sites (B at least three). In the graph with its C edges removed, give rim sites distinct bin colors; a proper rim path is nonzero if its tips have different colors. Let p be the maximum number of vertex-disjoint such paths, including tips. The vertex version of the [nonzero path theorem](https://www.math.uwaterloo.ca/~jfgeelen/Publications/paths.pdf#page=2), used already in [the logical circuit cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/44390383505d43ded5b9eb6fd3ead2596723d9f1/Research/Erdos64/work/astra63/circuit_tile_cut.md#unconditional-simultaneous-edge-routing), gives at most 2p sites hitting every nonzero proper path. Assign vertex potentials equal to bin integers at rim sites and zero elsewhere and use oriented differences as edge labels. Telescoping gives the stated nonzero condition. If a tested path visits intermediate terminals, trim at consecutive different-colored terminal hits; its surviving subpath is a proper crossing. This application is on the physical vertices, not in the edge incidence graph that yields the larger edge-disjoint packing.

Take these cut sites plus the original defect if any and one arbitrary rim site to open the cyclic order. When one of them is on the rim, put its entire bin in the new label set H. This ensures no unmarked bin is split by a new label internal to it. Consequently
\[
                              h\le  (B+1)(2p+2).
\]
After removing H every remaining proper return has contacts in a single surviving bin, now wholly inside one linear rail interval, with span at most B. The bounded-return hypothesis of Section 5 holds. This step handles the possibility that merely deleting a rim point would split a bin and leave a same-bin component with contacts on both sides.

Take the maximal disjoint nonexact resource spans in this bounded-return graph, as in Section 5, with count k. The enlarged H' satisfies
\[
                         h'\le (B+1)(2p+2)+(3B+1)k .
\tag{10}
\]
For example with \(B\) tending slowly to infinity, \(K\gg (B+1)2^B\), and the earlier physical exponent bound J, if
\[
            p+k+1=o\left(\frac{m}{B^3 J+B^2K\log(2K)}\right)
\]
then the resulting exact cells force (8) and its order-growth bound. Otherwise (10) exposes a bank of many actually vertex-disjoint cross-bin paths, or the independent bounded-length shortenings of Section 5, at that explicit scale of the error. Neither cross-bin status alone nor disjointness implies long cyclic span: paths between adjacent bins may land near their common boundary. A separate geometric or multiscale argument is required to turn the nonlocal bank into a dense changing rail. This is an initial reduction of the general physical problem to the two real routing obstructions and the exact growth branch, not a conclusion that any of those branches is impossible in an arbitrary minimum.

## 7. Removing the short paths at artificial bin boundaries

The cross-bin alternative can be made genuinely long-span at the cost of a logarithmic (not a whole constant fraction of the rim) enlargement of H. Use a cyclic partition of C into \(p\ge4\) consecutive bins with sizes between \(\lfloor B/2\rfloor\) and B, for \(B\ge4\) and a sufficiently large rim. Let \(\lambda\) be the maximum number of vertex-disjoint proper ears whose **shorter cyclic endpoint span** is at least \(\lfloor B/2\rfloor\).

There is a family of \(O(\log(2p))\) independent sets of the cyclic bin adjacency graph such that every pair of distinct nonadjacent bins occurs together in some set. A simple existence proof selects independent Bernoulli bits per bin and keeps precisely the bins with bit one and both neighbor bits zero. Two nonadjacent bins are simultaneously kept with probability at least \(1/64\), even when they share a neighbor. At most \(p^2\) pairs need covering, so \(256\lceil\log(2p)\rceil\) independent trials suffice by the union bound. A suitable finite family can equally be found by deterministic enumeration.

For each independent set delete the unselected rim sites for the purpose of its path test, delete all C edges, and give each selected bin its own terminal color. Any proper path between different selected bins has shorter cyclic span at least \(\lfloor B/2\rfloor\), since both rim routes between nonadjacent bins cross a full intervening bin. A packing has size at most \(\lambda\), so the nonzero A-path theorem gives a vertex hitting set of size at most \(2\lambda\) for this test. Every original proper ear whose contacts lie in two nonadjacent bins is present in at least one such test (its interior never visits the rim). The union of the hitting sets hits all these ears and has size \(O(\lambda\log(2p))\).

Include the original defect and one arbitrary rim opening, and mark every bin containing a deleted rim site in full as before. Now every remaining off-rim component meets at most two **adjacent** surviving bins: its contacted bin set is a clique of the cyclic adjacency graph and \(p\ge4\). Such a pair cannot straddle a fully removed bin. Hence all surviving return spans are at most \(2B\), in a single remaining rail interval. The bound in Section 6 on the first label set becomes
\[
                        h=O\bigl(B(1+\lambda\log(2p))\bigr).
\]
Apply Section 5 at span cutoff \(2B\) to remove k nonexact resources when their bank is small. The new label count is \(O(B(1+k+\lambda\log(2p)))\). All subsequent exact-cell parameters can be taken at \(2B\), including \(S_{2B}\). In this version a large nonlocal packing is genuinely a long-span bank; the earlier cross-bin alternative can no longer be met merely by many tiny chords at bin boundaries. The logarithmic cover and the exponential-in-B bare-cell cutoff are genuine costs. No assertion about the length, contact order or menu of any individual long-span ear is obtained.
