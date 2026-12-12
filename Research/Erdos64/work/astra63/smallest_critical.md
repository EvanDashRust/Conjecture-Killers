# The smallest critical subgraph

Work in the 2-connected branch of a [globally least narrow
graph](critical_general.md) \(H\), with the order and size
convention there. Among all **proper subgraphs of smaller order**
of \(H\) that are connected, have two distinct terminals of
degree at least two, all other degrees at least three, and
maximum terminal length at most twice the distance plus one,
choose \(Y\) minimizing order and then size. The preceding
theorem proves existence. Its terminal maximum is exactly
\(2d+1\) at terminal distance \(d\), by the choice of \(H\).

## The underlying graph

The graph \(Y\) is 2-connected. Indeed any component off
the block chain between the terminals is joined at a single
site \(x\). Keeping it and \(x\), then attaching a fresh
triangle at \(x\) with the two new sites as terminals would
be narrow. There are at least three old vertices outside
the component. If \(x\) is a terminal and only the two
terminals were outside, the other terminal could not have
degree two. Hence the new graph has at most \(|Y|\) vertices
and contradicts the choice of \(H\). In the remaining
chain the first and last blocks cannot be bridges and
no two bridges are consecutive. If there are \(k\ge2\)
nonbridges, each contributes at least two to the maximum
minus twice the minimum by the choice of \(Y\), while each
of at most \(k-1\) bridges costs one. Independent choices
concatenate at single junctions, giving a contradiction.

The [nine-edge spread](disjoint_core.md#a-strict-spread-threshold)
gives \(d\ge8\), so the two terminals are nonadjacent.
More generally every proper physical two-contact piece of
smaller order inside \(Y\) with all interior degrees at least
three and 2-connected completion by the end edge has
\[
                B=2D-1+\sigma,\qquad \sigma\ge1
\]
for its terminal maximum and minimum, unless a bare edge.
This is the [block count](critical_general.md#private-pieces)
using the present minimality. In particular \(\sigma=1\)
requires precisely one nonbridge between two compulsory
end edges, since with \(k\) nonbridges the lower bound for
\(B-2D\) is \(2k-(k+1)\). The nonbridge then has
maximum twice its minimum plus two.

Deleting the two terminals leaves a connected graph.
Otherwise every component with the terminals restored
is a two-contact piece as above by 2-connectivity. Its
minimum \(D\ge d\) satisfies \(2D\le2d+1\), hence
\(D=d\). For dyadic \(d\) two shortest paths in different
pieces give a dyadic cycle. Otherwise identify the terminals
in each piece separately, creating no loops or multiple
edges. Only the identified site might be bivalent. Attach
a fresh triangle there with the new vertices as terminals.
The order is smaller than \(|H|\), since at least one
site of \(Y\) is omitted even before identification.
Thus a forced dyadic cycle opens to a dyadic terminal path
in the piece. The interval \([d,2d+1]\) contains a unique
dyadic when \(d\) is not dyadic. Two pieces now give a
dyadic cycle again.

## Core

Apply the [same pruning](core_detour.md#core-and-arms)
in \(Y\). Its geometric proof used only 2-connectivity
and connected terminal deletion. The new arm bounds apply
to every nonbare arm. With the old notation, the crossing
bound for every simple physical path of length \(h\) is
\[
              z_{ij}=d-a_i-b_j,\qquad
              z_{ij}\le h\le 2z_{ij}+3-\sigma_i-\tau_j .
\]
Pruning retains genuine arms with private interiors.
Deletion of an arm, with endpoints retained, still gives
a contradiction whenever the remaining connected graph
has sufficient degrees. Indeed maximum terminal length
cannot increase and minimum length cannot decrease.
We chose \(Y\) by order and size among connected graphs.
Thus a common mark is a leaf if either side has more
than two marks. In the disjoint case a mark on such
a side has degree two in the core by the same argument
and the [critical chart proof](critical_chart.md), which
also gives an interior separating pair.

## At least two common marks

For two common marks \(x,y\), set
\(p=-z_{xx}, q=-z_{yy}\), both nonnegative by the
zero crossings. Every simple \(x,y\) path of length \(h\)
satisfies
\[
                 2h\le 6-2p-2q-\Sigma ,
\]
with \(\Sigma\) summing their four arm surpluses.
At each site at least one arm is nonbare by \(d\ge8\),
so \(\Sigma\ge2\). If \(h=2\) then \(\Sigma=2\),
and exactly one arm at each site is bare. Those arms
cannot be on opposite sides since that gives \(d\le4\),
and on the same side they close a square. Thus the only
path between the common sites is a single edge. There
cannot be a third common site. If either side is larger
than two this edge joins two leaves, impossible. With two
marks each, deletion of either site leaves every component
containing the other. Consequently the core is this edge.

Comparing the longest crossed paths with twice each
shortest direct route plus one gives, for example,
\[
     2(a_x-a_y)+\sigma_x+\tau_y\le2.
\]
If \(a_x>a_y\) then the larger arm is nonbare, impossible.
Thus the minima agree on each side, and the two crossed
surplus sums are at most two.

Neither side can be bare. Indeed a bare arm forces its
mate bare by the equal minima and eleven-edge maximum
bound for nonbare arms. The opposite arms would then
have common minimum \(m\ge7\), maxima \(2m\) or
\(2m+1\), and physically available closing offsets one
and two. The [fusion and shifted tests](core_detour.md#two-arms-on-the-same-side)
apply because each arm's mate alone supplies enough omitted
vertices to compare with \(H\). If \(m\) is nondyadic,
let \(D>m\) be the next dyadic. At \(m=D-1\) use both
minima plus two. Otherwise one arm supplies \(D\)
and the other \(D-1\) or \(D-2\) since \(2m+3<2D\).
If \(m\) is dyadic, both shifted tests supply \(2m-1\)
or \(2m-2\). A maximum \(2m\) closes with either choice
on the opposite arm. With both maxima \(2m+1\), a value
\(2m-2\) closes with the opposite maximum, and otherwise
both \(2m-1\) close together. Each alternative gives a
dyadic.

Hence all four arms are nonbare with surplus one. The
block count above gives a single nonbridge and both end
edges compulsory in each. The **side** calculation in
[the phase argument](../shore_push/FourStemPhases.md)
applies. It uses the physical triangle on the side,
the two leaf edges and the smaller comparisons with
\(H\), all available here. Each side has common minimum
\(m=D\) or \(D+1\) with \(D\) dyadic, maximum \(2m\),
and length \(2D\) available on each arm. This is type
II or III there. We do not use the subsequent scale
argument for a type I side.

In fact **both types** supply \(2D-2\) as well.
The shifted test supplies \(2D-1\) or \(2D-2\), and
\(2D-1\) would close with the mate's \(2D\) over the
central edge. Here \(D\ge8\) by \(2m\ge11\).
For the outer cycle equal scales are impossible using
\(2D\) on each arm. For scales \(D,2D\) the larger
side has its two minima totaling \(4D\) or \(4D+2\),
complemented to \(8D\) by \(4D\) or \(4D-2\) on the
smaller side. Thus the two scales differ by a factor at
least four. In particular, with \(E\) the larger,
\[
             E+8\le d\le E+E/4+2,
\]
so neither \(d\) nor \(d+2\) is dyadic.

## Result

The [one common mark proof](critical_common.md) rules out
the remaining overlap of the mark sets. Therefore \(Y\)
has a two-site terminal separator distinct from either
neighborhood. In the diamond case take the two core sites,
since every arm has both ends compulsory and nonempty
interior. Otherwise the [disjoint chart selection](critical_chart.md)
gives an interior pair in the 2-connected core. As in
the original projection, it cannot be a terminal neighborhood
since it does not contain all marks of either side.
