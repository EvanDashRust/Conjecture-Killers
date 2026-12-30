# One joint charge for capped restorations, without an ambient length factor

30 December 2026 UTC. Written extension of the
[capped signed theorem](capped_decorations.md) to several
vertex-disjoint physical chambers with shared labels. The
logarithm can use only the terminal maxima of their **bare**
through cores. Even full arms containing arbitrarily many
ordinary bodies in series need no auxiliary maximum-price cap
in the circumference version.

## 1. Statement and the charge on unsupported sites

Take G simple and dyadic-free of order at most the one-defect
minimum N. Use the data of
[joint terminal counting](joint_failed_arms.md#1-statement).
Thus Y is a set of h real vertices. In each of a nonempty
family of mutually vertex-disjoint physical subgraphs \(U_i\)
there are two distinct connected roots and \(d_i\) marked
sites, including the roots and all sites in \(Y\cap U_i\).
Each unmarked site has degree at least three using the ordinary
edges in \(U_i\) and specified additional edges to Y. Each
edge is used just once at such a site. An additional edge is
never available for an ordinary terminal traversal.

Write \(m_i\) for the maximum ordinary terminal price, \(K_i\)
for the savings including zero, \(q_i=|3K_i-K_i|-1\), and
\(m_*=\max_i m_i\). Trim each \(U_i\) to its ordinary
two-terminal through core \(F_i\), keeping marks there and
marking the joints of discarded components containing a mark.
At most \(d_i\) marks are needed since each discarded component
touching the core has one joint. The ordinary terminal menus
are unchanged.

At each still unmarked bivalent of \(F_i\), use a direct
additional edge to Y if possible. Otherwise one can use a
whole attached component with all its incidences to that base
and its specified additional incidences to Y. Such a component
must see Y, since otherwise retaining just the joint and pruning
a possible joint leaf contradicts the one-defect test. In this
step all sites except the base and the outside labels are
unmarked. The extra directions at the bivalent guarantee at
least one of the stated options. Work with either cap:

* price M, requiring that every simple passage from the base
  to a label in the selected attachment, using just one final
  label incidence, has at most M edges. Set \(A=1+M\).
* circumference below \(B\ge4\) on the **open interior** of
  the selected attachment. Set \(A=B\log(2B)\).

Direct edges qualify in both cases (take \(M\ge1\)). Let \(z_i\)
count the remaining bivalent sites without **any** choice
obeying the required cap. Mark these sites, dropping all their
attachments. At every other required bivalent retain a single
qualifying attachment. In particular the number \(z_i\) counts
bases, never all components at one high base. Write
\[
                   S=A+\log_2(2+m_*).
\]
Then with an absolute unevaluated C,
\[
          \boxed{\displaystyle
          \sum_i m_i\le C S^{260}
                \left(h+\sum_i(q_i+d_i+z_i)\right).}           \tag{1}
\]
One may apply the bound to any nonempty subfamily with its
own label set and its own \(m_*\). In the circumference version
each counted site has a different private attached component
containing a cycle of length at least B off its base and all
labels. The price version similarly gives a different private
interior with a base-to-label price above M at each charge.
There is no inference that the same sites are charged by a
different cut or fail any test on raw body intervals.

## 2. A projection with a local logarithm

Keep only the selected through cores, their chosen decorations,
and all labels, retaining ordinary edges within the through
cores as such even when they touch Y. This is a physical
subgraph of G. Let Z be all current marks and Y, so that
\(|Z|\le h+\sum_i(d_i+z_i)\). All sites outside Z are full.
After deleting Z, any surviving cycle is either in one \(F_i\)
or wholly in one decorating interior. Indeed that interior can
meet the remainder only at its base. A cycle in \(F_i\) has
length at most \(2m_i\): in its block link the entrance and exit
to the cycle at distinct sites and use the longer arc.

In the price version, every decorating interior has circumference
at most \(2M\). To see this, give it its base and one temporary
vertex representing its outside ends, ignoring duplicated
incidences in this paragraph alone. Every path between these two
terminals has length at most M by unfolding the last edge.
Their return core includes the whole decorating interior.
Otherwise a side off the core has just a single joint. That
joint cannot be the base, since the connected open interior
still reaches the outside vertex after removing the base.
Likewise it cannot be the outside vertex. An internal joint
would give an actual smaller one-defect subgraph after pruning
the joint if it is a leaf. Thus the same block-cycle argument
applies. It gives a path through at least half of any given
internal cycle, with one end at the actual base and the other
at an actual Y label on restoring the last edge. No safe
simultaneous fold was presumed.

It follows that deleting Z leaves circumference below
\[
                 B_*=4+2m_*+2A .
\]
Apply the [local projection estimate](local_path_cut.md#2-a-self-bounding-projection-count)
to this retained graph, with Z as the initial set and all
components selected. For **every** enlarged label set \(H\supseteq Z\),
at most
\[
                       C' |H|\log(2B_*)                        \tag{2}
\]
power openings of length at least two between distinct H labels
can have pairwise disjoint open interiors outside H. Their
lengths can vary arbitrarily. A duplicate at an identified
vertex gives an opening of length two. The estimate is in
the actual graph, not the failed comparison. This use carries
the dependencies of the local projection estimate.

Take \(R=\max(2,\lceil C_0 A\rceil)\) as in
[the cap calculation](capped_decorations.md#2-a-scale-for-exactness-and-the-gcd)
and use \(J=\lceil C_2 S\rceil\), with \(C_2\) a sufficiently
large absolute constant. Then \(J\ge R\), and (2) is at most
\(2J|H|\). This same J works in the **common-apex** proof on
one actual through graph of maximum at most \(6m_*\), with
one apex and all the prescribed caps. In that proof take
\(B_*=4+12m_*+2A\), enlarging \(C_2\) if needed. The statement
of the common-apex bound thus holds there in the form
\[
                      m\le J^{200}(q+k+1) .                   \tag{3}
\]

Here are the checks for this substitution in the proof of
[the capped count](capped_decorations.md). Each local fold test
keeps all current marks as global labels for (2), even if
none is incident to the chosen component. Every tested support
misses them, since the marked components' feet were excluded
at the preliminary stage. In the common-apex test there are
only k marks and one initial label, absorbed by the preliminary
count. For the other powers used in the proof we have:

* the ordinary full-component count needs only the length of
  the local longest path by [linear signed counting](linear_signed_count.md);
* any tripod or single return to an old path label has price
  at most its actual path span by longestness, hence at most
  \(6m_*\);
* the high-modulus end tags have price at most
  \(16D^2+C_1D\), with \(D\le6m_*\), by the bare prefix
  and prescribed-decoration estimates in the actual rung.
  Their number of exponents is \(O(J)\).

The other uses of J are upper bounds on bisection depths and
on the cap R, or powers of J in the allowances. No part of the
proof needs the logarithm of a long path internal to a decoration
in addition to these quantities. In particular in the cycle cap
case the large-terminal exclusion in the common-apex test uses
only the given open circumference and the individual terminal
omission estimate.

## 3. The joint extraction

Write \(k_i=d_i+z_i,\ n=\sum_i m_i,\ Q=\sum_i(q_i+k_i)\).
Suppose \(h+Q<n/J^{260}\). Retain chambers with
\(q_i+k_i<m_i/J^{240}\), losing \(o(n)\) length, since the
others cost at most \(J^{240}Q\). The use of little-oh means
the indicated explicit powers of \(1/J\), or a constant
times them, as the absolute lower threshold on J increases.
In particular all retained \(m_i\) exceed \(J^{240}\).

Run [the joint matching proof](joint_failed_arms.md#3-obtaining-the-matches)
with two changes, the longer exact windows and the extra single-foot
test of [the capped extraction](capped_decorations.md#3-matching-after-removing-old-path-labels).
We include the losses to make clear why one charge suffices.
Keep the distinction between ordinary and specified additional
incidences. In particular a missing direction whose physical
endpoint happens to lie on the longest path is still an initial
label edge, and cannot be substituted in the ordinary path
spectrum. Every member of Y on that path was marked before any
selection.

In each retained chamber form the preliminary path labels and a
maximal positive pair matching. If chambers with fewer than
\(m_i/J^4\) matched records have total length at least \(n/4\),
work on those chambers. Take the union of Z, all their preliminary
labels and all feet of matching components. The resulting label
set \(H_1\) has size
\[
                   h_1=O(h+JQ+n/J^4).
\]
A remaining component with two fresh feet has all proper passages
exact. In maximal disjoint pairs that fail their fold or still
touch an old ordinary path label, joint projection costs \(2Jh_1\)
for failures. The tripod charge for the rest at one bisection
depth on a path \(P_i\) costs
\(O(|H_1\cap P_i|+J^2 q_i)\). This test uses only ordinary
edges to the old path labels. The positive saving in at least
one pair follows from strict positivity at the middle leaf of
the tripod. Sum over disjoint paths and depths, add both matched
feet of the bad records, and obtain an enlarged label set \(H_2\)
of size \(h_2=O(Jh_1+J^3Q)=O(n/J^3)\). Every surviving
two-fresh-foot component has exact span at most R by its own
successful fold.

For the additional single-foot test select one incidence per
remaining site having such a component with another ordinary
contact to \(H_2\) on that path. Joint failures cost \(2Jh_2\).
The successful tests cost \(O(J^2 q_i)\) sites per path by
[the single-foot scan](capped_decorations.md#3-matching-after-removing-old-path-labels).
This is a list of unavailable sites only. Avoiding these and
all labels in \(H_2\) in the groups of \(8R+8\) sites loses at
most \(O(n/J^2)\) groups. The short remainders at individual
paths cost \(O(RQ)\) sites. As \(R\le J\), at least
\(\Omega(n/R)\) groups remain. Their exact windows have
supports private off \(H_2\) and miss Z. All hanging parts
used there are original capped decorations. A successful
fold would contradict the exact length bound R. Joint failures
cost \(O(Jh_2)=o(n/R)\), the required contradiction.

Return to the chambers with at least \(m_i/J^4\) matched
records, and discard the temporary enlargements. Use the
remote-foot refinement, ordering, same-side exclusions and
final individual folds as in
[the joint extraction](joint_failed_arms.md#4-one-final-fold-per-selected-record).
The current label count including Z is \(O(h+JQ)\). Joint
failures cost \(O(J(h+JQ))\). Drop chambers with more than
\(m_i/J^8\) such failures, losing \(O(J^9(h+JQ))=o(n)\)
total length. Each remaining path pays only
\(O(J^2(q_i+k_i))\) for deleting records with further ordinary
path contacts by the tripod scan, using disjointness of the
path labels of the separate chambers. Proper price selection
and binning yield at least \(m_i/J^{15}\) records at one
bisection depth and a common local scale
\[
                        D_i>J^{225}
\]
for each such chamber, by \(m_i/(J^{10}(q_i+k_i+1))\)
as the lower threshold.

At every such record use its successful comparison only once
as a common-apex problem. Trim its bare part to the outermost
through pair, with the other fresh feet or their attachment
joints marked, exactly as in
[the separate-label proof](capped_decorations.md#9-transfer-to-separate-real-labels).
There are at most four marks. No other ordinary path contact
is present. Thus unmarked interior restorations there are
the complete original ones, still with the required cap.
The through maximum belongs to \([D_i/2,6D_i]\subseteq
[1,6m_*]\). Estimate (3) applies, giving at least
\(D_i/(2J^{200})-5\) signed prices.

The [spaced signed support estimate](unmerged_t3_count.md#signed-count-including-the-first-record-in-every-node)
now gives \(q_i\ge m_i/(60J^{215})\) in each surviving chamber.
Indeed one selects the first and every \(20D_i\)-th record per
node and the menus of different nodes add on the original
path. Surviving length is at least \(n/2\). This contradicts
\(Q<n/J^{260}\) and proves (1).

No physical label was copied as an extra admissible route site.
The one-apex comparisons used after the joint charges are
separate, successful comparisons. This argument has no
computationally evaluated threshold or new formal verification.
