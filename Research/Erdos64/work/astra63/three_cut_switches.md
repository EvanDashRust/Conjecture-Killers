# Prescribing a crossing at a cubic three-edge cut

Use the [one-defect minimum](terminal_comparison.md#exact-reduction),
with order, size and then preference for a bivalent vertex in
that order. Suppose its graph \(H\) is cubic, hence
[3-connected](serial_reassembly.md#the-branch-without-a-bivalent-vertex).
Let a three-edge cut split off two sides \(P,Q\) of more than
one vertex each. Its joins \(p_iq_i\), for \(1\le i\le3\), have
distinct ends on either side. In fact a repeated end could be
moved to the opposite side to obtain a cut of size at most two.

Index the three turns by the **omitted** join. For
\(\{i,j,k\}=\{1,2,3\}\), put
\[
 S_k=\{|A|: A\text{ is a simple }p_i,p_j\text{ path in }P\},
 \qquad
 T_k=\{|B|: B\text{ is a simple }q_i,q_j\text{ path in }Q\}.
\]
Lengths count edges. A path may visit the third marked site.
A set hits if it contains a power of two at least four. The
three sets \(S_k+T_k+2\) all miss, by physical closure in \(H\).

## The shift by two can be prescribed

* For **each** \(k\), \(S_k+T_k\) hits. Equivalently there is a cycle
  of length \(D+2\) through precisely the other two joins of this
  cut for some dyadic \(D\).
* At least two of the three \(S_k+T_k+1\) hit. If one misses,
  say that for \(k\), then **both** other indices have hits
  at both charges one and three.
* At least one uncharged hit in the first assertion has paths
  which do not **both** visit their respective omitted sites.
  For this last claim the index is free.

To prove the first assertion, contract joins \(i,j\) and subdivide
join \(k\) once. Each identified site has degree four and the
new subdivision site is the sole bivalent. There are no loops or
duplicate edges. The only possible duplication would come from
edges \(p_ip_j,q_iq_j\) together, giving a physical square.
The order drops by one. A forced dyadic cycle must switch shores.
Each switch uses either a surviving join path or an identified
site, and a simple cycle cannot use any one twice. The number of
switches is even, hence two. An identified site visited entirely
on one shore is not a switch. Both turn types involving the
subdivided join still pay two in total and lift to physical
cycles of the same length. This leaves exactly the asserted hit.

For the second assertion contract only join \(i\). This gives a
smaller graph and forces a charge-one hit on at least one of the
two turn types using \(i\). Varying \(i\) proves the count.
Now suppose the hit for turn \(k\) is absent. Contract join
\(i\) and subdivide join \(k\) once. This graph has the original
order and size, with a bivalent vertex, so the last tie-break
forces a dyadic. The possible charges on turns \(k,j,i\) are
respectively one, two and three. Only the last can hit. Exchange
\(i,j\) to obtain the other charge-three hit. For the last
assertion contract all three joins. The same square check applies.
The unused switch site is a single vertex, so it cannot occur
on both shore paths of the forced dyadic.

There is extra control in the missing charge-one case. If
\(S_k+T_k+1\) misses, the charge-one witnesses for turn \(j\)
can start at \(p_i\) by **either** prescribed edge in \(P\),
or at \(q_i\) by either prescribed edge in \(Q\). One edge
is prescribed at a time. Contract join \(i\) and delete the
other shore edge at the specified end. The identification
now has degree three and the other end of the deleted edge
is the only bivalent vertex. The smaller graph forces a
dyadic. It has to switch at the identification, and must
use join \(k\) since the hit for turn \(k\) was excluded.
Exchange \(i,j\) for the assertion on the other turn.

The first assertion needs neither the size nor the last
tie-break. In particular it holds for any order minimizer of
the one-defect problem **without** a defect, on any cut of
three independent edges, even if some degrees exceed three.

Here is a spectral test of that assertion. For each \(k\), there
must simultaneously be \(s\in S_k,t\in T_k\) with
\[
 \begin{gathered}
 D=s+t\text{ dyadic},\quad
 s-2\notin S_k,\quad t-2\notin T_k,\\
 s-1\notin S_k\ \text{or}\ t-1\notin T_k,\qquad
 2s-1\notin S_k\ \text{or}\ 2t-1\notin T_k .
 \end{gathered}
\]
Otherwise a physical winding has length \(D\) or \(2D\).
Thus, for example, a cut is excluded if for **one** matched turn
on **each** shore every length \(z\) with no predecessor
\(z-2\) in its spectrum has \(2z-1\) there. This suffices even
with arbitrarily many holes elsewhere in those spectra.

## Comparing different turns

Let \(M^{(h)}_{ab}\) indicate a hit in \(S_a+T_b+h\).
Thus \(M^{(2)}\) has zero diagonal. Fix \(k\) and let \(i,j\)
be the other indices.

* If \(T_k+2\) misses then, for each of \(h=1,2\), **every row**
  of \(M^{(h)}\) has a hit in column \(i\) or \(j\).
* If \(S_k+2\) misses, the transposed assertion holds.
* In particular if \(M^{(2)}_{ij}=0\), then **both**
  \(S_k+2\) and \(T_k+2\) hit. Unless there is a common index
  with these two hits, **all six off-diagonal entries** of
  \(M^{(2)}\) are one.

Indeed, for any desired row \(c\), write \(a,b\) for the other
two indices. Remove the three joins and put in
\[
                   p_aq_i,\quad p_aq_j,\quad p_bq_k .
\]
The graph has the original order and size, a high site \(p_a\)
and a unique bivalent site \(p_c\). For charge one also contract
the last join, strictly decreasing the order. Neither comparison
has parallel edges, as only the first two joins meet \(p_a\)
across the cut and neither meets \(q_k\). In either case a
dyadic must switch twice. A switch using both first joins at
\(p_a\) leaves a path in \(Q\) with charge two, impossible by
the premise. The other switches have exactly row \(c\), one
of the two claimed columns, and total charge \(h\). The
last assertion follows by applying the two row and column
conditions to the zeros at \((i,i),(i,j),(j,j)\).

A zero also transfers in the reverse direction at another
charge. If \(i\ne j\) and \(M^{(2)}_{ij}=0\), then
\(S_j+T_i\) hits. Replace the three joins by the matching
which transposes \(i,j\), contract the two joins at \(p_i,p_k\)
and subdivide the remaining join. The turns involving that
subdivision now have total charge two, with entries
\((i,j),(k,k)\) which both miss. The remaining turn is
\((j,i)\) at charge zero. The only possible parallel edges
after contraction come from the two old shores joining
the two identified sites. If present delete one duplicate,
leaving degree three at both sites. Every forced cycle in
this simple graph is still a cycle in the multigraph before
deletion and uses genuine old edges on the chosen shores.
Thus the same switch count applies.

The restrictions do not assert that the different forced
dyadics have the same exponent, or that their paths are
simultaneously disjoint. No exclusion of arbitrary large
three-edge shores follows here.
