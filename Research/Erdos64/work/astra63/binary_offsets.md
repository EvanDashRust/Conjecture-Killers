# What a hierarchy with unbounded connector lengths would require

Use [the physical binary splits](binary_poles.md), with a growing
sequence of root distances d and maxima \(2d+o(d)\) below the
one-defect minimum N. Assume that **at every fixed depth** there
are all the splits eventually, and each fixed node has bounded
width along the sequence. Bounds can differ from node to node.
In this note take each side to be either a singleton or
2-connected with three distinct sites, its terminal and the two
contacts. The hypotheses on the degrees at these sites are the
ones in the binary split. Thus in a nonsingleton split **both**
moves have consecutive added lengths by [the one-spare unit
lemma](spare_unit.md). A singleton split means both sides are
singletons.

For any fixed node its distance and maximum are asymptotic to
\(d,2d\) respectively. Indeed lifting gives the lower bound on
distance and upper bound on maximum, and [the detour bound](full_third.md)
gives the other two. The [four comparisons](pole_phases.md#freeze-across-a-general-parallel-split)
at any one split force a common scale \(P\sim d\) with two
dyadics \(P,2P\). Use the same P throughout. A *color* p below
stands for one of these two sequences of powers.

Stabilize at countably many fixed nodes and integer offsets by
diagonal subselection. Use **actual** prices with no added edge.
Let \(R_v(p)\) be the set of integers r for which a terminal
path of length \(p-r\) occurs eventually at node v. Thus a longer
price has a more negative r. Every fixed finite added-length
menu on a split stabilizes as well. With \(A_i\) the added lengths
from a parent through its child i, we have the exact recursion
\[
             R_v(p)=\bigcup_i(R_i(p)-A_i).                     \tag{1}
\]
Each difference on the right allows all independent choices.
Let C consist of the four physical edges and the two contact
turns, expressed as a menu of total lengths. At any sibling
pair u,v,
\[
                 (R_u(p)+R_v(p))\cap C=\varnothing             \tag{2}
\]
for each color. The cycle would have length \(2p\).
At a singleton split \(A_i=\{2\},\ C=\{4\}\).

Two simple facts will be useful.

* At every node the union across colors has arbitrarily large
  **positive** elements. In fact the assumption on the root
  distances implies \(N=\infty\). Choose any one fixed full
  pole K of minimum a and maximum b. Join fresh copies of K
  and the tested pole by two matching edges between their
  terminals. A dyadic is forced, and has to use both matching
  edges. Thus one color has an offset in \([a+2,b+2]\).
  We can take a arbitrarily large by fixing a sufficiently late
  root as K. This is a uniform test at all fixed nodes. It is
  also possible to use strings of copies of one K.
* Suppose from each node there is some descending ray on which
  split width stays below a fixed bound infinitely often. The
  bound may depend on the ray. At each such split every color
  occurs with a bounded offset at **at least one child** by
  the four comparisons. Lift that price through its parent and
  along the ray back up. At every step the price increases by
  at least two. Thus at every node **each** color has offsets
  unbounded below. The proof also works at any node with an
  infinite all-singleton ray below it since every singleton
  split supplies both colors at offset zero.

## An exact restriction on representing a large positive offset

Assume the ray hypothesis of the second fact. Fix \(H\ge2\)
and a node v other than the root. At either color, every
sufficiently large \(r\in R_v(p)\) has the following property.

> On **every** ray representing r by (1), only finitely many
> nonsingleton moves have added length menu contained in
> \([2,H]\).

A representing ray means that r is followed down (1), adding
the actual chosen cost at each move. Such a ray always exists
for an attained offset. Every finite change of cost at any
finite set of steps is valid while retaining the same later
witness. No infinite sum is used in the graph.

Otherwise take a subsequence of these moves with a common
menu A and common selected cost a. Since A contains consecutive
integers, the finite set \(A-a\) has gcd one. The nonnegative
integer sums of this set contain either all sufficiently large
positive or all sufficiently large negative integers. To see
this, take any nonzero member m. The attainable residues
modulo \(|m|\) form a subgroup, so include all residues by
the gcd. Fix one representation per residue and add copies
of m. The threshold can be bounded by a common \(K(H)\)
over the finitely many possibilities. Every such finite sum
is realizable at the original node by independent changes.
Thus \(R_v(p)\) contains either \([r+K(H),\infty)\) or
\((-\infty,r-K(H)]\) in integers.

The first possibility contradicts (2) by the unbounded negative
offsets at the sibling. For the second, fix one closure price
c and one finite sibling offset q of that color. Taking
\(r\ge K(H)+c-q\) gives the forbidden \(c-q\) at v. This proves
the restriction, with just two thresholds needed for the colors.

## Consequence under an average bound along rays

Assume the following extra condition. For each \(\epsilon>0\)
there is a finite H such that, on **every** ray, the upper
density of splits of width greater than H is at most
\(\epsilon\). For example it suffices to have nonnegative
node budgets \(w_v\) with \(w_i\le w_v+2-\tau_v\)
for each child, where \(\tau_v\ge0\) tends uniformly to infinity
with width. Sum this inequality on a prefix and count large terms.
A budget of this form has to be proved separately.

Under this condition the second fact holds. Take a sufficiently
large offset using the first fact and follow any representation.
By the restriction just proved the lower density of singleton
splits on this ray is at least \(1-\epsilon\). Consequently there
must be arbitrarily long successive singleton runs somewhere
in the tree. This is stronger than unbounded split widths.
It does not by itself ensure a single infinite singleton run.

## What a run imposes on its siblings

Follow singleton nodes \(X_0,X_1,\ldots,X_{m-1}\) down the
tree. Write \(Y_i\) for the child off that ray at \(X_i\).
For \(0\le i<j<m\), either color at offset zero at \(X_j\)
gives offset \(-2(j-i-1)\) at \(X_{i+1}\), so (2) gives
\[
       R_{Y_i}(p)\cap\{4,6,\ldots,2(m-i)\}=\varnothing .
                                                               \tag{3}
\]
This applies to both colors. Also no same-color pair at
\(Y_i,Y_j\) can have offsets summing to \(4+2(j-i)\), by
lifting the second offset up to \(X_{i+1}\).

At each \(Y_i\) before the last there is an offset 3.
Indeed join its terminals to two corners of a fresh triangle,
leaving the third corner bivalent. The crossing lengths add
three or four, and (3) excludes four. Since two adjacent such
offsets 3 cannot have the same color, consecutive colors
alternate on this part of the run and are unique when there is
at least one neighbor. More generally at \(Y_i\) any odd
\(r\ge5\) must avoid the color used by offset 3 at
\(Y_{i+(r-1)/2}\) whenever that index too is before the last.
This is a constraint on the actual spectra, without assuming
offsets outside a bounded interval remain bounded in the
limit.

For \(1\le i\le m-2\) the split at \(Y_i\) cannot itself be
singleton. The branch from \(X_{i-1}\) through \(X_i\) has
a power price p by the one-spare edge-pair comparison in
[binary poles](binary_poles.md). Inside \(X_i\) the price is
\(p-2\), and it becomes \(p-4\) in one of its two children.
Both children offering p would close the physical \(2p\)
cycle. But \(X_{i+1}\) already offers p.

Fix H and take a fixed test K as in the first fact, with
\(a+2\ge H+4\). Whenever \(2(m-i)\ge b+2+H\) and \(i\ge1\),
a price from that test at \(Y_i\) must use a move with menu
maximum **greater than H**. Indeed a bounded move would offer
a consecutive pair, and changing just that move would give
an even offset in the entire forbidden range (3). Thus the
widths at these side siblings diverge uniformly with remaining
run length. In particular there is **no infinite singleton
ray**, since \(Y_1\) has a fixed finite width. Combined with
the previous result this forces arbitrarily long finite runs
with unbounded side widths under the average bound.

The argument excludes a family with uniformly bounded lengths
of consecutive singleton runs under the average bound. It has
not excluded the last pattern of increasingly long finite runs.
No assertion is made that every ordinary near-doubler has a
binary decomposition, or the required average bound.
