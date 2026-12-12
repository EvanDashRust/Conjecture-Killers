# The equality fork at a single bivalent vertex

Let \(G\) attain the finite order \(N\) of the
[two-edge margin](detour_margin.md) with one bivalent
vertex \(z\), and let \(Z=G-z\) have terminals \(s,t\)
at its neighbors. Both neighbors are cubic in \(G\),
since otherwise deleting \(z\) gives a smaller graph
with at most one bivalent. The margin gives \(b\ge2d+2\)
in \(Z\). Equality means that the longest cycle through
\(z\) is exactly twice the shortest.

**Claim.** Assume equality. If \(Z-\{s,t\}\) is connected
and the [pruned core](core_detour.md#core-and-arms) has
a common mark, then after reflection \(t,x,y\)
form a triangle at the two common marks \(x,y\).
The arms from \(s\) to \(x,y\) both have the same
dyadic minimum \(m\) and maximum \(2m+2\), with
both end edges compulsory. They have the extra spectrum
restrictions below. No cubicity elsewhere or stronger
proper-subgraph margin is assumed.

The graph \(G\) is 2-connected. A component at a cut
vertex missing \(z\), with the cut vertex retained,
gives a smaller one-defect graph after pruning a possible
leaf. Thus \(Z\) is a chain of blocks from \(s\) to
\(t\). With \(k\ge2\) nonbridge blocks and at most
\(k-1\) bridges the margin would give \(b-2d\ge k+1\).
Therefore \(Z\) is 2-connected and \(d\ge7\) by
[spread nine](disjoint_core.md#a-strict-spread-threshold).
Every proper nonbare two-contact piece with all interior
degrees at least three and 2-connected completion by the
end edge has minimum \(a\), maximum \(2a-1+\sigma\)
with \(\sigma\ge1\) and \(a\ge10-\sigma\), by the
[block count](smallest_critical.md#the-underlying-graph)
with the margin.

## Mandatory edges from the defect side

This observation is independent of equality. Let \(P\)
be a connected physical two-contact piece in \(G-z\)
with one contact \(s\) adjacent to \(z\) and the other
contact \(u\). It has a nonempty interior with no
outside incidences in \(G\). Suppose \(s,u\) each have at least
two incident edges outside \(P\) in \(G\).

**Then \(P\) has a compulsory edge at each end and
one bridge separating each successive pair of nonbridge
blocks. Every such block has degree exactly two at
both of its chain ends.**

Indeed \(G\) is 2-connected by minimality, even without
equality. Thus adding the end edge gives a 2-connected
completion of \(P\), so its blocks form a chain.
Each nonbridge block has all its internal degrees
and has order less than \(N\), so both chain ends
must be bivalent within it. The arm has degree one
at \(s\), since \(s\) is cubic. Suppose its degree at
\(u\) is higher. Reinsert the whole piece with the two
contacts exchanged. This is simple since there is no
edge \(su\) in the piece, as \(s\) is a leaf with an
interior neighbor. Both contacts retain degree at
least three overall. Every simple cycle either stays
inside one part or uses a single transit of the piece
and an exterior return. All these lengths are preserved.
The new graph has the same order but the neighbor
\(s\) of \(z\) now has degree at least four.
Deleting \(z\) gives a smaller graph with at most
one bivalent, impossible.

Similarly suppose two successive nonbridge blocks
meet in a single vertex. Separate the two copies of
that vertex and join them by an edge. Compensate by
contracting the first, compulsory edge at \(s\).
This gives a simple graph of unchanged order. The
two separated sites retain degree at least three
and \(s\) now has degree at least four. A cycle inside
the piece stays in one block. Its transits all gain
and lose exactly one edge, so again this operation
preserves cycle lengths, contradicting deletion of
\(z\). There cannot be consecutive bridges because
all interior vertices have degree at least three.

In particular the observation applies to each nonbare
arm of the pruned core whenever pruning has two marks
on each side. At the terminal the other arm and \(z\)
give the two outside incidences. Each core contact has
two core neighbors or is a leaf, necessarily marked on
both sides by the one-deletion property. In the latter
case the other arm supplies the second incidence.
The same observation applies to separate parallel
branches between \(s,t\) when both terminals have
one edge into each branch. This is a local version of
[reassembly](serial_reassembly.md#the-block-chain-at-a-bivalent-vertex).

## A side comparison

Return to equality. In the core each terminal has
two arms. For any nonbare
arm \(C\) of minimum at least seven, use fusion,
stripping its terminal leaf then fusing, and the
[shifted comparison](core_detour.md#two-arms-on-the-same-side).
In the shifted test omit the final comparison triangle,
leaving just the third corner of the first triangle bivalent.
These force each of \(C,C-1,C+\{1,2\}\), in length-set
notation, to hit a dyadic when an opposite nonbare arm
is present. That other arm omits at least ten interior
vertices. The tests produce smaller graphs with at
most one bivalent.

Suppose two nonbare arms on a side have available
external closing lengths one and two, minima \(m\)
and \(m\) or \(m+1\), and maxima at most \(2m+2\).
Then \(m\ge7\) by spread. If \(m\) is not dyadic let
\(P>m\) be the next dyadic. At \(m=P-1\) use the
two minima and offset one or two. At \(m=P-2\)
use the forced \(P\) on the other arm and \(m\)
with offset two. Otherwise the shifted comparison
on either arm gives \(P-1\) or \(P-2\) since
\(2m+4<2P\), and the other supplies \(P\).
Hence \(m\) is dyadic. A minimum \(m+1\) now
forces a length \(2m\) which closes with the other
arm's shifted choice \(2m-1\) or \(2m-2\). Thus
both minima equal \(m\). Neither maximum can equal
\(2m\), since the other arm supplies \(2m-1\) or
\(2m-2\) and the pair would close to \(4m\).

## One common mark is impossible

Suppose the mark sets are \(\{x,i\},\{x,j\}\). Write
\(a_u,\sigma_u\) for left minima and surpluses and
\(b_v,\tau_v\) for right ones. Use
\[
 z_{uv}=d-a_u-b_v,\qquad
 z_{uv}\le h_{uv}\le2z_{uv}+4-\sigma_u-\tau_v
\]
for every crossing in the core \(K\), by appending
the appropriate arms. Set \(\epsilon=-z_{xx}\ge0\).
Then \(\sigma_x+\tau_x\le4-2\epsilon\), with at
least one nonbare arm by distance, so \(\epsilon\le1\).
Put \(p=z_{ix},q=z_{xj},M=z_{ij}=p+q+\epsilon\).

The core is a chain of blocks from \(x\) to \(i\)
since after one deletion every component meets the
surviving left set. Hence it has an \(x,i\) path
through \(j\). Likewise there is an \(x,j\) path
through \(i\). It follows \(p,q\ge0\). For example,
a negative \(p\) with a route of length at least two
forces the two corresponding arms bare, giving
\(p=d-2>0\).

On the two indicated paths take the initial sections
to \(j,i\), respectively. Their lengths total at least
\(M\) by the walk between \(i,j\) via \(x\). The two
final sections each cost at least \(M\). Consequently
\[
       3M\le 2p+2q+8-\Sigma,\qquad
       M\le 8-\Sigma-2\epsilon ,
\]
where \(\Sigma\) sums the four surpluses. If \(i\)
has a bare arm and the left arm at \(x\) is nonbare,
then \(a_x=1+p+\epsilon\), so
\(\sigma_x\ge9-p-\epsilon\) by spread, contradicting
this last bound. If the left arm at \(x\) is bare
then \(a_i=1\) and \(p=\epsilon=0\). The arm at \(i\)
must also be bare since otherwise \(\sigma_i\ge9\).
The reflection holds on the other side.

With both left arms bare we have \(p=0\) and
\(\tau_x\ge1\), hence every \(x,i\) route costs at
most three. Length two gives a square through \(s\),
and an edge would give a square with the length-three
route through \(j\). Thus all lengths equal three.
Every nonbridge block in the chain from \(x\) to \(i\)
would be rigid, with only \(j\) as a possible interior
bivalent. This contradicts the
[rigid-block lemma](apex_width_one.md#rigid-parts)
using a fresh vertex joined only to that exception.
A three-edge path has two interior bivalents, also
impossible.

Hence all four arms are nonbare. The upper bounds
on \(x,i\) and \(x,j\) lengths are now \(2p+2,2q+2\).
The [entry and block proof](critical_common.md#entering-a-block)
therefore gives exactly the triangle \(x,i,j\).
Here \(M\le1\), so take \(p=0\) by reflection.
The length-two route from \(i\) to \(x\) forces
\(\sigma_i=\tau_x=1\), and similarly \(q=0\)
forces \(\sigma_x=\tau_j=1\).
If \(\epsilon=1\), then \(q=0\) and the left
arms have minima differing by one. The longer-minimum
arm also has surplus one. Otherwise the left minima
agree and \(\sigma_x\le3\). In either case the left
maxima are at most twice the smaller minimum plus two.
Apply the side comparison with closing offsets one and
two in the triangle. It requires equal minima and
excludes \(\sigma_i=1\), a contradiction.

## Two common marks

Each terminal has only two incidences in \(Z\), so both
mark sets equal \(\{x,y\}\). Each arm has a leaf at its
terminal. Use \(a_i,\sigma_i\) and \(b_i,\tau_i\)
for the two sides' minima and surpluses. Each common
site has at least one nonbare arm by distance. Summing
the two crossed bounds from the
[surplus-two calculation](surplus_two_core.md#common-marks)
gives \(2h\le8-\sum(\sigma_i+\tau_i)\le6\) for
every \(x,y\) path in the core. This core is itself
a two-contact piece with ordinary interior degrees
and 2-connected completion by the one-deletion property.
Spread nine therefore leaves just \(xy\).

For either order \(i,j\) of the common marks,
compare the long crossed route using the left arm at
\(i\) to twice either short direct length plus two:
\[
        2\max(a_i-a_j,b_j-b_i)+\sigma_i+\tau_j\le3 .
\]
Thus the minima on each side differ by at most one
since a larger one must have positive surplus.
If a side contains a bare arm then its mate is also
bare. Indeed a nonbare mate of minimum at most two
would have surplus at least eight, contradicting the
comparison starting on that mate. If all arms are
nonbare the minima on each side coincide and all
surpluses are one or two.

## Four nonbare arms are impossible

Consider one side of common minimum \(a\ge8\), with
maxima \(2a\) or \(2a+1\). Lengths from its two
arms close with offset one. If \(a\) is nondyadic
let \(P>a\) be the next dyadic. At \(a=P-1\) use
a minimum and the other arm's forced \(P\). For
\(P/2+2\le a\le P-2\) the three tests supply
\(P,P+1\), and \(P-1\) or \(P-2\), respectively,
since the three translated ranges lie strictly
between \(P/2\) and \(2P\). These choices close
to \(2P\) using opposite arms.

Hence \(a=D\) or \(D+1\) for a dyadic \(D\ge8\).
In either case the side has two lengths totaling \(4D\),
one in each arm. At \(D+1\) use the forced \(2D\)
twice. At \(D\) use both maxima if both equal \(2D\).
If one maximum is \(2D+1\), its mate must offer
\(2D-1\) since the shifted choice \(2D-2\) would
close a dyadic with this maximum. This proves the sum.
Thus the two side scales cannot agree by the physical
outer cycle.

For distinct scales \(D<E\), adapt the
[mixed comparisons](../shore_push/TwoStageScaleSeparation.md).
Pick any one arm at each scale. Strip all four leaf
ends. Each remaining connected graph has ordinary
terminal degrees, since each new endpoint loses just
its compulsory edge. On disjoint copies join them in
a ring at corresponding ends. First use one edge
and one two-edge path. Then in a second graph use
one edge and a passage via distinct corners of a
fresh triangle, with one joining edge on each side
of that triangle. This gives offsets three in the
first graph and four and five in the second, in
stripped lengths. The graphs are simple
by the distances, have at most one bivalent and have
order less than \(N\) by the other two omitted arms.
Any forced dyadic must traverse both selected arms,
as both rings have two joins and a single triangle
alone is harmless.

In original arm lengths each mixed pair therefore
supplies a sum one above a dyadic and a sum equal to
or one below a dyadic. The translated ranges lie
strictly between \(E\) and \(4E\), since
\[
            E+D-1>E,\qquad 2E+2D+7<4E .
\]
Thus each pair offers \(2E+1\) and one of
\(2E,2E-1\). Take two complementary pairs. If
either offers \(2E-1\), use it with the other's
\(2E+1\). Otherwise use \(2E\) twice. This gives
a physical simple outer cycle of length \(4E\).

## One bare side

Take \(t,x,y\) as the bare triangle and write \(A,B\)
for the arms at \(s\), also using these names for their
length sets. The minimum \(m\) of the shorter arm gives
\(d=m+1\) and the larger maximum is \(2m+2\) since
either arm can be followed by one or two edges of the
triangle. Each arm has minimum \(m\) or \(m+1\).
The side comparison applies using the offsets supplied
by the triangle. Thus both minima equal \(m\), which
is dyadic.

For either arm \(C\) we have
\[
              2m-3,\ 2m-4\notin C .                     \tag{1}
\]
Indeed its two closures through \(t,z\) have offsets
three and four. Lengths from opposite arms close with
either offset one or two.

## Two smaller comparisons

Delete \(z,t\) and add \(sy\), keeping the edge \(xy\).
Only \(x\) can be bivalent, so a dyadic cycle is forced.
It uses \(sy\), with length in \(B+1\) or \(A+2\).
The only eligible power is \(2m\). Therefore
\[
              2m-1\in B\quad\text{or}\quad 2m-2\in A .
\]
The reflection also holds. In particular any arm
offering \(2m-1\) must offer \(2m-2\) as well, since
both cannot offer \(2m-1\). This forces **both**
arms to offer \(2m-2\).
Indeed an arm lacking that option would have to offer
\(2m-1\) by the shifted comparison. Hence neither arm
offers \(2m\) or \(2m+1\), by the two closing offsets.
Since each maximum is at least \(2m\), each must
therefore equal \(2m+2\).

By the mandatory-edge observation the two connected
graphs obtained by
stripping the ends have minimum \(m-2\), maximum \(2m\)
and no paths one or two below maximum. Each contains
at most three nonbridge blocks. Indeed for \(k\) blocks
with terminal distances \(d_i\) and maxima \(b_i\),
the \(k-1\) intervening bridges give
\[
               \sum_i (b_i-2d_i)=4+(k-1)=k+3 .
\]
Each summand is at least two by the margin. Thus if
there are three blocks they all attain equality. In
every case each block separately lacks paths one or
two below its maximum, by using maximum choices in all
other blocks.

In the original
arms \(m+1\) is also compulsory. Strip one leaf and
identify the remaining ends. They are at distance
\(m-1\ge7\), so fusion is simple. A forced dyadic
opens to a length in \([m-1,2m+1]\), either \(m\)
or \(2m\). Restoring the leaf excludes the second
by the missing \(2m+1\).

## Repeating one arm

At least one arm lacks \(2m-1\). For any such arm
\(A\), a second disjoint copy can replace \(B\),
using the same ends \(s,y\) as \(B\). Indeed each
single-arm cycle still occurs at its old length.
Two lengths in \(A\) together with offset one or two
can hit only \(4m\). If either length is the maximum
\(2m+2\), the other would have to be \(2m-3\) or
\(2m-4\), violating (1). Otherwise both lengths are
at most \(2m-2\), too short. Thus the repeated graph
still has no dyadic cycle and only \(z\) bivalent.

Minimality of \(N\) forces the interior of this arm
to have at least as many sites as the other interior.
If neither arm offers \(2m-1\), the two orders agree.
The equal-maximum case with the stated missing lengths
remains open here, as do other configurations of \(G-z\).

## Two restrictions in the other cases

Still assume equality \(b=2d+2\) in \(Z\).

**Disconnected terminal deletion.** Suppose
\(Z-\{s,t\}\) is disconnected. There are exactly
two components since each sees both bivalent terminals.
Restore the terminals to each component separately.
The resulting arms have both ends compulsory. Each
minimum is \(d\) or \(d+1\) by the two-contact bound.
For nondyadic \(d\), use the
[parallel comparison](surplus_two_core.md#private-pieces-and-parallel-components).
With \(P>d\) the next dyadic, at \(d\le P-2\)
each arm offers \(P\). At \(d=P-1\) the arm opposite
a minimum \(d\) supplies \(P+1\) after stripping one
leaf and fusing. Either gives a dyadic cycle.

Hence \(d\) is dyadic and the minima are \(d,d+1\),
since two minima \(d\) would close. Both arms lack
\(2d-2\) by the return through \(z\). Their shifted
comparisons therefore supply \(2d-1\), so neither can
offer \(2d+1\). The longer-minimum arm has maximum
\(2d+2\) and offers \(2d\) by fusion, forcing
the shorter-minimum arm to lack \(2d\). Its maximum
is at least \(2d\), so it too is \(2d+2\).

**No interior pair in the disjoint-mark case.**
With two marks per side and disjoint sets, suppose there
is no separating pair except the two whole sides.
Then exactly one side has two bare arms and the other
has two nonbare arms. Indeed the
[matching argument](surplus_two_core.md#disjoint-marks)
gives both matching sums at most \(8-\Sigma\), summing
all four surpluses. If one side is mixed, take any
opposite mark. Its crossing to the nonbare arm of
surplus \(\sigma\) has \(z_{ij}\ge-1\), since the
crossing costs at least one and at most
\(2z_{ij}+4-\sigma\). So its crossing to the bare
mate costs at least \(-1+(10-\sigma)-1=8-\sigma\).
Its matching sum is too large. All four bare give
both matching sums at least \(2(d-2)\ge10\). With
all four nonbare subtract one from every surplus to
apply the [weighted chart](weighted_chart.md).
This forces equal minima, original surplus one and
a two-edge route on each side, impossible by the
[surplus-one sibling comparison](weighted_strict.md).

The [short three-terminal classification and arm argument](arm_distance.md)
exclude this last no-interior-pair case completely.
