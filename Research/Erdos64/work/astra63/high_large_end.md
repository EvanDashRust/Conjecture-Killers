# A larger end disjoint from its first pair at the three-edge bound

Use the [weighted first interval](weighted_first.md) \(E\)
of a disjoint-mark core, with left terminal \(s\), at
least three left marks, and first interior pair \(x,w\)
disjoint from these marks. Use all left arms, omitting
the resources of the pair. Denote this physical prefix
including \(s\) by \(P\). All lengths here are ordinary.
Let \(N\) be the [one-defect minimum](third_margin.md),
possibly infinite. Require \(P\) dyadic-free and of
order below \(N\). This holds in the order-\(N+1\)
application since the right terminal and at least one
of its marks are omitted. An interior pair is different
from a whole two-mark side.

**Claim.** For clean minimum and maximum \(f_i,F_i\)
and unrestricted maximum \(U_i\) from \(s\) to an exit,
with \(Z=f_x+f_w\),
\[
 \Psi=U_x+U_w-2Z\ge5,\qquad
 \Phi=\max U+\min F-2Z\ge3,\qquad O\ge3 .
\]

## Physical prerequisites

Use the [one-deletion and separator conditions](disjoint_core.md#the-intervals)
for \(E\), retaining even the unselected marks.
By [fixed selection](fixed_chart.md) and the
[chart lemma](chart_ports.md) two marks \(c,d\)
admit both orders \(x,d,w,c\) and \(w,c,x,d\)
after labeling. Both exits have degree at least two
by the charts. The graph obtained from \(E\) by joining
\(s\) directly to all marks is 2-connected, since after
a deletion each component meets a remaining mark, and
deletion of \(s\) leaves \(E\) connected. Replacing each
arm edge by its actual two-contact piece preserves this
by the completion property. Only \(x,w\) can be bivalent
in \(P\). Therefore both are bivalent by its order.
Also
\[
                          U_x,U_w\ge14
\]
by [the spare theorem](spare.md), since \(s\) has
degree at least three.

Write arm minima and maxima \(a_i,B_i=2a_i-1+\sigma_i\).
Bare arms have \(a_i=B_i=1\). A nonbare arm satisfies
\[
              \sigma_i\ge2,\qquad a_i+\sigma_i\ge10 .
\]
Indeed in a two-contact piece with nonempty ordinary
interior and 2-connected completion, every nonbridge
block of the chain between contacts has both chain ends
bivalent within the block by the order bound. Hence
[the bivalent theorem](third_margin.md) gives at least
three for maximum minus twice minimum in each such block.
With \(k\ge1\) nonbridge blocks there are at most \(k+1\)
bridges by interior degree, so the difference in the piece
is at least \(2k-1\). The second inequality is
[spread nine](disjoint_core.md#a-strict-spread-threshold).
These comparisons apply also to the unmarked branches below.

## The two unrestricted paths

On the selected four ports use the two matching sums
\(p,q\) of shortest proper channels, avoiding the other
selected ports. Set \(A=\min(p,q)\) and let \(G\) denote
the larger matching sum of unrestricted maxima. Each
traversal uses the same matching for its outer legs,
with different middle types. Their unrestricted total
therefore gives \(G\ge2A+\max(p,q)\), even when
unselected marks occur inside the channels.
Extending separately by the maximum arms, and using
\(Z\le a_c+a_d+A\), gives
\[
          \Psi\ge\sigma_c+\sigma_d-2+\max(p,q).
\]
Suppose \(\Psi\le4\). With both arms nonbare this
requires \(p=q=2\), giving a square on the four ports.
With both bare we have \(A\le6\), so \(Z\le A+2\le8\).
In the mixed case \(p,q\le4\), and the proper row sum
at the bare mark is at most \(p+q-2\). Thus \(Z\le8\)
again by both approaches from that mark. In either case
\(U_x+U_w\le20\), contradicting the lower bound 28.

## Clean inequalities

Assume \(\Phi\le2\), taking \(x\) to minimize \(F\).
Use \(z_i=f_x-a_i,\ p_i=f_w-a_i\) for every mark,
and \(S_i\) for the maximum \(x,i\) length in \(E-w\).
Then \(S_i\ge z_i\), since \(E-w\) is connected.
For any distinct marks \(c,d\), put
\(S=\sigma_c+\sigma_d\). Every simple traversal
\(x,d,w,c\) has nonnegative excess \(e\) over
\(z_d+p_d+p_c\). Its reverse following the long arm
at \(c\), combined with \(F_x\ge B_d+S_d\), gives
\[
                  S_d\le z_c+4-S-e .                     \tag{1}
\]
Likewise for any \(w,c,x,d\) with excess \(e'\) over
\(p_c+z_c+z_d\),
\[
                  S_c\le p_d+4-S-e'.                     \tag{2}
\]
These are the [weighted calculations](weighted_strict.md#bounds-when-the-clean-sum-is-small)
with upper bound two. Other marks may occur internally.

If **any** traversal \(x,d,w,c\) uses two bare marks,
then \(U_x\ge f_x+2f_w-2\), giving \(F_x-f_x\le4\).
Consequently all arms are bare. Indeed each arm by itself
can precede a fixed route from its mark to \(x\) avoiding
\(w\), so any nonbare arm would give variation at least
nine. We first show that such a traversal must occur.

## Forcing two bare marks

Inside \(E-w\) use [the trimmed graph](weighted_first.md#branches-after-removing-the-other-exit)
\(H\) supporting \(x\) and the marks. Each contact to
\(w\) is an edge, or a transit of minimum \(k\), maximum
\(T\) through a discarded component. In either case
\(T\ge2k-1\), and nonedges give spread at least nine.
A leaf interior omits its junction towards the other
blocks. Suppose no traversal as above has two bare marks.

**Two leaves away from \(x\).** In any two such leaf
interiors take arbitrary marks \(c,d\). They supply both
orders \(x,d,w,c\) and \(x,c,w,d\) by the
[two-leaf construction](weighted_first.md#two-leaf-blocks-away-from-the-chosen-exit),
permitting any contact in either leaf interior.
Thus (1) in both directions gives
\[
                         |a_c-a_d|\le4-S .
\]
A mixed pair would have difference at least \(9-S\).
Thus both are nonbare, of equal minimum \(m\) and
surplus two. This applies across all such leaves.
Every corresponding \(S_i=f_x-m=z\) is rigid, and
the traversals have excess zero. In particular the
contacts from these interiors to \(w\) are direct.
Also \(F_x=2m+1+z\) by equality in (1).

No other mark can lie strictly before such a leaf mark
on an \(x\)-to-mark path of length \(z\).
Indeed for a mark \(i\) at position \(h<z\),
\(a_i+h\ge m+z\) forces \(a_i>m\).
But \(2a_i+1+h>2m+1+z\), violating the clean maximum.
These paths cover \(H\). In the block tree rooted at
\(x\), every block leads to a leaf away from \(x\),
and every vertex in a block lies on a transit between
the entry site and the chosen exit site by 2-connectivity,
or directly for a bridge. In particular a leaf cannot
contain two marks, by passing through one to reach
the other.

The two available direct contacts already exhaust the
degree of \(w\). Thus there are just two leaf interiors
away from \(x\), and the preceding argument leaves no
other mark. This contradicts the side size.

**The leaf containing \(x\).** In the other multiblock
case there are just two leaves. Take a mark \(d\) in the
leaf interior containing \(x\), and a mark \(c\) in the
opposite leaf interior with \(x,d,w,c\) available, by
[the exit-leaf argument](weighted_first.md#the-chosen-exit-inside-a-leaf).
Such a \(d\) exists, since otherwise deleting this leaf's
junction together with \(w\) would separate the sides.
Let \(t\ge2\) be the longest length from \(x\) to the
opposite leaf's junction. A contact in that leaf with
minimum and maximum \(k,T\) gives as there
\[
                  t+1+p_c-k\le S_c,\qquad e'\ge T-k
\]
for a traversal \(w,c,x,d\).
Indeed approach the contact site from the junction and
then \(c\) for the first inequality, and use the long
contact followed by a route through \(c\) to the junction
for the second. From (1) and (2),
\[
            a_c-a_d\le4-S,\qquad
            a_d-a_c\le4-S-t
\]
using \(T\ge2k-1\). This excludes two nonbare arms
since then \(S\ge4\), and excludes a mixed pair by the
same difference test.

**A single block.** Return to the selected \(c,d\) and
both original traversal orders. A fan gives an \(x,d\)
path through \(c\), hence \(S_d\ge z_c+1\).
By (1), \(S+e\le3\), excluding two nonbare arms.
Both contacts of \(w\) on the first traversal are direct
by spread. Pick one such neighbor \(h\), necessarily
distinct from \(x\). An \(x,c\) path through \(h\) in
the block, allowing \(h=c\), gives \(S_c\ge p_c\)
by replacing the part up to \(h\) with \(wh\).
Thus (1),(2) give \(|a_c-a_d|\le4-S\), excluding
a mixed pair as well. This finishes the reduction to
all bare arms.

## The high-degree terminal in the remaining block

Now \(F_x-f_x\le4\). The two contacts at \(w\)
on the selected traversal are direct, since otherwise
varying one of them by at least nine would contradict
\(U_x\le f_x+2f_w+2\) and the traversal lower
bound \(f_x+2f_w-2\) including the arm. These direct
links use all incidences of \(w\), so \(H=E-w\).
Every marked site and every vertex of \(H\) is on
a path from \(x\) to some mark there, by the trimmed
block tree. For this assertion any leaf interior away
from \(x\) contains a mark, and within a block one
may route through any chosen site as above.

Thus every vertex of \(P-w\) is on an \(s,x\) path,
by adding the bare arm at the chosen mark. No one vertex
other than the ends can separate \(s,x\) there, since
it and \(w\) would separate the marks from the exits in
\(E\), against the first-pair condition. Hence \(P-w\)
is 2-connected. It has nonadjacent ends \(s,x\), degree
at least three at \(s\), and at most two bivalents off
the ends, each adjacent to \(w\) in \(P\). The
[four-unit obstruction](apex_width_four.md) gives
\(F_x-f_x\ge5\), the final contradiction.
