# Concentration at a common pair of actual outside vertices

Work in finite simple dyadic-free X of order at most N, the
[one-defect minimum](terminal_comparison.md). Mark any Z containing
all sites of degree below three. Use P and R as in
[low density](low_density.md). Thus P counts disjoint two-contact
interiors off Z with a path longer than a fixed w. A weak record
has a connected U off Z, outside neighbors exactly x,y,z, one or
two incidences at x and one each at y,z from different sites p,q.
Keep the edges touching U and identify y,z. The result must remain
dyadic-free. The supports \(U\cup\{x\}\) of a system are mutually
disjoint off Z, and avoid all its labels y,z.

**Theorem.** In the density bounds one can require high multiplicity
of an **unordered pair of labels together**, at one size scale.
Precisely let \(L\) be the largest number of edges on a simple path
inside U and let \(T=2^{\lfloor\log_2 L\rfloor}\).
For fixed integers \(w,D\ge1\) choose a sufficiently large fixed
threshold W. Only count records with \(L>W\), and with no connected
two-contact interior inside U containing a path longer than w.
For this latter test count the two neighbors in X, wherever they
are. Require every pair occurring at scale T to occur there at
least
\[
                         \lceil D T^\nu\rceil
\]
times in the system, where one can take \(\nu=10^{-6}\).
Let S be the maximum number of records in such a system. Then
for \(n=|X|\), and **every** packing of at most h disjoint paths
of total order m,
\[
             n\le C(1+|Z|+P+S),\qquad
             m\le C(h+|Z|+P+S).                              \tag{1}
\]
C can depend on all fixed parameters. T3 off Z bounds P by one.
The result uses earlier computer-assisted and asymptotic inputs.
It neither assumes that all repeated records have the same
spectrum nor infers simultaneous use of those records through a
shared label.

## The projection to actual labels

First forget all multiplicity requirements. For a record passing
the two-contact exclusion, retain \(X[U]\). When x has two
incidences, append x with both edges and write \(a=x\). When
x has one, omit x and let a be its neighbor in U. Denote this
graph by B. For large W the three sites a,p,q are distinct,
each of degree at least two in B, and all others have degree
at least three. Indeed possible coincidence requires one x
incidence and \(a=p\) or \(a=q\). The components of \(U-a\)
would then be behind at most two sites, both necessary by the
one-defect test, contradicting the long path in U. The order
of B is strictly below N.

Write b for the largest price of a passage from y to z via
B, using the two actual label edges, and d for its minimum.
We have
\[
      c\sqrt T\le b\le 4T+4,\qquad b\ge (2+\delta)d-O(1).
                                                               \tag{2}
\]
For the first lower bound use [the median block and spoke
argument](low_density.md#the-central-block-of-a-weak-record)
with threshold w. Each spoke has bounded order depending on w
by the two-contact exclusion. The median block contains a path
of length at least \(L-O_w(1)\), since a simple path visits the
block in one section. Its circumference is at least \(c'\sqrt T\)
by [the elementary vine](vine_triples.md#a-vine-and-the-path-intervals-it-omits).
Two disjoint links from the p,q sockets to a longest cycle,
allowing trivial links, and its longer arc realize a passage
of length at least half this circumference. The spokes are
separate. The upper bound follows by cutting at x if present.
For the second inequality apply the [damaged detour margin](damaged_margin.md)
to B with terminals p,q, at most one extra bivalent, and
restore the two label edges.

Each menu contains a [unit step](spare_unit.md) and at least
\(b/F(b)\) distinct prices by [the count](length_growth.md)
and [rank refinement](length_rank.md), where
\[
              F(b)=\exp(C_0\sqrt{\log(2b)\log\log(4b)})
\]
for large enough absolute \(C_0\). Apply the count to B
and absorb its at most three low sites, increasing the
constant factor. Allow x inside these passages if present.

Split records of scale T by dyadic floor H of b. Make a simple
graph on the labels, with one representative per unordered pair
in this class. Any simple cycle of r edges in it gives independent
passages. Their supports are private and miss every label, so
**all** choices lift to physical simple cycles in X. By (2)
the maximum total price M exceeds twice the minimum total price
by \(\Omega(M)\) for large W, and \(M\ge rH\).
By [the integer amplification lemma](menu_amplification.md)
the total endpoint loss is at most \(O(H F(2H)\log(2H))\).
Therefore
\[
                     r\le C_1 F(2H)\log(2H).                 \tag{3}
\]
Otherwise the resulting integer interval has right end greater
than twice its left end and contains a dyadic.

An endpoint of a longest path in any subgraph has degree at
most the maximum of one and the circumference bound, by joining
back to the earliest of its distinct neighbors along that path.
So the number of edges on any label subset of size v at this H
is \(O(vF(2H)\log(2H))\). Sum over \(O(\log T)\) floors. Even
before using a multiplicity hypothesis, for every such system
at scale T
\[
 \#\{\text{different pairs on the subset}\}
          \le C_2 v F(8T+8)\log^2(2T)=v T^{o(1)}.            \tag{4}
\]
In particular a family incident to many distinct neighbors
cannot substitute for repeated pairs at this scale. If some
records are discarded, use (4) on any remaining subset.

## The density charge

Use the [polynomial scale form](low_density.md#polynomial-variant-of-the-same-scale-conclusion)
at threshold W and any \(D_0\ge1\). Its P term, counting paths
longer than W in two-contact interiors, is at most the P in (1).
Its system has minimum per-label multiplicity at least
\(D_0 T^\mu\) at scale T with \(\mu=10^{-5}/4>\nu\).
In a system maximizing that term let \(s_T\) be its number of
records at T. It uses at most \(2s_T/(D_0T^\mu)\) distinct
labels at T. First discard records containing a forbidden
two-contact interior. At most P are lost **in total**, choosing
one such interior per discarded record.

Now discard each pair remaining fewer than \(\lceil DT^\nu\rceil\)
times at its scale. By (4) this costs at most
\(O_D(s_T T^{\nu-\mu+o(1)})\), at most \(s_T/2\) after choosing W
large enough. This choice uses w, the physical constants and D,
independent of the density constant at the larger W. All
survivors count toward S. Thus \(\sum s_T\le2(P+S)\),
proving (1). The same proof allows the pair repetitions to
be required separately according to any fixed intrinsic
classification with \(T^{o(1)}\) possible types at scale T.
One can for instance synchronize any fixed number of dyadic
price indices, or specify the same type of x attachment.
The multiplicity lower bound is a power of T, not a power of n.

With T3 off Z, a two-contact interior avoiding Z could only
omit its two exterior neighbors, so \(P\le1\) and the P term
can be absorbed into the constant in the order bound, or
into h for nonempty packings. When \(n\to\infty\), \(|Z|=o(n)\)
and \(P=o(n)\), (1) gives linearly many records and a positive
density of them can also have bounded order. To preserve
multiplicity in this last conclusion apply (1) first with
\(4D\). Discard at most a quarter of the records by increasing
a fixed order cutoff, using disjointness. In each pair and
scale that now falls below \(\lceil DT^\nu\rceil\), the remaining
number is at most the number discarded there. Discard those
remnants as well.

## The obstruction left by (3)

A simple cycle in the label graph needs distinct labels.
A pair carrying t parallel records in X may contribute only
two of these to a cycle that uses only those passages. The
interval argument above fails at r equal to two. A legitimate
way forward must either force complementary prices for such
records or use the actual approaches through x. No length
computed by using a repeated y or z twice is counted here.
