# Equal-order cut shores and bounded terminal padding

Let a dyadic length mean a power of two at least four. For every dyadic
$K\ge4096$, there are two simple, 2-connected subcubic graphs with two
marked nonadjacent degree-two vertices, both of order $m=63K/2-4$, with
these exact sets of simple path lengths between their marks (integer intervals):

    A = {3K/2} ∪ [3K, 4K]
    B = {5K/2, 13K−1} ∪ [15K, 16K].

Both graphs avoid every internal dyadic cycle. They have additional interior
degree-two vertices. The result is an obstruction to arguments using only
the terminal length sets, the shore orders, internal avoidance and terminal
degrees. These examples do not satisfy the interior minimum-degree condition
for actual counterexample shores.

## Arithmetic

Write $a=3K/2, c=5K/2, b=13K-1$. The six pieces of $A+B+2$ are

    4K+2, 29K/2+1, [33K/2+2, 35K/2+2],
    [11K/2+2, 13K/2+2], [16K+1, 17K+1], [18K+2, 20K+2].

Each lies strictly between consecutive powers of two. Nevertheless each menu
meets a dyadic after every cap length from zero to $K$, using its interval
maximum $M=4K$ or $16K$. The only one-edge cap exponents of the two shores
are different. Each menu has consecutive values and
$(\max+1)/(\min+1)>2$. For two like menus, $T+T+j$ contains $2M$ for
$j=0,1,2$. The mixed sets $A+B$ and $A+B+1$ contain $16K$, since
$b=13K-1$ and both $3K+1,3K$ belong to $A$.

## Graph realization

For $A$ take disjoint-interior parallel paths of lengths $a$ and $3K$.
On $K$ vertex-disjoint interior edges of the long path, keep the edge and
add a length-two detour with a private middle. The terminal menu is $A$.
The internal cycles are triangles or have length in $a+[3K,4K]\subset(4K,8K)$.
The order is $11K/2$.

For $B$ put a $c$-edge path in parallel with the following network.
Its two unit stems join the marks to two private vertices $u,v$. Between
$u,v$ run paths of lengths $13K-3$ and $15K-2$, with the same $K$
private triangle detours on disjoint interior edges of the latter path.
The exact outer menu is $B$. The cycles besides triangles have lengths in

    [28K−5,29K−5], 31K/2−1, [35K/2,37K/2].

These miss every dyadic. The order is $c+b+(15K-3)+K=63K/2-4$.

To equalize orders, replace disjoint edge intervals on the short path of
$A$ by the following networks. Let $N_0$ be a three-edge path. To form
$N_{j+1}$, identify corresponding terminal pairs of two disjoint copies of
$N_j$, and give each of the two merged vertices a new terminal leaf.
Then $N_j$ has $4\cdot2^j$ vertices, its two terminals have degree one,
and every terminal path has length $2j+3$. Each new cycle outside the
two copies has length $2(2j+3)$, which is twice an odd integer at least
three. No parallel edges arise and all degrees are at most three.
Replacing a length-$(2j+3)$ segment by $N_j$ adds
$4\cdot2^j-(2j+4)$ sites and preserves the menu and internal avoidance.

The required increment is $Δ=26K-4$. Use $q=\lfloorΔ/494\rfloor$
copies of $N_7$ and $z=(Δ-494q)/2\le246$ copies of $N_1$.
They fit on the short path, because
$17q+5z\le(221/247)K+1230\le3K/2$. Consecutive replacement intervals
may share one endpoint. All vertices in the resulting graph lie on simple
terminal paths. Each of its two top-level parallel branches has disjoint
interior from the other, so deleting any one vertex leaves a connected graph.
The same applies to $B$.

## Saturated comparisons at smaller order

Allow any number of intact source copies of order $m$, each of either
type, arbitrary identifications among their marked sites, and an arbitrary
simple external connector graph on the resulting marks and fresh sites.
No new edge touches a private source vertex. The saturation requirements
on this terminal data are that each unfused mark gains an edge and each
fresh site has degree at least three. For genuine ordinary poles these
would enable a minimum-degree-three comparison. A hit means a dyadic
cycle supplied by the designated donor paths or independently forced
inside the small connector by global minimality.

* At order strictly below $2m$, at most two donors fit. Three donors leave
  at least $3(m-2)+1>2m$ sites after all identifications. Fusing the two
  marks of any one donor closes a simple path of length $M$. A new direct
  edge across an unfused donor closes a path of length $M-1$.
* With two donors, at least one cross-donor identification is necessary.
  In the absence of a within-donor fusion, two cross identifications
  already realize $T+U$. A single cross identification leaves three
  marks and no room for fresh sites. If the shared site is joined to
  either other mark, a one-edge cap wins. Otherwise the remaining two
  marks must be joined for saturation, realizing $T+U+1$.
* With a single donor and at most $K-1$ fresh sites, either the marks are
  fused or any external path between them has a simple representative of
  length between 1 and $K$; the corresponding cap wins. If there is no
  such path, saturation at a mark $x$ gives a nontrivial external component
  attached to that mark alone. All its vertices other than $x$ have degree
  at least three. If $x$ has external degree one, delete it; only its
  neighbor may then have degree two. If $x$ has degree two, retain it.
  A nonempty graph with one degree-two vertex and all others of degree at
  least three gives a simple minimum-degree-three graph by identifying the
  exceptional vertices of two disjoint copies. A simple cycle stays in one
  copy. If no vertex has degree two, the component itself suffices. All
  these independent comparison graphs have order at most $2K-1<2m$,
  so a globally least counterexample cannot rely on their being dyadic-free.

At order *equal* to $2m$, the only two-donor saturation avoiding a hit
is a perfect matching of the four distinct ports across two donors of
different menu types (either pairing). Indeed, with no identifications
there are no fresh sites. Besides a direct cap, any port joined to both
opposite ports gives a two-edge cap, leaving only a perfect matching.
Like menus hit at shift two. With one cross identification and one fresh
site, its degree-three requirement forces it to join all three remaining
marks, producing a two-edge cap. More identifications were settled above.

Consequently the two-edge seam cannot be synchronized from these scalar
data by *any* smaller two-or-more-donor comparison, even allowing arbitrary
high-degree terminal identifications and connector topology. The same holds
for every single-donor pad with at most $K-1=(2/63)(m+4)-1$ fresh sites.
This leaves large single-donor pads, interior attachment or deletion, and
minimum-degree constraints inside genuine shores as possible sources of
additional information.

## Puncturing both donors

Delete one terminal from each donor and match the three resulting marked
sites across the cut by three unit edges. Exactly three of the six
bijections give an internally dyadic-free graph of order $2m-2$.

On each side, call the surviving terminal $t$ and the former neighbors
of the deleted terminal $u,v$, with $u$ on the single-length branch.
Write the two original branch menus as $X,Y$. The puncture has these exact
pair menus in order $tu,tv,uv$:

$$ X-1,\qquad Y-1,\qquad X+Y-2 . $$

Indeed, the two branches share just the terminals. After deletion, every
$u$–$v$ path passes through $t$, and one can freely combine its two pieces.
Restoring the deleted edge shows the exact one-unit shifts even when a
replacement network starts at that terminal. The calculation applies at
either end of either donor.

Set $I=[3K,4K]$ and $J=\{13K-1\}\cup[15K,16K]$. Thus the left
branch menus are $\{a\}, I$ and the right menus are $\{c\},J$.
The following entries are the physical cycle lengths for the indicated
port pairs if those same two cross-edges are present. Each entry includes
the two joins.

| A pair / B pair | $tu$ | $tv$ | $uv$ |
|---|---|---|---|
| $tu$ | $a+c$ | $a+J$ | $a+c+J-1$ |
| $tv$ | $I+c$ | $I+J$ | $I+c+J-1$ |
| $uv$ | $a+I+c-1$ | $a+I+J-1$ | $a+I+c+J-2$ |

Only two entries hit a power. The top-left entry is $4K$ and the center
entry contains $16K$ from $(3K+1)+(13K-1)$. Of the others, the bottom-left
entry is $[7K-1,8K-1]$. The top-middle entry comprises one value between
$8K$ and $16K$ and an interval between $16K$ and $32K$. The middle-left
entry lies strictly between $4K$ and $8K$. The other four entries are
strictly between $16K$ and $32K$.

A crossing simple cycle uses exactly two of the three joining edges.
On the three pairs $tu,tv,uv$, the bijection therefore avoids a dyadic
exactly when it fixes neither of the first two pairs. All permutations of
the three pairs come from distinct permutations of the three vertices.
The transposition of the first two pairs and both three-cycles succeed.
In particular one can simply match $t$ to $t$ and exchange $u$ and $v$.
Cycles lying on one side were already excluded before puncturing.

For true degree-three-interior ordinary poles with the same boundary
orders, the three unit edges after puncturing restore minimum degree three
and the order decreases by two. Thus leastness imposes a genuine further
restriction: every bijection of the three port-pair menus must have a dyadic
in at least one matched entry. The scalar examples fail that restriction.
