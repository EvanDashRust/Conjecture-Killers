# Disjoint paths leaving long perimeters

All graphs are finite and simple. Length counts edges of
simple paths and cycles. A dyadic cycle has length a power
of two at least four. Use the [one-defect minimum](terminal_comparison.md)
\(N\), allowing infinity.

**Theorem.** For every positive integer \(r\) there exist
\(M\) and \(c>0\) as follows. In a dyadic-free graph \(G\)
with a nonempty vertex-disjoint family of cycles of lengths
at least \(M\), let \(P\) be the union of their vertex sets
and \(m=|P|\). Assume \(N>M\) and that at most \(cm\) sites
of \(G\) have degree below three. Then there
are at least \(cm\) pairwise vertex-disjoint paths of length
\(r\), each starting at a different site of degree exactly
two in \(G[P]\), with **every other site outside \(P\)**.

In particular this holds for every long cycle of either
parity in a sufficiently large graph attaining \(N\).
There is no upper degree or order ratio assumption. A
start site is chordless and has no edge to any other
cycle of the family. The conclusion also applies when
\(m\) is negligible compared with \(|V(G)|\). The
constant \(c\) can depend on \(r\). The proof does not
give a uniform positive proportion for \(r\) growing.

Here is a stronger constraint on all possible exterior
connections simultaneously. We first state the finite
comparison assumptions explicitly to make the dependence
on \(N\) clear.

## Adding sites of low total deficiency

For an integer \(b\) the tests used are these.

1. No nonempty dyadic-free graph of order at most \(b\)
   with minimum degree at least two and at most one bivalent
   becomes a subgraph of \(G\) after deleting at most two
   vertices.
2. Every 2-connected subgraph of \(G\) of order at most
   \(b\), with any two designated vertices and all others
   of degree at least three in the subgraph, has path
   lengths between the designated pair of maximum at least
   twice minimum plus two, and gcd one of their differences.

These pass to all subgraphs, so the local tests in
[line exclusion](no_lines.md) are available in each
nonbridge block at the same bound. They hold if \(N>b\)
by minimality and the [two-link comparison](two_link_sites.md#the-density-bound-on-each-cycle),
which uses the computer-assisted margin. The explicit
test version does not require the comparison calculation.

Fix \(K\ge1\). For some integer \(M\) and \(\delta>0\),
if the cycles have length at least \(M\) and the tests
hold through order \(M\), every induced subgraph
\(F=G[P\cup S]\) with \(S\) outside \(P\) and
\(|S|\le Km\) has at least \(\delta m\) vertices of
degree below three in \(F\). There is no restriction
on deficient sites elsewhere.

Suppose to the contrary that such \(F\)'s exist with
\(o(m)\) deficient sites, the minimum cycle length and
test order tending to infinity. We can discard whole
components of \(F\) not meeting \(P\). Thus there are
\(o(m)\) components. Use the ordinary block-cut forest,
counting bridges as blocks. There are \(o(m)\) leaf
blocks. Indeed each leaf block below any fixed order
bound must contain a non-cut site deficient in \(F\),
either by its being a bridge or by test 1 applied
without changes to the leaf block. These witnesses are
distinct, and the sum of all block orders is at most
\(2(K+1)m\), so large leaf blocks are few. By the tree
degree sum the total degree of all branching nodes of
the block-cut forest is \(o(m)\) as well.

Each prescribed cycle is wholly contained in one
nonbridge block. There are \(o(m)\) blocks containing
these cycles, since the cycles are long. Their total
number of cut vertices, counted once per block, is
\(o(m)\) by the branching estimate. Thus their total
number of bivalents within the blocks is \(o(m)\)
since all non-cut bivalents are deficient in \(F\).
Discard those of these blocks with bivalent proportion
greater than a sufficiently slowly vanishing threshold.
This discards \(o(m)\) vertices counted with multiplicity,
hence at most \(o(m)\) prescribed cycle sites. The
remaining blocks carry \(m-o(m)\) prescribed sites
and have total order at most \(2(K+1)m\). Some block
contains disjoint prescribed cycles covering a fixed
positive fraction of its order. Its order diverges,
the bivalent proportion vanishes and both local tests
hold at each fixed bound eventually. This contradicts
[line exclusion](no_lines.md), proving the assertion.

## A single set resisting every exterior completion

For \(U\subseteq V(G)\setminus P\) put
\[
                  f(U)=|\{u\in U:\deg_{G[P\cup U]}u<3\}|.
\]
For every fixed \(K\ge1\) there are constants \(M,\lambda\)
and \(\rho>0\) such that, under the same cycle length
and test assumptions, some set \(A\) of at least
\(\rho m\) sites of degree two in \(G[P]\) satisfies
\[
              |N_G(U)\cap A|\ \le\ |U|/K+\lambda f(U)
                    \qquad\text{for every }U\subseteq V(G)\setminus P .
                                                               \tag{1}
\]
Here \(N_G(U)\) means the set of neighbors of sites of \(U\).
In particular **any** collection of whole outside components
containing only sites of degree at least three in \(G\)
and reaching \(j\) different sites of \(A\) has order at
least \(Kj\). More generally, a neighbor of a site in \(A\)
cannot belong to any exterior set of fewer than \(K\) vertices
each of degree at least three after restoring the perimeter.
For \(K>1\), no outside neighbor of \(A\) has as many as
three neighbors in \(P\).

Indeed let \(T\) be all degree-two sites of \(G[P]\).
Use the preceding assertion with \(K\) and take
\(\lambda\ge2/\delta\). Choose \(S\) maximizing
\[
                |N_G(S)\cap T|-|S|/K-\lambda f(S)
\]
among all exterior sets. The empty set gives zero, so
\(|S|\le Km\) and \(f(S)\le\delta m/2\). The degree
deficiencies of \(G[P\cup S]\) are precisely those
counted by \(f(S)\) and the sites in
\(A=T\setminus N_G(S)\). Hence \(|A|\ge\delta m/2\).
Compare \(S\) with \(S\cup U\) and use
\(f(S\cup U)\le f(S)+f(U)\), since adding sites cannot
lower the retained degrees. This gives (1).

## Long simple paths from the exposed sites

We give the argument for arbitrary maximum degree.
Set \(b_r=(1+3r)^r\), take \(K=2b_r\) in (1), and
write \(Z\) for all sites outside \(P\) of degree less
than three in \(G\). For any subset \(A'\subseteq A\)
choose a maximal vertex-disjoint family of length-\(r\)
paths from \(A'\) with all later sites off \(P\), say
\(q\) paths. Let \(X\) be \(Z\) together with all exterior
sites of the paths. Thus \(|X|\le |Z|+rq\).

For every unused \(a\in A'\) **of degree at least three
in \(G\)** choose an outside neighbor \(y\). If it lies
in \(X\), it is already available. Otherwise let \(D\)
be its component in \(G-(P\cup X)\). No simple path
starting at \(y\) in \(D\) has length \(r-1\), since
prepending \(a\) would contradict maximality. This case
is empty for \(r=1\). A depth-first tree in \(D\)
rooted at \(y\) therefore has depth less than \(r-1\).
We can retain a set \(R_a\) of at most \(b_r\) sites of
\(D\), including \(y\), such that all its sites have
degree at least three in \(G[P\cup X\cup R_a]\).

To see this, start with just \(y\), keeping an ancestor-closed
set in the depth-first tree. Process retained sites in
increasing depth, choosing at each site any three of its
neighbors in \(G\). Such neighbors exist since \(Z\)
is excluded. All neighbors in \(D\) are ancestors or
descendants by the depth-first property. For any chosen
descendant add its entire tree path from the processed
site. Thus all new sites are deeper, and the chosen
neighbors are present by the end, including all that
lie in \(P\cup X\). Each depth step multiplies the
current count by at most \(1+3r\), proving the bound.

Let \(t\) count the unused sites of \(A'\) of degree
at least three in \(G\). Take \(U\) to be \(X\) and
all the sets \(R_a\), allowing arbitrary overlaps.
All \(t\) sites have neighbors in \(U\), while
\(|U|\le |X|+b_rt\) and \(f(U)\le |X|\).
Consequently (1) gives
\[
                  t\le t/2+(\lambda+1/K)(|Z|+rq).
\]
This even bounds the number left over in a maximal
family for **each** choice of \(A'\).

For \(A'=A\), let \(z\) count all sites of degree
below three in \(G\), including those on \(P\).
With \(D=2(\lambda+1/K)\) this implies
\[
                   \rho m\le (1+Dr)q+(1+D)z .
\]
Take any \(c>0\) with \(c(2+D+Dr)<\rho\). For \(z\le cm\)
we obtain \(q\ge cm\). This proves the theorem, and also
its explicit-test version.
