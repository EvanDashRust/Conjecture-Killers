# Independent audit of Vivian's Pass 250

**Verdict.** The large-core argument works as a written proof after
repairing one inference about intersecting shores in §3. The repair
preserves the stated radius. I found no obstruction in the arbitrary-degree
pruning, residual stops, restoration at two-, three- and four-edge cuts,
or route assembly. There is a shorter proof of the local path-length
claim in [signed_three.md](signed_three.md). It also removes the need
for a general Bézout construction.

This review uses the main revision
[23b66f38](https://github.com/EvanDashRust/Conjecture-Killers/commit/23b66f38ba98925a542cf486609db957cef715ff).
I checked [Pass 248](https://github.com/EvanDashRust/Conjecture-Killers/blob/23b66f38ba98925a542cf486609db957cef715ff/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-248.md),
[Pass 249](https://github.com/EvanDashRust/Conjecture-Killers/blob/23b66f38ba98925a542cf486609db957cef715ff/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-249.md),
[its addendum](https://github.com/EvanDashRust/Conjecture-Killers/blob/23b66f38ba98925a542cf486609db957cef715ff/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-249-Addendum.md),
[Pass 250](https://github.com/EvanDashRust/Conjecture-Killers/blob/23b66f38ba98925a542cf486609db957cef715ff/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-250.md)
and [Pass 251](https://github.com/EvanDashRust/Conjecture-Killers/blob/23b66f38ba98925a542cf486609db957cef715ff/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-251.md)
against the [Fangtang preprint](https://hexagonmath.org/pdf/2612.07229v1)
and the indicated formal source files. I inspected the Lean statements
and replay logs. I did not independently compile or kernel-replay the
pinned Mathlib project.

## Exact conclusion

Let \(H\) be a finite connected simple graph with a minimum-cardinality
nonempty qualifying set \(W\). Write
\[
 b(S)=\sum_{v\in S}(3-\min(3,d_{H[S]}(v))),\qquad
 f(s)=\frac{s}{100\log_2(2s)},\qquad b(W)\le f(|W|).
\]
Write \(J=H[W]\), \(n=|W|\), \(L=\lceil\log_2 n\rceil\), \(D=L^5\).
Minimum degree three in \(H\) guarantees existence of a qualifying set.
Once \(W\) is given, the core expansion argument needs its minimality.

A full cubic vertex has degree three in both \(J\) and \(H\).
Let \(F\) be all the others in \(W\), and let
\[
 r=65537,\qquad B_0=5354,\qquad R_*=r+2B_0=76245.
\]
A vertex is deep if its \(J\)-distance from \(F\) exceeds \(R_*\).
A full \(k\)-shore is a connected induced cyclic subgraph on full cubic
vertices in \(W\) with **host** edge cut exactly \(k\).

The argument actually proves the following stronger interval assertion.
For every fixed \(\varepsilon>0\), for all sufficiently large \(n\),
if \(J\) contains no full one-shore and at least \(\varepsilon n\)
vertices are deep, then \(J\) has a simple cycle of **each even length**
in \([2D^3,4D^3]\). In a connected bridgeless cubic host there are no
one-shores and the number of vertices that are not deep is \(o(n)\).
Thus the interval assertion applies uniformly to large minimum cores
in that class. It implies a power of two.

To justify the strengthening, the only local use of dyadic avoidance
when choosing three centers is to exclude a vertex with three mutually
adjacent neighbors. At a deep vertex the center and all its neighbors
are full cubic, so such a configuration would be an entire component
\(K_4\) of \(H\), impossible for a connected host with \(n>4\).
The signed comparisons below require no cycle exclusions. Neither this
result nor the original pass bounds the order of hosts whose minimum
core is small.

## 1. Core expansion and deterministic reservoir viability

The reused results are §§3, 4 and 7 of the
[Fangtang preprint](https://hexagonmath.org/pdf/2612.07229v1).
The original even-interval theorem has a girth hypothesis and cannot be
applied directly.

Minimum cardinality implies \(b(S)>f(|S|)\) for every nonempty set
smaller than \(W\), in particular for every nonempty proper subset of
\(W\). Removing a vertex of degree at most one would lower the truncated
degree sum by at most two, while its threshold
\(3n-f(n)\) decreases by more than two. Thus \(\delta(J)\ge2\) and
\(b(W)\) counts its degree-two vertices. For \(S\subseteq W\),
\(1\le x=|S|\le n/2\), put \(y=|N_J(S)|\). If \(y\le x/2\),
the sets \(S\cup N_J(S)\) and \(W\setminus S\) are proper and their
two truncated sums together dominate that of \(W\) by subadditivity of
truncation. Using both strict thresholds gives
\[
 3y>\frac{x}{100}
 \left(\frac1{\log_2(3x)}-\frac1{\log_2(4x)}\right)
 > \frac{x}{300\log_2^2(4x)}.
\]
For \(y>x/2\) the desired expansion is immediate. In particular
\(y>\alpha x\) with \(\alpha=1/(1000(L+2)^2)\).

Put \(\nu=\alpha/4\), \(H_0=\lceil20(L+1)/\nu\rceil\),
\(M=L^3,\ B=L^{100},\ t=L^{21},\ m_0=L^{50}\). Deterministically
pruning after any deletion \(P\) of at most \(L^{150}\) vertices gives
\(E(P)\subseteq J-P\) of loss at most
\((1+2/\alpha)|P|\) and expansion \(\nu\) through half its order.
Indeed prior pruned sets have union \(U\) with external boundary at most
\(|P|+\nu|U|\). Before applying expansion to the new union, the next
pruned set separately has size at most \(2(|P|+|U|)/\alpha\). Induction
with \(|U|\le2|P|/\alpha\) keeps the new union below \(n/2\), since
the deletion scales are polynomial in \(L\). This correct order of
estimates avoids assuming expansion of a set already above half.

An expanding search losing at most \(\nu|Y|/2\) boundary vertices
grows by factor \(1+\nu/2\) until it passes half the pruned graph.
For the final step use a subset \(Y\) of size half rounded down and
count both already reached vertices outside \(Y\) and new vertices.
The resulting size exceeds \(n/2\), since the loss from pruning is
polynomial in \(L\), whereas \(\nu n\) dominates every such polynomial.
The \(H_0+1\) bound follows by at most \(3/\nu\) rounds per dyadic size
range before this final step.

The reservoir argument survives every later choice of forbidden thin
vertices. First greedily choose \(m_0\) disjoint candidates of size
\(B\) using breadth-first trees of depth at most \(H_0\) in the graph
pruned against the earlier candidates. The total candidate budget is
\(m_0B=L^{150}\). Select \(t\) of them by sampling without replacement.
Conditioning on the other \(t-1\) positions fixes the deterministic
pruning against their union. At most \(4(t-1)/\alpha\) remaining
candidates can lose more than \(B/2\), by disjointness and the extra
pruning budget. The union-bound ratio
\(4t(t-1)/(\alpha(m_0-t+1))\) tends to zero. Thus every chosen
reservoir \(T\) simultaneously keeps at least \(B/2\) sites in
\(E_T=E(\bigcup_{T'\ne T}T')\).

This statement is about \(E_T\), **without** further pruning against
the adaptive forbidden set \(X\). For connection and backward searches,
subtract \(X\) in individual growth rounds. The bound
\[
  L^{40}+B_0+4 < \nu B/4
\]
holds eventually, so these exclusions are affordable even at the first
round. The two searches from distinct reservoirs meet beyond half of
\(W\). Trimming a shortest connector in their union removes any internal
reservoir visits and gives length in \([1,2(H_0+1)]\), as in Lemma 7.2.
In contrast, forward growth uses
\(E_0=E(X\cup\bigcup T)\). Its entire complement \(Q\) has order at most
\((1+2/\alpha)(L^{40}+tB)\le L^{130}\) eventually.

## 2. The modified arbitrary-degree deletion

Start in \(J-Q\), with \(q=|Q|\le L^{130}\). Repeatedly delete a set
\(S_i\) of order \(65536\le s_i\le M\) with current external vertex
boundary \(Y_i\) of size at most four. Mark vertices of \(S_i\) whose
original \(J\)-degree is below three or which meet an earlier deleted
set. Each mark of the second kind occurs in an earlier \(Y_j\), so
\(\sum d_i\le b(W)+4m\) for \(m\) deletion events. This bound counts
vertices even when many edges lead to one high-degree vertex.

Let \(\lambda=\log_2 L,\ A=\lceil\sqrt L\rceil\), and use the two
weights of Pass 250. An exceptional \(i\) has \(d_i+4<w(s_i)\).
Choose three distinct neighbors of each unmarked vertex. Its neighbors
lie in \(S_i\cup Y_i\cup Q\), and the chosen \(Q\)-neighbors form
a set \(Q_i\) of size at most \(3s_i\).

* For \(s<A\), three exceptional sets of size \(s\) with the same
  \(Q_i\) give a union with their boundaries and that \(Q_i\) of order
  \(3s\le u\le6s+12\le7s\). Each vertex of the common \(Q_i\) has a
  neighbor in each of three disjoint sets. Thus only the marks and
  boundaries need be charged, giving deficit below
  \(9w(s)=3s/(100\log_2(16s))<f(u)\).
* For \(L^{132}\) large exceptional indices, let \(s\) be their total
  order. Then \(L^{132}\le s\le L^{135}\). Add their boundaries and
  \(Q\). The resulting order \(u\) is at most \(2L^{135}\) eventually,
  and the deficit is at most
  \(3(q+s/(100000\lambda))\le6s/(100000\lambda)<f(u)\).
  Here \(L^2\ge100000\lambda\) eventually, \(\log_2(2u)\le140\lambda\),
  and \(6/100000<1/14000\).

These are smaller qualifying sets, impossible. Hence
\[
 e\le2A(L^{130}+1)^{3A}+L^{132}=2^{o(L)}
\]
for the number of exceptional indices. For sufficiently large \(L\),
\(w(s)\ge s/(100000\lambda)\) and
\(w(s)\ge w_*:=65536/6000=4096/375\) throughout. On the second branch
this uses \(A/(100000\lambda)\to\infty\). The nonexceptional weight
\(T\) satisfies \(T\le b(W)+8m\), \(m\le e+T/w_*\), with absorption
factor \(1/(1-8/w_*)=512/137<4\). Therefore
\[
 |W\setminus R|\le q+eM+400000\lambda(b(W)+8e)=o(n)
\]
uniformly over \(Q\) and deletion order. The old cubic-only pruning
and the small-set girth isolation of Pass 248 are not required.

### Earlier calibrations

Pass 248's fixed-degree charging bound follows by counting an original
defect once, each edge to the exclusion at most once, and each edge
between successive deleted sets at most twice. In the cubic calibration
\(f(2^{18})=262144/1900>126\) and
\(f(2^{18})/(f(2^{18})-126)<12\). Starting with seven sites, the
tree recurrence \(x_{i+1}\ge2x_i-3\) gives
\(x_{16}\ge3+4\cdot2^{16}=262147\). The deepest starting vertex is at
distance four, so twenty levels suffice. The second-stage loss of 21
is four leaves on each of four other seeds, one assigned center and
four residual exceptions. The stated ball count is 3145726 and
multiplication by 41 gives 128974766. At the optional \(L=2^{40}\)
calibration the defect contribution divided by \(n\) is bounded by
\(2^{22}(0.01+12(1+3\cdot40))/2^{40}<0.006\).
This recalibration concerns the modified bounded-degree proof. It
does not establish the original source's bundled ParamsOk hypothesis
at that value of \(L\). Pass 249 instead takes \(s_0=16384\), obtaining
\(f(s_0)=16384/1500>8\) and an absorption factor below four. Its
radius and its subcubic degree charging should not be imported into
the unbounded-degree argument.

## 3. Residual growth and physical stops

Take either a full induced two-edge path with its five exterior
incidences, or an eligible module with its \(k\in\{2,3,4\}\) exterior
incidences. Write \(C\) for the center set, \(k=5\) for the first
case, and choose \(k\) distinct unused target reservoirs. Each exterior
incidence has one source gate with just that ordinary exit. An ordinary
vertex is in
\[
 O=W\setminus(X\cup C\cup\bigcup T).
\]
The flow runs in the full split network on \(O\), including vertices
discarded by either pruning. Its residual walks need not lie in the
auxiliary graph in which boundary sizes are measured.

A flow of value \(j<k\) is decomposed into \(j\) paths after removing
circulations. Each ordinary vertex has a unit split arc, and source
and target gates have unit throughput. For a reached set consisting
of \(C\) and ordinary vertices with reached out-nodes, call a boundary
vertex accessible if its in-node is reachable in one more forward step.
This holds for neighbors of a reached ordinary vertex and endpoints of
unused gates. An inaccessible neighbor must be the first ordinary
vertex on a used path, since its incidence is represented by a used gate
with a unique exit.

An accessible unused vertex gets its out-node in a second forward step.
On each used path take the last accessible boundary vertex, if any.
From its in-node reverse the used path at zero cost to the out-node
of every earlier vertex of that path. This includes any inaccessible
first vertex strictly earlier. Without an accessible boundary vertex,
the only potential exception on the path is its first vertex. Thus at
most \(j\) boundary **vertices** are lost, including when two center
incidences have the same exit. Duplicate exits prevent full simultaneous
linkage unless the failure is intercepted by a shore. No step assumes
distinct exit vertices.

Start at \(C\) and at each round add the newly reachable boundary
neighbors in \(R\). These sets are connected since they grow by adjacent
vertices, regardless of where residual walks go. If a round stalls at
order below \(s_0=65536\), its boundary has at most \(j\le4\) vertices.
For a clean center \(w\), its radius-\(r\) ball lies in \(R\) and is full
cubic. A connected reached set containing \(w\) and of order below \(s_0\),
together with its entire host neighborhood, lies in this ball. Full
degree in \(J\) and \(H\) ensures the equality of host and auxiliary
boundaries. Absorb every boundary vertex with two or more contacts.
The unabsorbed vertices each cost one cut edge, the absorbed ones at
most one, giving host cut at most \(j\). The induced set stays connected
and full. It has at least three sites, hence is cyclic because a full
cubic induced forest of order \(s\) and \(c\) components has cut \(s+2c\).
It has at most \(s_0-1+4<n\) sites, so minimality applies.

If no such stop occurs, expansion past \(s_0\) and through \(M\)
costs at most \(s_0+M\) rounds. The last forward phase in \(E_0\)
loses at most four per round, with \(\nu M/2>4\) eventually. For a
half-size subset of an oversized reached set, count already reached
neighbors as well as the new boundary. This still works after a large
jump caused by unbounded degrees. Backward growth from the unused
target starts at \(T\cap E_T\) and uses the reverse first-neighbor
bound with at most \(j\) exceptions, excluding \(X\cup C\) as in §1.
Both searches exceed \(n/2\). Their intersection is ordinary since the
forward set avoids all reservoirs and the backward set excludes centers.

At a used meeting vertex, reverse its split arc. At an unused vertex,
truncate the forward walk just before its split arc. The resulting
walk from an unused source to an unused target can be simplified and
augmented. A safe total forward cost per augmentation, including the
supersource and sink, is
\[
 1+2(s_0+M+H_0+2)+2(H_0+1)+2=O(L^3).
\]
After at most five augmentations the physical stems therefore have total
length \(O(L^3)\). They meet the center set only at their assigned
endpoints. Replacing a source label by the physical end of its recorded
edge preserves the length, allowing the intended repeated center at each
end of a two-edge center path. The target reservoirs are distinct,
with no prescribed permutation.


## 4. Shore hierarchy, restoration and the correction

On a full cubic set \(S\), \(b(S)=d_H(S)\), the host edge cut.
If \(S\) is nonempty and smaller than \(W\), \(f(|S|)<d_H(S)\).
A positive-cut full shore cannot equal \(W\), since fullness of every
vertex of \(W\) would leave no edge out. The exact thresholds follow
from \(f(s)<k\) iff \(2^s<(2s)^{100k}\) and monotonicity for \(s\ge2\).

| Cut \(k\) | Last size with \(f(s)<k\) | Parity-refined bound for full cubic sets |
|---:|---:|---:|
| 1 | 1111 | 1111 |
| 2 | 2451 | 2450 |
| 3 | 3876 | 3875 |
| 4 | 5354 | 5354 |

The refinement uses \(3|S|=2|E(H[S])|+k\). The looser numbers used
in the passes are valid.

Write \(V_2\) for the union of full two-shores, \(V_{3*}\) for the union
of all full three-shores, \(V_3\) for the union of those full three-shores
disjoint from \(V_2\), and \(V_4\) for the union of full four-shores
disjoint from \(V_2\cup V_{3*}\). Assume no full one-shore.

**Needed correction to Pass 250 §3.** A four-shore \(A\) excluded from
\(V_4\) can meet a three-shore \(T\) which meets \(V_2\) somewhere
else. The definitions do not imply that \(A\) directly meets \(V_2\)
or \(V_3\). If \(A\cap V_2=\varnothing\) and \(T\cap V_2\ne\varnothing\),
then \(d_H(A\cap T)\ge3\). Indeed any nonempty full set of cut at most
two would be connected (each component needs at least two edges in the
absence of full one-shores) and cyclic by the forest count, and would
belong to \(V_2\). Cut submodularity gives
\[
 d_H(A\cup T)\le4+3-d_H(A\cap T)\le4.
\]
The union is connected, cyclic, full and proper for \(n>5354+3876\).
Its order is consequently at most 5354. Thus each vertex of \(A\)
really is within \(B_0\) of an eligible vertex, along full cubic sites.
A simpler alternative is just to walk through both shores and use
\(2B_0\) instead of \(B_0\) in the counting argument. The stated
deep radius already pays for that. Keep the exclusion of **all**
three-shores in the definition of \(V_4\) for the later stall argument.

The checker gives a local illustration. In the hexagonal prism replace
one horizontal edge \(05\) by a diamond \(K_4\) minus one edge,
with its two degree-two sites linked to 0 and 5. Set
\(W=V(H)\setminus\{4\}\), with corresponding rails \(0,\ldots,5\)
and \(6,\ldots,11\). The diamond is the only full two-shore. The
three-shore formed by it and vertex 0 meets the square
\(A=\{0,1,6,7\}\). That square is a full four-shore meeting neither
\(V_2\) nor \(V_3\), and their union with the intervening three-shore
has cut four. This finite example tests the set-theoretic inference only.
It has a square and \(W\) is not assumed minimal.

No uncrossing of maximal shores is needed after the repair. For reference,
two overlapping full two-shores have a full connected cyclic union.
For \(n>2\cdot2451\) the union is proper. Both intersection and union
have cut at least two, hence exactly two by submodularity. Thus maximal
full two-shores are disjoint. Under 3-edge-connectivity the familiar
three-cut argument also works. For crossing three-shores, the four corner
cuts would all be three, both diagonal edge sets empty, and opposite
multiplicities around the four corners equal, making the original cut
even. For the separate Pass 249 four-shore claim under its stronger
connectivity hypotheses, a nonmerge forces the intersection to have cut
three. It must be a singleton after excluding smaller cyclic three-shores.
One wing then also has cut three and is a singleton, contradicting
cyclicity of one original shore.

### Ports and restored graphs

Deleting an internal leaf reduces the physical cut by one and keeps a
connected cyclic set. Eligibility excludes this smaller shore at each
of cuts two, three and four. Hence the cut edges attach at distinct
internal degree-two ports. Other vertices have internal degree three.

At cut two the restored simple graph is 2-connected, even when the
marker was already an edge. Add the marker temporarily as an extra
edge. Any bridge would give a physical one-cut on the side without the
ports, since the marker itself is on a cycle. Every component after
deleting a cut vertex would require at least two edges back, impossible
at degree three. Removing a duplicate marker does not affect vertex
connectivity. The rooted-graph definition and Theorem 3.1 of
[Gao, Huo, Liu and Ma, p. 5](https://arxiv.org/pdf/1904.08126#page=5)
therefore apply to the two distinct ports. Their admissibility condition
on [p. 2](https://arxiv.org/pdf/1904.08126#page=2) gives two paths in the
original shore differing by one or two. The direct signed proof in the
companion note also suffices. It uses actual 3-connectivity only after
passing to an inclusion-minimal two-shore. An arbitrary restored
two-shore need not be 3-connected.

For an eligible three- or four-shore \(K\), the cut of any
\(S\subseteq K\) is unchanged by adjoining one apex adjacent to its
ports. At cut three, any nonempty side of cut at most two avoiding the
apex would be a forbidden full two-shore. The restored cubic graph
therefore has edge connectivity at least three. A separating pair
would leave two components of cut exactly three, with the separators
nonadjacent. One separator sends at least two edges to a component,
so adjoining it to that component gives cut at most two, impossible.
A single separator is excluded by counting incidences.

At cut four, a subset of \(K\) of size at least two and cut at most
three must be connected (each component costs at least two) and cyclic
by the forest count. Eligibility forbids it. A separator of size at most
two in the apex graph cannot leave a singleton component by simplicity
and minimum degree three. Every other component needs cut at least four,
including a component containing the apex by considering its complement
inside \(K\). Two components require eight incidences, but the separator
has degree sum at most seven. Thus the restored graph is 3-connected.

### Local signed changes

The original universal apex gcd proof is consistent. In its fan step
the three signed arc differences \(\ell-2d_i\) sum to \(\ell\),
so the zero-gcd alternative is impossible and the gcd divides every
cycle length. A chord then forces divisibility by two. The claimed
suppression step under a larger gcd works since degree-two vertices
are ports, adjacent ports are impossible and triangles and squares
are forbidden by the fan argument.

There is no need to appeal to Plummer for its last step. For the
weight-two chord with endpoints \(u,v\), midpoint port \(p\) and two
other arms both of length two modulo four, delete \(u,v\) from the apex
graph. It remains connected. A path from the apex to the first interior
contact on one of the two other arms cannot go through \(p\), which is
now a leaf. Its first port \(q\) is distinct from \(p\). The two
\(p\)-\(q\) paths going directly to the appropriate branch vertex or
going to the opposite one and traversing the other arm differ by that
arm's length, contradicting gcd four.

More directly, [signed_three.md](signed_three.md) proves for all three
eligible cut sizes that at most three signed differences sum to two.
It gives the fan rerouting, handles a path to the apex of one edge,
and explains the lifting from a minimal subshore to any two-shore.

## 5. Uniform selection and physical assembly

For a fixed distance \(a\), a degree-at-most-three ball has at most
\(C_3(a)=3\cdot2^a-2\) sites. This is used on paths entirely in the full
cubic region. Among centers at distance greater than \(r\) from \(F\),
at most \(C_3(r)|W\setminus R|=o(n)\) are within \(r\) of a removed
site. Any witnessing path stays in the full cubic region, including
the removed endpoint, so unbounded host degrees elsewhere are harmless.

If at least \(\varepsilon n/2\) deep vertices lie in no full shore of
cut at most four, choose a clean one at each of \(L^{20}\) stages.
Its induced two-edge center path cannot stall before \(s_0\), by §3.
Join one stem from each end of the center path via their two distinct
reservoirs and a connector avoiding all stem interiors and earlier
pieces. The two remaining end stems and the middle stem give three
free contacts in three other reservoirs. The resulting cycle and free
stems have total length \(O(L^3)<D\) eventually. As in
[Fangtang §9](https://hexagonmath.org/pdf/2612.07229v1#page=15),
pair pieces of equal cycle length \(\ell\). The two combined arc sums
are \((\ell-2)+1\) and \(2+(\ell-1)\), giving exactly +2 for every
\(\ell\ge3\). There are at most \(D\) length classes and
\(L^{20}/D\ge600D\) eventually.

Otherwise at least \(\varepsilon n/2\) deep vertices are covered by
small full shores. By the repaired hierarchy each is within \(B_0\)
of an eligible \(w\) with distance greater than \(r\) from \(F\).
Each such \(w\) accounts for at most \(C_3(B_0)\) of them, so linearly
many eligible choices are available. Select a clean one and an eligible
module containing it. Its order is at most \(B_0<s_0\), so it and its
neighbors lie in \(R\). A stop below \(s_0\) would give a full cyclic
shore containing it with cut at most \(j<k\). A one-cut is excluded,
a two-cut contradicts disjointness from \(V_2\) for \(k>2\), and a
three-cut contradicts disjointness from \(V_{3*}\) for \(k=4\). Thus
all ports can be linked to distinct unused reservoirs.

In both branches preassign \(L^{20}\) disjoint five-tuples of reservoirs,
using just the first \(k\) when appropriate. At every stage recompute
\(E_0,R\) with the actual earlier thin vertices protected, including
all untraversed module vertices and stems. The count of blocked choices
is uniform over all permitted exclusions. Compare that count with the
same positive pool of candidate centers separately at each stage.
There is no multiplication of the \(o(n)\) loss by \(L^{20}\). Each
new thin set has at most \(3D+100\) vertices, since all its stems and
any local connector cost \(O(L^3)\), and module order is bounded.

For the original greedy argument put \(T_*=600B_0D\). If the final
frequent set \(S\) of differences has gcd not dividing two, including
the case \(S=\varnothing\), no stage's difference set is contained in
\(S\). Each stage has a choice outside \(S\) whose then-current count
is below \(T_*\). Hence the least-count selection always chose a value
with previous count below \(T_*\), allowing at most \(B_0T_*\) stages.
This contradicts \(L^{20}>B_0T_*\). If \(S\) is a singleton its
element is 1 or 2, so two copies or one suffice. In general, for
\(m=\min S\ge2\) a shortest signed walk to residue 2 modulo \(m\) uses
at most \(m-1\) steps. Its sum is \(2+tm\) with
\[
 |t|\le ((m-1)B_0+2)/m\le B_0 .
\]
The total coefficient cost is below \(2B_0\). The \(m=1\) case uses
two copies of 1. This verifies the claimed resource bound. The
companion proof instead uses at most three copies per block by
pigeonholing the signed triples.

Allocate three routes of \(100D\) switch blocks each. The \(L^{20}\)
pieces, two terminal reservoirs and \(6D^3\) padding reservoirs fit into
\(t=L^{21}\). Even the longer greedy version uses at most \(200B_0D\)
module visits per route. Before padding their route cost is
\(O(B_0D^2)<D^3-30D\) eventually. For an even target
\(p\in[2D^3,4D^3]\), pad until first reaching \(p/2-30D\) using steps
of length from 1 to \(2H_0+2(H_0+1)\le2D\), and take the final step to
the second terminal. The base lies in \([p/2-30D,p/2-26D]\).
The initial padding reservoir and at most \(2D^3-30D\) further steps
fit in the designated pool. At most \(3D^3\) connectors per route
suffice eventually, and
\[
 L^{20}(3D+100)+9D^3(2(H_0+1)+2)\le L^{40}
\]
eventually. Thus each new connector may forbid all thin sets and earlier
connector interiors.

Each route visits each internal reservoir once. In each terminal tree
the three pairwise contact distances have even sum by bipartiteness,
including coincident contacts. The three base cycles therefore have
even total length, and at least one is even. Its length is at most
\(p-52D+4H_0<p\) and at least \(p-60D\). Flip at most \(30D\) of the
\(100D\) available blocks on one route. The terminals do not change,
and the two routes remain internally disjoint from one another and
from both terminal reservoirs. The tree closures are simple even for
coincident contacts, using the length-zero path where appropriate.

## 6. What follows for the host

In the absence of a full one-shore, a sequence of dyadic-free cores
can have only \(o(n)\) deep vertices by the fixed-\(\varepsilon\)
assertion. Let \(X_H=\{v\in W:d_H(v)\ge4\}\). A path from a remaining
vertex to \(F\) within radius \(R_*\) either reaches \(X_H\) or
stays in the degree-at-most-three part and reaches a defect of \(J\).
The latter accounts for at most \(C_3(R_*)b(W)=o(n)\) vertices. Hence
\[
 |X_H|+C_3(R_*-1)|N_J(X_H)\setminus X_H|\ge n-o(n).
\]
This gives a linear lower bound for the sum of **core** degrees at
high host vertices, and a positive fraction of high vertices when
degrees are uniformly bounded. Even the upper \(O(n)\) bound for
the core degree sum is elementary. Every proper induced subgraph is
2-degenerate by minimality. Delete a minimum-degree vertex and bound
the remaining edges by \(2(n-1)-3\). With \(m=|E(J)|\) this gives
\(m\le 2n-5+2m/n\) and \(m\le2n-2\) for \(n\ge3\). No analogous
upper bound on incidences outside the core is needed.

For a full one-shore in a dyadic-free \(J\), the sole internal
degree-two vertex is its port. Two copies connected by one bridge
give the cubic graph of order at most 2222. Identifying the two ports
instead gives minimum degree three on at most 2221 vertices. Every
simple cycle stays within one copy. A least counterexample among all
graphs has no bridge by [Ducoffe–Dumitru, Corollary 2.2](https://arxiv.org/pdf/2609.28594#page=2),
also immediate by contracting a bridge. This last contraction need
not preserve cubicity. The distinction between a least counterexample
and a least one **within the cubic class** matters.


## 7. Exact formal scope

I read the [Pass 251 sources and logs](https://github.com/EvanDashRust/Conjecture-Killers/tree/23b66f38ba98925a542cf486609db957cef715ff/Research/Erdos64/Vivian_Campaign_2026-12-25/Lean251)
and inspected the pinned
[Fangtang source tree](https://github.com/Ra-fangtang/Maths/tree/96e26f1f10ba1de172888af933c39a299ab52c5a/problems/graph-theory/erdos-gyarfas/large-girth/lean4).
The following distinctions are material.

| Source or theorem | Checked conclusion and its limits |
|---|---|
| Original theorem_core_even_cycles | For a sufficiently large minimal core, **with core girth at least 487**, gives every even length in the stated interval. The other main root gives an absolute large-girth threshold for minimum-degree-three graphs. Neither removes girth. |
| [Reservoirs.lean](https://github.com/Ra-fangtang/Maths/blob/96e26f1f10ba1de172888af933c39a299ab52c5a/problems/graph-theory/erdos-gyarfas/large-girth/lean4/TheoremC/Reservoirs.lean#L448) | The reservoir existence theorem takes a minimal core and ParamsOk. The [connector theorem](https://github.com/Ra-fangtang/Maths/blob/96e26f1f10ba1de172888af933c39a299ab52c5a/problems/graph-theory/erdos-gyarfas/large-girth/lean4/TheoremC/Reservoirs.lean#L729) also takes the system, distinct reservoirs and the forbidden-set bound. Neither assumes girth. |
| [Linkage.lean](https://github.com/Ra-fangtang/Maths/blob/96e26f1f10ba1de172888af933c39a299ab52c5a/problems/graph-theory/erdos-gyarfas/large-girth/lean4/TheoremC/Linkage.lean#L788) | The original five_branch_linkage **does** take the girth hypothesis and returns a local seed tree. Pass 250 cannot invoke it unchanged. |
| VivianShoreFormal | Proves the actual cut bound after boundary absorption, assuming degree at most three on absorbed vertices. Also proves a separate abstract cardinality bound from stated flow-path order premises. |
| VivianCutCycle | Proves the cubic degree identity and the existence of a simple cycle in the absorbed induced graph given size at least three, full host degree on the enlarged set and initial boundary at most four. |
| VivianMinimalShore | Proves host-cut equality with truncated deficit, the strict threshold on a smaller nonempty full-cubic set, the inequality from 5355 onward, and the conditional absorbed-set certificate. The 1-, 2- and 3-cut numerical thresholds are not part of that certificate. |
| VivianResidualFormal | Proves the at-most-flow-value loss for ordinary boundary vertices reachable from **the set** of unused source gates under the stated ordinary-contact or unique-exit assumptions and cycle-free flow. The supplied witness walks start at a gate, with no supersource unit counted. |
| VivianStallCertificate | Combines the growth bound with the physical size, cut and cycle conclusion for one graph and five gate slots. It assumes a stall, center coverage, ordinary boundary, the degree and size conditions, and other explicit premises. |
| VivianGateNetwork | Separates physical and routing graphs, preserves ordinary edges, and proves gate uniqueness from distinct dummy labels. The dedicated stall theorem still assumes the exit enumeration, label separation, flow properties and clean stop. Its conclusion is order at most 5354, physical cut at most four and an induced simple cycle. Connectedness, containment in \(W\) and the sharper cut-at-most-\(j\) conclusion used for \(k<5\) are not outputs of that final theorem. The sharper bound follows in writing from the constituent inequalities. |
| VivianAdjustableAssembly | Given actual adjustable families with a single common contact, proves concatenation. Given a fixed disjoint return and the interval, parity and size premises, proves a simple cycle. It does not construct those families from the new modules. |

### Residual-walk convention

The prose of Pass 249 excludes target gates during forward growth.
Vivian's multiReach definition quantifies over
[Flow01.ResWalk](https://github.com/Ra-fangtang/Maths/blob/96e26f1f10ba1de172888af933c39a299ab52c5a/problems/graph-theory/erdos-gyarfas/large-girth/lean4/TheoremC/ResidualFlow.lean#L257)
without an interior-gate predicate. The underlying inductive constructors
also impose no such predicate. These reachability sets can differ.
For example, let the occupied path go through \(y\) to target gate
\(t_0\). From an unused source enter \(x\), traverse its split, reach
\(t_0\), and reverse to \(y^+\). This costs three from the source gate
and can be the only way to \(y^+\). The local checker includes this
example.

Consequently a stop defined with the smaller gate-free reach set does
not alone give the Lean stall premise. The written restriction works
by the direct ordinary-subpath reversal argument in §3. Alternatively
define growth using the larger Lean reach sets throughout. This is safe
because [Flow01.augment](https://github.com/Ra-fangtang/Maths/blob/96e26f1f10ba1de172888af933c39a299ab52c5a/problems/graph-theory/erdos-gyarfas/large-girth/lean4/TheoremC/ResidualFlow.lean#L797)
accepts any such residual walk between an unused source and an unused
target. This is a difference of conventions, not an obstruction to the
written conclusion.

### Five slots versus a smaller number of ports

The pinned [path extraction theorem](https://github.com/Ra-fangtang/Maths/blob/96e26f1f10ba1de172888af933c39a299ab52c5a/problems/graph-theory/erdos-gyarfas/large-girth/lean4/TheoremC/ResidualFlow.lean#L1605)
requires value five and pairwise-disjoint source and target sets, also
disjoint from ordinary vertices. For a future formal extension one may
use the following written interface.

Reserve distinct labels for the source gates in a spare reservoir outside
the actual target tuple. Keep these labels outside the ordinary set.
During the \(k\)-port search, give each inactive gate its designated
exit outside the ordinary set and set its target set to empty. It carries
no flow. In particular the exception bound uses the true \(j<k\).
After reaching value \(k\), extend the routing graph by \(5-k\)
isolated two-edge paths on disjoint dummy labels, one per inactive
source, with a fresh ordinary middle vertex and a singleton dummy target.
All extra labels can be taken from the spare reservoir, deleting their
former incident edges in this auxiliary graph only. Keep every original
arc used by the real flow and add the disjoint dummy flows. The resulting
value-five instance has the required disjoint sets. Path extraction
cannot mix the dummy components with active paths. Discard the dummy
paths and replace the first dummy-source edge of each active path by
the recorded host edge. Only \(3(5-k)\) extra split arcs were added,
irrelevant to the asymptotic bound. This interface is not implemented
by the reviewed Lean files.

### Replay records

The original log records 20,480 transitive declarations for four source
roots. VivianKernelReplay251.lean explicitly names six roots, two
original roots and the stalled-round, abstract exception, adjustable
concatenation and exact closure theorems. Its log records 22,035
transitive declarations, the standard three axioms and zero unsafe or
partial constants. VivianGateNetwork was compiled separately afterward
and is absent from that root list. A standalone compilation receipt
is distinct from a recorded fresh-kernel replay. No root states the
ungirthed Pass 250 theorem, the global iteration, the shore hierarchy,
or the signed comparison lemma.

## Local reproducibility

Run the accompanying standard-library checker with assertions enabled.

~~~text
python -B check_signed_three.py
~~~

The receipt in check_signed_three.txt records exact integer threshold
comparisons, the intersection example, both fan constructions, two-port
substitution with zero or one outer root in the smaller shore and with
adjacent outer roots, and the different residual reach sets. These
fixtures test the local interfaces. They do not certify the asymptotic
graph argument or estimate a numerical frontier.

## Separate arithmetic check

I compiled CoreAuditArithmetic.lean with Lean 4.34.1, 4.33.1 and 4.36.0.
The file imports only Std. The local record pass250_lean.txt lists
the versions and axioms. It checks the integer powers at the four cutoff
endpoints, the parity refinements, the numerical cut implications and
pruning factor, the two signed path identities, the three-copy addition,
the singleton and signature arithmetic, and the parity and flip count
for the routes. The graph inputs and the logarithm comparison remain
written steps. This independent check is separate from the Pass 251
Mathlib replay.

~~~text
lean CoreAuditArithmetic.lean
~~~
