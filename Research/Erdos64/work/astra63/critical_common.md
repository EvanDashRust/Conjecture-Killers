# One common mark in a smallest critical subgraph

Use the [core and private arms](core_detour.md#core-and-arms)
in a 2-connected critical subgraph \(Y\) of the least narrow
graph. Minimize order, then size, over the smaller connected
subgraphs with the terminal degree conditions and \(B\le2d+1\).
Here \(d\) is the terminal distance in \(Y\) and \(B\) its
maximum simple terminal length.

**Claim.** The two projected mark sets cannot have exactly one
common site. The proof adapts the [narrow case](core_common.md)
and needs only \(d\ge4\) from the distance estimate.

We use the following properties of the reduction.

* The physical core \(K\) is connected, with no square or octagon.
  Each of \(L,R\) has at least two sites. After deleting one
  vertex, every remaining component meets both surviving sides.
  Sites outside \(L\cup R\) have degree at least three in \(K\).
* An arm of minimum \(a_i\) on the left has maximum
  \(2a_i-1+\sigma_i\), with \(b_j,\tau_j\) on the right.
  A bare edge has surplus zero and every other arm has surplus
  at least one. Thus every simple crossing of length \(h\)
  from \(i\in L\) to \(j\in R\), allowing marked sites internally,
  satisfies
  \[
       z_{ij}\le h\le2z_{ij}+3-\sigma_i-\tau_j,\qquad
       z_{ij}=d-a_i-b_j .                                  \tag{1}
  \]
* If either side has three or more sites, each common site
  is a leaf. Indeed if it has two core neighbors, remove its
  arm on that side, keeping both ends. The remaining arms
  maintain the degree conditions and connectivity. The distance
  cannot decrease and the maximum cannot increase, contrary to
  the choice of \(Y\).

We will use the [six-edge bound](unprotected_plus_two.md#six-edges-inside-a-two-contact-piece)
for a nonempty connected interior of degree at least three with
two contacts and 2-connected completion by the contact edge.
Its proof uses only these properties and physical square
exclusion. In particular a nonbare arm has maximum at least
six. Apply the bound to one component off the two ends of the
arm. It sees both ends by 2-connectivity of \(Y\), and after
any single deletion no part missing both surviving contacts
can be stranded. Thus its completion is 2-connected.

## Recovering the two old upper bounds

Suppose \(L\cap R=\{x\}\). By the trivial crossing,
\(\epsilon=-z_{xx}\) is zero or one and
\(\sigma_x+\tau_x\le3-2\epsilon\). For
\(i\in L-\{x\},j\in R-\{x\}\), put
\[
       p=z_{ix},\qquad q=z_{xj},\qquad
       m=z_{ij}=p+q+\epsilon .
\]
Both \(p,q\) are nonnegative. Indeed a negative \(p\) and
a positive-length \(i,x\) route would require zero surpluses
at both ends of that comparison. Both arms would then be
bare, giving \(p=d-2>0\). The same applies to \(q\).

Whenever there are \(x,i\) and \(x,j\) paths **each** of
length at least \(m+1\), every path of the respective types
satisfies
\[
                        h_{xi}\le2p+2,\qquad
                        h_{xj}\le2q+2.                    \tag{2}
\]
The two long paths need not be disjoint. To prove (2), if
\(\sigma_i+\tau_x=0\), then \(a_i=b_x=1\), \(p=d-2\)
and \(a_x=d+\epsilon-1\). Now
\(q=1-\epsilon-b_j\le0\), so \(q=0\). Also
\(\sigma_x\ge1\). Thus every \(x,j\) path costs at most
two by (1), whereas \(m+1\ge d-1\ge3\). By reflection
\(\sigma_x+\tau_j=0\) is impossible too. This proves (2).

## Entering a block

Let a nonbridge block of \(K-x\) contain \(i,j\). No path
from \(x\) first enters it at \(v\ne i,j\). Otherwise two-fans
within the block allow entry at \(v\), then visits to \(i,j\)
in either order on separate paths. Each costs at least \(2+m\).
By (2),
\[
           2p+2,\ 2q+2\ \ge\ 2+p+q+\epsilon .
\]
Hence \(\epsilon=0,\ p=q\), and equality forces
\(xv,vi,vj\) to be edges. Any \(i,j\) path in the block
avoiding \(v\) has length at least \(2p\), and prefixing
\(x,v,i\) shows it has length at most \(2p\). Such a path
exists by 2-connectivity. Thus \(2p>0\), but \(i,v,j\)
gives \(2p\le2\). The two length-two paths give a square.

Consequently \(x\) is not a leaf. If it were, root \(K-x\)
at its unique neighbor. Take a leaf block away from the root,
with junction \(v\) towards the root, using the root itself
for \(v\) if there is only one block. The remainder of the
block off \(v\) is a component of \(K-v\) missing \(x\),
so contains distinct \(i,j\). This excludes a bridge and
gives the forbidden entry at \(v\).

It follows that \(L=\{x,i\}\) and \(R=\{x,j\}\).
The graph \(K-x\) is connected since every component must
contain both \(i,j\). We obtain an \(x,i\) path through \(j\)
and an \(x,j\) path through \(i\), each of length at least
\(m+1\), as follows.

If \(i,j\) are in the same block (possibly a bridge), a path
from \(x\) to \(i\) avoiding \(j\) exists by the one-deletion
property. It must first enter that block at \(i\), by the
preceding argument. Similarly one can approach \(j\) first.
Append any \(i,j\) path of the block to either appropriate
approach.

Otherwise take the block chain from \(i\) to \(j\) in \(K-x\)
and let \(v\) be the first junction. After deleting \(v\),
the component at \(i\) must contain \(x\), since without
\(x\) it cannot contain \(j\). An approach from \(x\) to
\(i\) avoiding \(v\) therefore first reaches the chain
in the first block off \(v\). From that contact go through
\(i\) to \(v\) by a two-fan, or just go to \(v\) if the
contact is \(i\). Continue to \(j\) along the chain.
This gives length at least \(1+m\), and the reverse
construction works as well.

## Reduction to a triangle

We now have (2) in either case. Thus the two sections
[Two sites on each side](core_common.md#two-sites-on-each-side)
and [More than one block](core_common.md#more-than-one-block-between-the-other-marks)
of the narrow proof apply without changing the constants.
For clarity, the only crossing bounds those sections use are
(2) and the lower bound \(m\) on the \(i,j\) lengths.
The common-entry exclusion above supplies their remaining
local premise. No upper bound on \(i,j\) lengths from (1)
is needed.

One can use the hand six-edge bound throughout those sections.
In the single-block case the transit upper bound is four and
the approach upper bound is three. A nonbridge block has a
nonempty component off its ends, with both contacts and full
internal degrees by the first-entry exclusion and the
one-deletion property. In the several-block case each hanging
component has contacts \(x\) and its attachment and all its
internal degrees. These two-contact completions are 2-connected,
since a part stranded by one deletion would miss both marks
of at least one side in \(K\). The bounds there on the
relevant approaches are at most four, so six suffices.
This leaves just the triangle \(x,i,j\).

## Bare arms at the triangle

The edge \(ij\) gives \(p+q+\epsilon\le1\), while
\[
                  a_x-a_i=p+\epsilon,\qquad
                  b_x-b_j=q+\epsilon .
\]
If \(\epsilon=1\), both minima at \(x\) exceed one, requiring
two positive surpluses in a budget of one. Hence \(\epsilon=0\).
By reflection take \(p=0\), so \(a_x=a_i\).
The length-two path from \(i\) to \(x\) gives
\(\sigma_i+\tau_x\le1\) by (1). One of these arms is bare.

If the left arm at \(i\) is bare, then \(a_x=1\) and
\(\sigma_x\le3\), giving maximum at most four. Thus the left
arm at \(x\) is bare too. If the right arm at \(x\) is bare,
then \(b_j=1-q\ge1\), so \(q=0\) and \(b_j=1\).
The length-two path from \(x\) to \(j\) gives
\(\sigma_x+\tau_j\le1\), forcing the right arm at \(j\)
to be bare as well. In either case the two bare arms join
with the opposite two-edge arc of the triangle to form a
physical square. This is the final contradiction.
