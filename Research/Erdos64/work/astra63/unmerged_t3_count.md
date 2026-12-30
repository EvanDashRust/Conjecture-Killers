# Many real deleted labels from one successful fold per rung

30 December 2026 UTC. Written transfer using the
[folded T3 estimate](folded_t3_count.md), its
[distinct-gain test](batch_gains.md), and the cited extraction.
The argument works at every dyadic rung scale. It does not presume a
raw interval or any comparison between minima in different classes.

## Statement

Use the embedded one-apex count with loss \(A L^{200}\), for an
absolute \(A\ge1\).
That is, under the hypotheses in
[the embedded matching test](t3_positive_matching.md#1-hypotheses-inherited-under-refolding),
with one dyadic-free common apex allowed to stand for several
original physical labels, the maximum m of the terminal menu R
satisfies
\[
                       m\le A L^{200}(|3R-R|+d) .              \tag{1}
\]
Only one successful common-apex comparison at a time is required.
The proof below also works with any fixed exponent
\(a\ge200\) in (1), replacing 250 below by \(a+50\).

Take a simple physical dyadic-free graph X of order below the
one-defect minimum N. Let Y be h **real** sites in X. In
\(U=X-Y\) let d count the exceptions, including distinct connected
roots \(s,t\). All other U sites have their full ambient stars in X,
and satisfy T3 there, meaning every nonempty set of those sites with
at least three sites in its ambient complement has at least three
distinct ambient neighbors outside it. A 3-connected ambient graph
with the omitted incidences marked suffices. Let \(\mu\) bound the
length of every simple path in U. Take L sufficiently large with
\(2^L\ge8(2+\mu)\).
Thus the logarithm of the folded estimate is at most \(L+1\),
absorbing this change into A.

Write m for the longest \(s,t\) path length in U, K for its savings
set including zero, and \(q=|3K-K|-1\). Then
\[
                        m\le L^{250}(q+d+h+1).                 \tag{2}
\]
None of the labels in Y is used in a terminal path counted by K.
No identification of all Y in X is assumed safe.

## Extraction with unmerged original labels

Suppose (2) fails. Use the
[positive matching extraction](positive_matching.md), with
[the raw-free small matching argument](t3_positive_matching.md#2-excluding-a-small-matching).
Here are the modifications for several initial labels.

1. The initial charges for chord ends, exceptional components and
   components full in U use U alone. The greedy five-foot step is
   also unchanged. Each remaining component has at most four fresh
   feet and is incident to Y, since otherwise it would be full in
   U. If none remain, the small matching contradiction below still
   applies. Include **all** of Y when forming any temporary label
   set. The initial label count is \(O(L(q+d+h+1))\).
2. In a component test fold all its label incidences at one fresh
   vertex, retaining the ordinary feet. In a short interval test
   do the same for the entire interval and the chosen components.
   In either test, omitting all but at most twenty P sites gives
   strict order slack. A failed fold opens to a power path between
   two distinct true labels. Its open interior is in U and it has
   at most \(\mu+2\) edges. With h' labels the bound of \(2Lh'\)
   failures still applies to every family with private interiors.
   At each price the projection is simple, and a dyadic there would
   lift since the price is a common power. A subgraph of minimum
   three in this projection is forbidden by the one-defect minimum.
3. Every successful fold keeps all inward incidences. Thus T3
   licenses the same two-label restoration at each nontrivial
   hanging component as in the embedded matching argument. That
   argument uses one folded graph at a time. The direct edges from
   a short interval to labels may meet different members of Y.
   Two such edges at one site give a failed fold and are already
   counted. If \(h=0\), the path labels still include both roots.
   Each use of T3 on an interval or a component also misses the
   other P sites.
4. The matched-pair order, remote-contact charges, proper prices
   and binning use U alone apart from the separate label folds.
   The same estimates apply with \(q+d+h+1\) in the denominator
   of the lower bound for the common scale.

In particular we obtain at least \(m/L^{15}\) records, all assigned
to one common bisection depth. They use distinct connected components
off P with disjoint fresh contact hulls at each side of their node,
ordered oppositely in the direction along P. Each component together
with its two through four fresh feet and **one fresh apex** carrying
all its other label contacts is a successful fold of order below N.
It meets (1)'s embedded hypotheses with only the fresh feet as
exceptions. Its nonapex graph is an actual subgraph of U. For any
opposite fresh pair the through maximum there lies in
\([D/2,6D]\), where
\[
             D\ \ge\ m/(L^{10}(q+d+h+1))\ >\ L^{240}.          \tag{3}
\]
For a substituted path only this nonapex graph is used.

## Signed count, including the first record in every node

At a node I use for each record i its **outermost** fresh pair.
Write \(b_i\) for the span along P and \(R_i\) for the full
nonapex menu between the pair in this record's successful fold.
All its actual passages can be substituted in P, since the
additional fresh feet lie inside the skipped interval and there
is no further meeting with P. If \(K_I\) denotes the local savings
at I, using just the components assigned there and including zero,
then
\[
               2b_i-(3R_i-R_i)\ \subseteq\ 3K_I-K_I .
\]
By (1), (3) and the inherited bound \(\mu\), this translate has
at least \(D/(2A L^{200})-4\) elements. They are all in
\([2b_i-18D,2b_i+6D]\).

The \(b_i\) decrease by at least two per record in node order.
Starting with its first record use every \(20D\)-th record of
each nonempty node, whether or not they lie in the same ladder.
Their displayed ranges are disjoint. With \(n_I\) records,
\[
 |3K_I-K_I|-1
 \ \ge\ \lceil n_I/(20D)\rceil\bigl(D/(2A L^{200})-5\bigr)
 \ \ge\ n_I/(60A L^{200}).
\]
In particular this costs no extra term even for a node with fewer
than \(20D\) records.

The distinct nodes have disjoint intervals on P and disjoint
component interiors. Thus the sum of their savings sets is in K by
simultaneous substitution, taking the unmodified path between nodes.
The signed sets add in \(3K-K\), so elementary sumset addition gives
\[
              q\ \ge\ \sum_I (|3K_I-K_I|-1)
                    \ \ge\ m/(60A L^{215}),
\]
contrary to the failure of (2). Only at the arithmetic counting
step were several prices from the same record used. No physical
path visits one record twice. This proves the transfer.

See the [arithmetic checks](check_ancestral_signatures.py) with
[receipt](check_ancestral_signatures.txt) for the signed translation
and the spacing on finite input ranges. These are separate from
the written argument.
