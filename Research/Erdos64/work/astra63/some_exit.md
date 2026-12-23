# Full and partial mesh from a single unspecified good exit

This finite replacement for both versions of exterior_mesh.md uses
neither T3 nor a two-sided weighted lemma.

Let W be a finite connected simple graph with edges to distinct real
labels, each label used at least once. A label can have many neighbors.
All paths are simple. Fix h≥1 and suppose the following.

* Each ear between different labels x,y, internal to W, has length
  between |x−y|−h and 2|x−y|+h.
* For every vertex r of W and every component C of W−r seeing at least
  one label, some label x seen in C admits a tail from r to x internal
  to C with length at least 2|f(r)−x|−h. Here f is 1-Lipschitz on W
  and every tail from any r to any y has length at least |f(r)−y|−h.

Such an f is available from exterior_mesh.md by splitting labels into
leaves and taking the minimum of x plus distance from a leaf at x.
Then the second assumption, enlarging h by a constant factor if needed,
follows under the physical exits hypotheses of weighted_exit.md or
terminal_losses.md applied to C plus r with only the label edges at C.
All interior vertices of C retain all W and label incidences, and the
root r is allowed to lose incidences. A direct contact r,x gives
|f(r)−x|≤1+h≤2h. Regard it as a separate good direction with error
4h since its price 1 is at least 2|f(r)−x|−4h.

Call w live if it has a fan to three distinct labels, internal to W,
with arms meeting only at w. **No connected component of the graph
induced by live sites can have feet straddling a gap longer than 1000h
between consecutive labels of the original W.** In particular if every
nonempty subset of W has at least three external neighbors, counting
each label only once, all vertices are live by the vertex fan theorem
and every consecutive gap is at most 1000h.

Suppose a larger gap exists. Translate and divide coordinates and
lengths by this gap, writing 0,1 for its ends. Below h is the rescaled
error, strictly less than .001, and an edge has length at most h.
No label lies strictly between 0 and 1. We prove the stronger assertion
that no live w has f(w) in [.4,.6]. This suffices by the step size and
the coordinate bounds at the two feet of a straddling component.

## Three vertices

For three distinct vertices e,p,q in a nonbridge block let l(e,p)
be the longest path length between those vertices in the block,
and similarly for other pairs. Then

    l(e,p)+l(e,q) ≥ 3|f(p)−f(q)|.                          (i)

Indeed a cycle through them gives this by complementary arcs, counting
the p to q arc avoiding e twice and the rest once. Otherwise take a
theta with the three vertices on different open arms, by a two-fan
from e to a cycle through p,q. If the p,q,e arms have lengths a,b,c
then the two means over paths using the entire opposite arm sum to
3(a+b)/2+c, and a+b≥2|f(p)−f(q)|. Also any specified third vertex
can be visited en route between either pair by two-connectivity.

## An inequality anchored at the entrance

Fix C as in the hypothesis, t=f(r), and let U(x) be the maximum length
of such a tail from r to x through C. Split the labels seen in C into
two nonempty classes X and Y and put

    L = max over X of U(x)+2x,    R = max over Y of U(y)−2y.

Then

    L+R ≥ −8h,    2L+R ≥ 2t−12h,    L+2R ≥ −2t−12h.      (ii)

Root the block decomposition of C plus r at r, with direct labels
treated as separate pendant leaves, one per incidence. Blocks here
include bridges. At a vertex other than r its outward directions are
its direct labels and components beyond it, away from r. Each such
component is also a full component upon deleting that vertex in W.
At r all of C starts in a single block because C is connected.

Take a deepest block whose descendants, including the outward
directions at its nonentrance vertices, see both classes. Every
outward direction there with labels is monochromatic by maximal
depth. Select one of each class. Let e be the entrance vertex and
let p,q be the two vertices where these directions attach, in X,Y
order. They may be the same vertex, but neither equals e. Write
P=f(p), Q=f(q). Choose a path from r to e down the block chain of
length d. Extend it in the block by a longest e to p or e to q path
of length l_p or l_q, then by a good tail of the chosen direction.
These are separate maximizations, not required to be simultaneous.
All paths lift simply because the prefix, one block and its attached
directions meet only at their prescribed boundary vertices. Therefore

    L+4h ≥ d+l_p+2P ≥ t+P,
    R+4h ≥ d+l_q−2Q ≥ −t−Q.

If p differs from q this is a nonbridge block. By (i) we have
l_p+l_q≥3|P−Q|. Also one can visit q en route from e to p, and p
en route to q. Hence

    2d+l_p+l_q ≥ |t−P|+|t−Q|+2|P−Q|.

Both path estimates hold trivially for p=q too. Thus

    E = L+R+8h ≥ max(|P−Q|, |P+Q−2t|).

In particular P≥t−E and Q≤t+E, proving (ii). No error has been
accumulated along the intervening block chain.

## Ports at a hypothetical live w with f(w) in [.4,.6]

If two arms of a witnessing fan start in the same component of W−w,
their first two edges lie on a common cycle through w, hence in a
common nonbridge block B. Use this B. At each vertex r of B, its
outward directions are direct contacts and components outside B
attached there. A component outside B has just one attaching vertex
in B and is a component of W−r. Ignore directions with no labels.
Call a vertex having at least one remaining direction a port. The fan
gives three distinct ports supporting three distinct labels. Indeed
each arm using B exits at a different port, and an arm leaving at w
itself uses w as a port. Arms cannot return to B after exiting it.

If instead the three arms use three distinct directions at w, use
one formal port per label-bearing direction of w, where a direction
is a component of W−w or one direct label. Assign all these ports
coordinate f(w), with internal path lengths zero. This again gives
three distinct ports supporting three distinct labels.

In either model every original label is supported at some port,
and tails at different ports with distinct labels can always be
joined via any simple path in B between them to give a proper ear.
For formal ports they meet just at w. All the block inequalities
used below hold also for formal ports at the same coordinate. Let
m,M be the minimum and maximum coordinates of the whole block
(or both equal f(w)). We have M≥.4, m≤.6.

## Case 1. Distinct ports p,q support 0,1 respectively

Fix such tails. For another port r put t=f(r). Prefix each fixed
tail by a longest path in B from r to its port, obtaining two lengths
A,D respectively. Each of these observers avoids each direction at
r except for the start. They need not avoid one another.

Any prescribed vertex of B can be visited on a p to q path there.
The ear bounds therefore give −.5−1.5h≤t≤1.5+1.5h. By passing via
a point attaining M or m as appropriate, one has

    A ≥ max(|t|, 2M−t)−h,      D ≥ max(|1−t|, 1+t−2m)−h.   (iii)

Every label of every direction at r belongs to {0,1}. Suppose a
direction has some label below 0. If all are below 0 a good exit
(possibly direct) combined with A gives A+2t≤5h, contradicting
A+2t≥2M+t−h≥.3−2.5h. Otherwise split at 0 with X all labels below
0 and Y the rest. Applying the observer A to X, D to 0 and A to
labels at least 1 gives

    L ≤ −A+h,    R ≤ max(2−D,−A)+h.

By (ii), either 3A+2t≤15h or 2A+D+2t≤2+15h. But (iii) gives
3A+2t≥5M−3h and 2A+D+2t≥1+3M−3h, both impossible.
Reflection about 1/2 excludes labels above 1.

There is a third port, say supporting 0 after reflection. Use it
instead of p with q unchanged. This proves that all labels supported
by p are also in {0,1}. If any two distinct ports other than q
support 0 and 1 respectively, reuse those as observers to conclude
the same about q. Then there are only two labels, impossible.
Otherwise all ports except q support only 0. Indeed at least two
of them support 0, so any 1 there would give the required pair.
This also contradicts the three distinct matched ports. In particular
a third direction supporting both 0 and 1 is covered by these
independent observer choices.

## Case 2. Both labels 0,1 are supported only by one port p

Take any direction at any port r other than p. Its good exit c
satisfies either c<0 or c>1. In the former case put T_r=−f(r)
and let D_r be l(r,p) plus a fixed tail from p to 0. Combining
the good exit with this observer gives

    D_r ≤ 2T_r+5h,    D_r ≥ 2M+T_r−h,
    T_r ≥ 2M−6h.                                           (iv)

The lower bound uses a route in B via the maximum M. In the latter
case use reflection, obtaining T_r=f(r)−1≥2(1−m)−6h and the same
upper bound for the observer to 1. No port admits both kinds.
If ports r,s have opposite kinds then (i) gives

    3(1+T_r+T_s) ≤ l(r,p)+l(s,p) ≤ 2(T_r+T_s)+10h,

impossible. Hence assume all are of the former kind.

Take any two such ports r,s. Using an r to p route via s gives
D_r≥2T_s−T_r−h, so T_s≤1.5T_r+3h. The reverse holds as well.
If the chosen good exits at r,s have different labels, combining
them with a longest internal path gives

    T_r+T_s+2M ≤ l(r,s) ≤ 2|T_r−T_s|+9h.

The lower bound uses a route via M. The upper bound follows from
the ear bound and the two good prices by the triangle inequality.
These bounds contradict the ratio estimates and (iv). There are
at least two ports besides p, so all chosen good exits at every
direction there have a common label c, including multiple directions
at any one port.

It remains to exclude additional hidden labels. Fix any direction at
r, a different port s outside p, and an observer to c of length A
via a longest r to s path and the good tail at s. Write D=D_r.
Then

    A ≥ T_r+T_s+2M,    A+2c ≥ T_r−T_s+2M−4h,
    D ≥ 2T_s−T_r−h.

The second bound uses that the exit at s has length at least
2(−T_s−c)−4h. If the direction at r has labels greater than c,
split into labels at most c and the rest. The direction contains c.
The observer to 0 for the first class and to c for the second give

    L ≤ −D+h,    R ≤ −A−2c+h.

By (ii), D+2A+4c≤−2T_r+15h. But the displayed lower bounds give
D+2A+4c≥T_r+4M−9h, impossible. If there remain labels below c,
split into those and the singleton c. Now

    L ≤ 2c−A+h,    R ≤ −4c−D+h.

Inequality (ii) gives 2A+D≤2T_r+15h, again impossible. Thus every
port except p supports only c. This contradicts the three distinct
matched ports and completes the proof.
