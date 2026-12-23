# Coupling consecutive transfers by physical turns

**Shutdown draft, 23 December.** Contributor argument saved for review. No independent audit of this extension is recorded. It is not used as an input to the main results.

This proof of the disjoint-mark step uses no one-defect order
comparison, no global degree requirement, no terminal parity theorem
and no hypothesis on what is attached beyond the ends. It uses
two_mark_step.md (only when deriving the available changes from
a bare skeleton) and the integer selection lemma of discrete_scales.md.
The comparison with N is only needed for some of the applications.

## Physical statement

Take a sequence of two-site interfaces. A transfer consists of
two vertex-disjoint simple paths linking one interface to the next
in either pairing. Trivial segments at a shared site are allowed.
For each transition its physical material meets all earlier
material only at the incoming two sites and all later material
only at the outgoing two sites. Equivalently in a nested SPQR chain,
each next expansion meets preceding material only at the two
current poles. A price is the sum of the two path lengths.

Suppose there are n designated transitions, each with disjoint
incoming and outgoing pairs, two available transfers with prices
\(T_i,T_i+h_i\), \(h_i\in\{1,2\}\), and a path of cost \(c_i\)
joining the two rails of its shorter transfer with interior off both
rails. All paths are physical and private to the transition, subject
to the stated interfaces. The two transfers need not coexist. At
each other transition take any available baseline transfer. Write
B for the total baseline price, using the shorter designated
transfers, and set
\[
                   K=\frac{B+\sum_i c_i}{n}.
\]

**Conclusion.** All but \(O((1+\log K)^2)\) dyadic lengths
between 4 and n occur as simple cycles within this chain. In
particular a dyadic-free chain requires
\(K\ge\exp(\Omega(\sqrt{\log n}))\) for large n, with absolute
constants. For bounded average cost this excludes indefinitely
repeated transitions even if the two transfers at every designated
transition have the same parity, even if their pairings differ, and
even if neither endpoint admits a unit change in any larger graph.

**Proof.** A transfer from each transition concatenates into two
disjoint simple rails. Each new portion has no contact with the
previous portions except at the two current endpoints. A stationary
rail contributes a trivial segment at its own pole. Reversing the
pairing just exchanges the two suffixes.

At least half of the designated transitions have \(c_i\le2K\).
Take a most frequent such c and a most frequent h within those
occurrences. This gives \(\Omega(n/K)\) occurrences. Use odd
ones for crossings and even ones as freely adjustable transfers,
all initialized at the shorter price. For a crossing its position
is the sum of earlier baseline transfer prices plus the lengths
of the two prefixes from the incoming pair to its own crossing
ends. These positions are strictly increasing because an entire
transition with two nontrivial paths intervenes. Retain the most
frequent position residue modulo h and translate positions to get
\(0=F_0<\cdots<F_{a-1}=M\), where \(a=\Omega(n/K)\) and
\(M\le B\le nK\). If there are too few occurrences to have
two marks, the claimed bound follows by counting powers.

For retained \(i<j\), use the suffixes of the two rails at i,
the intervening transfers and the prefixes at j. These give
two disjoint paths linking the respective crossing ends, both
nontrivial since at least one whole adjustable transition
intervenes. The two crossings have private interiors, since
all four ports at a designated transition are already on its
two rails. Either crossing end is allowed to be a port. Joining
both unordered endpoint pairs by the two crossings closes a
single simple cycle regardless of any intervening pairing changes.
There are at least \(j-i\) free transfers in the middle. Hence
all the following are physical cycle lengths:
\[
              F_j-F_i+2c+h u,\qquad 0\le u\le j-i .
\]
The integer selection lemma applies with step h, correction
\(2c\le4K\), every dyadic eligible, and density
\(a/(M+1)=\Omega(1/K^2)\). By the sharper nested-scale bound
there are \(O((1+\log K)^2)\) exceptions in its range.
The lower threshold \(O(K^2)\) and upper cutoff
\(M\ge a-1=\Omega(n/K)\) lose only \(O(1+\log K)\) other
scales. This proves the conclusion.

## Bare disjoint R nodes

Take a chain of nested two-terminal expansions of an arbitrary
dyadic-free simple graph. At a designated R node let the parent
and continuing edges e,f be disjoint, and all other skeleton
edges be actual physical edges. The skeleton is simple and
3-connected. By two_mark_step.md its two marked circuits have
lengths differing by one or two, since \(R-\{e,f\}\) is physical
and square- and octagon-free. Deleting the two marks gives the
required transfers. The remainder is connected by 3-edge-
connectivity, so a shortest path between the rail vertex sets
of the shorter transfer gives the required crossing. Its
interior is off both rails, and its price is at most the order
of R. The total shorter transfer price is at most that order
as well. This construction uses no information about the outer
and inner graphs of the two cuts. Other transitions are bridged
by fixed routes through the parent and continuing skeleton edges.

Thus even without N, the total order of the designated skeletons
plus the total price of the cheapest transfers across all intervening
transitions is at least \(n\exp(\Omega(\sqrt{\log n}))\) as n
grows. In particular, on a bounded-cost chain of L nodes there are
at most \(L\exp(-\Omega(\sqrt{\log L}))\) designated nodes, with
constants depending on the cost bound. The latter follows at once
if \(n\le\sqrt L\), and otherwise by applying the displayed
asymptotic with \(\log n\ge(\log L)/2\).

## Extension to ordinary off-chain substitutions, still without N

In a nested reduced SPQR chain suppose each child other than
the continuing child has all its interior degrees at least three.
Such a child is called ordinary. Assume no bivalent is introduced
on the chain. No comparison is imposed on its poles or on the
terminal continuation. The physical graph is dyadic-free. Count
each of the following nodes once.

* Every R with disjoint parent and continuing edges e,f.
* Every S with an ordinary nonbare child.
* Every R with shared endpoint x of e,f if another nonbare
  child can be used jointly on an e,f circuit.
* Also count any other shared-end R if the paths between the
  other two ends in \(R-x\) have a step of one or two. This
  includes every case with at most two internal bivalents
  there. Here all edges of \(R-x\) are physical, since each
  lies on such a path by 2-connectivity.

Every counted node has two transfers differing in price by
one or two, without any size comparison. A nonbare ordinary
child has a nonbridge block on its chain of blocks. Otherwise
it would have a bivalent interior site. At the entrance and
exit of such a block use fixed_two_spare_step.md, which needs
only square exclusion and at most two extra bivalents in the
block. In this case there are none. This handles S and any
use of a jointly accessible nonbare child at R. For disjoint
e,f with all other edges bare use two_mark_step.md. If an
edge h of a nonbare child cannot be used jointly with e,f,
the three edges give a three-edge cut, unique among such h,
as in consecutive.md, Ordinary links (Lovász's criterion plus
nesting and difference of the shores). When no jointly
usable nonbare child exists, all edges inside both nontrivial
shores are physical. Each shore is 2-connected and has at
most one additional bivalent besides the ends of e,f there.
Apply fixed_two_spare_step.md on one shore, fixing the other.
In every case the price is the sum across the two rails.
One rail is stationary at a shared end.

At every R there is a crossing on either chosen transfer by
connectivity of the expansion of \(R-\{e,f\}\), even when a
rail is stationary. At every P there is a crossing using
another child. At S there might be no crossing. To count
an S, group it with the next node, discarding a final S if
necessary. This next node is R or P because the chain is
reduced. The groups are disjoint. The combined transition
has a crossing on its baseline transfer and a price change
by varying the S while freezing the next node. If the next
node was itself counted just ignore that change. At least
half the original counted nodes, up to an additive one,
remain designated after grouping.

The physical argument above works also with a stationary
rail and shared input and output sites. Every designated
baseline transfer has *positive total price*, so positions
strictly increase after alternating the occurrences. Between
selected crossings one connecting path may be trivial. Then
the other two rail endpoints are distinct and closing them
with the two crossings at the common stationary point still
gives one simple cycle. Otherwise the earlier proof applies
unchanged. This uses that a stationary site has no other visit
to itself along the rails, and that the interiors of the two
turns are disjoint off all interfaces. Both follow from
the nested expansion property.

For a concrete cost convention let \(w_i\) be the number of
skeleton sites plus the total number of interior sites of all
noncontinuing children at node i. A crossing and a transfer
cost at most \(w_i\) apiece, since both are simple, with the
two rail paths disjoint. Thus if the original number d of
counted nodes grows, the whole chain satisfies
\[
              \sum_i w_i \ \ge\
                       d\exp(\Omega(\sqrt{\log d})).
\]
In particular in an arbitrarily long uniformly bounded chain
there is a growing consecutive stretch with none of the counted
nodes. This last conclusion does not use the comparison N.

## Deduction for spare bivalents

For connected dyadic-free G below N as in consecutive.md,
allow k bivalents outside s,t. For every fixed r the failure
of r consecutive lengths with common first and last edges
implies that the union of simple s,t paths has order
\(O_r(k+1)\), even for variable k.

Here is the longer, independent chain proof. In a 2-connected
block take the retained rooted SPQR tree of spare_progressions.md,
Fixed numbers of further bivalents. Every run in a child with
fixed incidences lifts by a fixed outside route and possible
reversal. Thus ordinary off-tree links have bounded order by
the ordinary assertion of consecutive.md, stripping and restoring
at most one end bridge at each end. If the tree is empty this
already proves the claim. Otherwise with q retained children and
j newly introduced bivalents, each retained node contributes
\(O_r(1+q+j)\) vertices outside its retained children:

* P has at most two ordinary alternatives by N.
* S has boundedly many ordinary nonbare children by independent
  unit changes after freezing the first and last links. Every
  bare-bare joint consumes a newly introduced bivalent.
* The R skeleton order n is \(O_r(1+q)\), since otherwise on
  a subsequence \(q=o(n)\) and the rigid assertion of consecutive.md
  with q exceptional links applies. The graph of ordinary skeleton
  edges is 2-degenerate, since a subgraph of minimum degree at
  least three would expand to a physical graph of minimum degree
  at least three below N. Thus its edge count is at most \(2n\).
  No bound on skeleton degrees is needed.

Every stretch with \(q=1,j=0\) has uniformly bounded contributions.
If one grows, by the preceding transfer theorem it has a growing
consecutive subchain without any counted node. This includes the
absence of every counted node in spare_progressions.md, including
the extra adjacent R test there. The exclusion of such a subchain
is exactly its physical-rail argument with bounded ordinary
off-chain links, from the varying-slot comparison through the
exact-slot matching and two-image count and final spacing bound.
Those steps do use N. They are independent of the number of
bivalents beyond the final continuation, since the comparisons
only use the ordinary parts and the physical apex. At a P either
ordinary sibling suffices for the crossing.

The retained tree has at most k introducing nodes, including
all its leaves, and at most \(k-1\) branching nodes. Hence after
bounding its unary nonintroducing stretches it has \(O_r(k)\)
nodes in total. The sum of q is its number of edges and the sum
of j is k, proving the claimed order estimate in a 2-connected
block. In particular no end-incidence choices on the unary
stretches are needed, since the contradiction there is already
a physical cycle, independent of any outside passage.

For connected graphs sum over the chain of blocks between
s and t. A bivalent off the two ports in a nonbridge block or a
joint of consecutive bridges costs a distinct spare, either there
or in an off-chain branch at that site. A branch with no spare
inside would violate N on restoring the attachment and pruning
it if a leaf. Thus there are at most k nonordinary blocks and
at most k such bridge joints. Ordinary nonbridge blocks number
\(O_r(1)\) by summing unit changes after freezing the end blocks.
The total number of bridges is then \(O_r(k+1)\). Each block
itself fails the fixed-incidence run by lifting with fixed passages
elsewhere, so summing the estimates proves the claim.

The same uniform implication holds with order at most N, since
failure of the ratio bound would force \(N=\infty\). This is
a written deduction using the same computer-assisted dependencies
as consecutive.md. It yields no effective \(C_r\), prescribed
incidences, location of the interval or unrestricted theorem.
The direct ordinary-link plus parallel_passage.md argument also
gives the ratio statement with fewer dependencies.

## Removing adjacent R with bare spokes without N

In a uniformly bounded chain one may also count an adjacent R
whose moving graph \(F=R-x\) has transfer-price differences of
gcd one or two. Indeed a positive density of these nodes would
give a single fixed type of positive density. If A is its
finite set of total transfer prices and \(h\in\{1,2\}\) is this
gcd, there are two sums of the same fixed number b of elements
of A differing by h, by Bézout applied to differences. Group
consecutive occurrences in b's, retaining every intervening
node with fixed baseline transfer. Each group is a single
transition with a change of h, and it has a crossing on its
shorter choice within the first indicated R. The group
interfaces may share a pole, which was allowed above. The
total weight over all groups is still at most linear, so
positive density is impossible by the same selection result.

In particular count any adjacent R whose off-chain links
are all bare. Every internal bivalent of \(F\) is then
adjacent to x in the physical graph. No two such sites can be
joined by a path of length two or six in F. By the d=0 case
of clean_strands.md the terminal lengths cannot all agree
modulo an integer greater than two, since F is 2-connected
and hence is not a path. Thus the preceding gcd test applies.

**Corollary without N.** A dyadic-free reduced physical chain
introducing no bivalent, of bounded node orders and with all
off-chain links bare, has bounded length. Otherwise the above
argument leaves a growing subchain consisting only of alternating
P and S, with P crossings of cost one and S displacements one
or two. A displacement two between consecutive P crossings
gives a square. Two consecutive displacements one between
three P crossings give a square using the outer crossings.
This proves the bound. More generally on a uniformly bounded
chain of the stated ordinary form, a growing run after all
counted nodes are removed must have nonbare decorations at
P or at the common pole x of adjacent R nodes with bounded
gaps. There is no unconditional claim here that such decorated
chains are impossible.

## Why many options solely on the crossings do not suffice

The last caveat has a genuine arithmetic issue. For each fixed
r there are indefinitely long physical ladders, with successive
crossings at displacement two, every crossing offering a full
run of \(r+1\) consecutive positive prices, all prices bounded
in terms of r, and no dyadic cycle. Their crossing interiors
have many bivalents. This supplies a counterexample to using
only a bounded consecutive menu for the crossings in place
of power or other location information. It does not give a
counterexample with ordinary links or to Erdős #64.

Here is a finite existence proof. Put \(M=2^k-1\) with k
sufficiently large in terms of r and
\(H=\{2^a\bmod M:a\ge0\}\), of size at most k. There is
a subset A of the residues with the following property.
For each residue i there exists c modulo M with
\[
          i-c\in A,\qquad
          i+c+u\notin A+H \quad(0\le u\le r).
\]
Indeed choose A by independent Bernoulli variables of parameter
\(1/k\). For fixed i, exclude at most \((r+1)k\) candidates c
such that \(2c+u\in H\) for some u, using oddness of M.
Each remaining candidate requires one specified site in A and
at most \((r+1)k\) different other sites out, so succeeds with
probability at least \(k^{-1}(1-1/k)^{(r+1)k}=\Omega_r(1/k)\).
Each candidate uses at most \(1+(r+1)k\) variables, and any
one variable is used by at most that many candidates since the
equations defining the variables have coefficient \(1\) or
\(-1\) on c. Greedy selection gives \(\Omega_r(M/k^2)\)
independent candidates. Failure for i has probability at most
\(\exp(-\Omega_r(M/k^3))\). A union bound over i proves the
assertion.

Fix one such \(c_i\) for each residue and use the same choices
periodically. Take positive representatives large enough that
\([4c_i,4c_i+2r]\) misses all powers of two. This is possible
by choosing them all inside one sufficiently wide gap after
scaling by four. On two unit rails use all integer columns i,
truncated to any finite number. At column i connect the rail
sites by private internally disjoint paths of lengths
\(2c_i,2c_i+1,\ldots,2c_i+r\). This is a simple graph.
A cycle using two paths of one column is local and excluded
by the chosen representatives. Every other cycle uses exactly
two crossings in different columns i and j. Indeed every
cut between consecutive columns in its span must use both
rail edges crossing that cut, saturating both sites at each
intermediate column. If such a cycle is even its half length is
\[
                j-i+c_i+c_j+u,\qquad 0\le u\le r .
\]
Its residue is the difference of \(j+c_j+u\notin A+H\) and
\(i-c_i\in A\). Hence it misses H and cannot be a dyadic.
The obstruction persists for any prescribed fixed menu width.
