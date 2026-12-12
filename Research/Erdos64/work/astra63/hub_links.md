# High-degree sites with bounded socket sets

A site is a connected induced part of a finite simple graph.
A link joins different sites, and its endpoint in each site
is its socket there. Assume at most one link between two sites.
A quotient path or cycle counts links. A physical path or cycle
counts actual edges. All are simple. A dyadic cycle has physical
length a power of two at least four.

**Theorem.** Fix positive integers \(W,P\). Suppose there are
at most \(P\) distinct sockets per site, with any multiplicities,
and at each site for every two distinct sockets the internal
simple path lengths include a set \(L\) satisfying
\[
  1\le a=\min L,\qquad 2a\le\max L\le 2W,\qquad
                \gcd_{\ell\in L}(\ell-a)=1 .
\]
For some \(T,\delta>0\) depending only on these two parameters,
every nonempty quotient of girth at least \(T\) with
\[
                 \sum_v(3-\deg(v))_+\le\delta u
\]
on its \(u\) sites forces a physical dyadic cycle. There is
**no upper degree bound, order bound, or site size bound**.
Starting with quotient minimum degree three, deleting at most
\(\delta u/2\) links while keeping the sites suffices if it
brings the quotient girth up to \(T\).

We use [physical switching](menu_switches.md) only at the
end. The reduction to bounded degree also works for other
menus. Its extra ingredient is [Liu and Montgomery, *A solution
to Erdős and Hajnal's odd cycle problem*, Theorem 1.1](https://rhmontgomery.warwick.ac.uk/papers/22oddcycleproblem.pdf)
(September 19, 2022 version, pp. 2–3). In a simple graph of
sufficiently large average degree \(d\), every even integer
in \([(\log l)^8,l]\) is a cycle length for some
\(l\ge d/(10\log^{12}d)\).

## Packing paths of a given number of links

Suppose a nonempty finite set \(S\) of positive path lengths
has gcd a power of two, including one. Then there exists
\(K_S\) such that in any simple graph of average degree
at least \(K_S\) there is a cycle of some length \(m\)
for which a sum of \(m\) elements of \(S\), with repetition,
is dyadic.

In fact divide by the gcd. For a singleton the reduced set
is \(\{1\}\) and the long interval of even lengths contains
a dyadic. Otherwise let \(a<b\) be the extreme reduced
values, and \(g\) the gcd of differences, so \((a,g)=1\).
For all sufficiently large \(m\) every integer congruent
to \(ma\bmod g\) between \(ma+C\) and \(mb-C\) occurs as
a sum, for a fixed \(C\). Indeed subtract \(a\), divide by
\(g\), and use the [interval argument](menu_switches.md#an-interval-from-independently-varied-turns).
There is a subinterval missing only bounded total width in
the normalized range, and all generated lengths are within
that range. For sufficiently large \(l\), choose a dyadic \(D\)
in \([al/4,al/2]\). Then
\[
                    (D+C)/b\le m\le (D-C)/a
\]
is an interval of length tending to infinity within
\([(\log l)^8,l]\). Choose \(m\) even with \(ma\equiv D\bmod g\).
This is possible since if \(g\) is even the residue is
already even, and if odd one can change parity. Apply the
quoted theorem, then restore the power-of-two multiplier.

Fix an integer \(h\ge2\) with quotient girth greater than
\(2h\), and a set \(X\) of hub sites. Consider quotient paths
of exactly \(h\) links between two different hubs, with
pairwise disjoint interiors off the hubs. At each endpoint
use just the actual socket, with no turn inside the hub.
Suppose each path has available between these sockets a set
\(S\subseteq[1,M]\) of physical lengths whose gcd is a power
of two, with interiors inside its interior sites. The sets
may vary. In a dyadic-free graph such a family has at most
\[
                         K(M)P|X|
\]
members for a constant \(K(M)\) only depending on \(M\).

Indeed use all the individual hub sockets as vertices,
and one edge per path. Parallel edges are impossible even
on the hub **sites**, since two such quotient paths would
give a cycle of length \(2h\). Color by \(S\) and apply
the preceding argument separately for each color, taking
\(K(M)=1+\sum_S K_S\) over the indicated sets. A cycle on
sockets lifts simply because all path interiors use private
sites outside the hubs. Distinct sockets of the same hub
are different physical vertices, and the lift traverses
no internal hub edge. The prescribed sum uses independent
choices on the different paths. This proves the count.

In the theorem, when \(h\) is a power of two the hypothesis
on \(S\) is automatic with \(M=(1+2W)h\). If every internal
turn has coincident sockets, take \(S=\{h\}\). Otherwise
vary just one nontrivial turn and fix all others at their
minima. The differences then have gcd one. For this
step alone even a power of two as gcd of differences
suffices. The numerical ratio of extreme costs is unused.

## The quotient with the hubs removed

Assume the physical graph is dyadic-free. Put
\[
 C_0=P\sum_{j=1}^{13}2^j K((1+2W)2^j),\quad
 p=\lceil 2^{28}(1+C_0)\rceil,\quad
 \delta=2^{-p-26}.
\]
Choose integer \(T\ge\max(2^{60}W^3,1024W(p+1))\).
Keep an inclusion-minimal set of quotient edges preserving
degree at least three at all sites originally of degree
at least three. This gives at most \(3u\) edges, each
needed at one such site of current degree three. Choose a
threshold \(D\) from \(2^2,\ldots,2^{p+1}\) such that the
set \(X\) of sites above it has \(D|X|\le12u/p\), by summing
the thresholds below each degree. In the induced residual
quotient \(F\) off \(X\), mark all sites that lost an edge
to \(X\).

For each \(j=1,\ldots,13\) take a maximal family as above
with \(h=2^j\). Let \(B\) consist of all their interior sites
and the sites of \(F\) of degree below three in the original quotient, before any
edge or hub removal.
Then
\[
             D|B|\le D(C_0|X|+\delta u)<2^{-23}u.
\]
Each site off \(B\) has lost at most one edge by the \(h=2\)
packing, so has degree at least two in \(F\), and at least
three if unmarked. For \(i=1,\ldots,12\) put \(r_i=2^i-1\).
There is no path in \(F-B\) of \(2r_i\) links between
marks. Their two lost edges give another path for the
\(j=i+1\) packing, or a quotient cycle shorter than \(T\)
if the hubs agree.

These are precisely the hypotheses of the [twelve-radius
entropy estimate](explicit_girth.md#removing-hubs-and-boundary-vertices).
For clarity, take the stationary nonbacktracking walk on
\(F\), reversing at leaves, and condition on the event that
the time-zero site is marked and the window of radius 4095
avoids \(B\). There are edges since almost all sites are
off \(B\). Each negative time \(-r_i\) forces a unique
continuation edge given the prefix, since two choices would
give the forbidden path between marks by girth. By reversal
symmetry and the same exclusion at least half the conditional
probability is at unmarked sites at each such time. The
conditional log likelihood ratio therefore costs at least
six bits in expectation, giving probability at most \(1/64\).
By stationarity, the union bound for hitting \(B\) and the
degree sum bound \(6u\), we get
\[
 \sum_{v\in F}(3-\deg_F(v))_+
       \le 3u/64+4097D|B|<0.054|V(F)|,
\]
using \(|V(F)|>0.99u\). Apply the [bounded degree
conclusion](menu_switches.md#a-sufficient-degree-condition)
to \(F\), since \(D\le2^{T/(1024W)}\).
This proves the theorem.

In particular a dyadic-free graph with such sites and quotient
minimum degree three has a family of more than
\(\delta u/(2T)\) edge-disjoint quotient cycles shorter than
\(T\). Delete the links of a maximal such family and use the
theorem. The cycles in this packing need not be dyadic, and
the lifts need not be vertex-disjoint. Existence of a partition
with the required turns and sufficiently high quotient girth
in a general minimum graph remains open.
