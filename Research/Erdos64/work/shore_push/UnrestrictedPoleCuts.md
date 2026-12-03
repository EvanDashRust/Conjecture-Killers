# Separators of a minimum ordinary two-pole

Assume that there exists a finite nonempty simple connected dyadic-free
graph of minimum degree at least two with at most two degree-two vertices.
This class includes every connected counterexample of minimum degree
at least three. Minimize the pair (order, number of edges) lexicographically
over the class and call the result $H$. If $H$ has just one degree-two
vertex, delete it: its two distinct neighbors formerly had degree at
least three, so each nonempty remaining component is in the class and
is smaller. With no degree-two vertex, deleting any edge gives either
a smaller component in the class or a connected graph with one fewer
edge in the class. Hence $H$ has exactly two degree-two terminals $s,t$.
The existence of such a two-deficient graph by itself does not construct
a graph of minimum degree three.

A nonempty smaller graph of total deficiency $\sum_v(3-d(v))_+\le2$
is impossible whenever it is dyadic-free. If there is a leaf, it is the
unique deficient site and deleting it leaves a nonempty graph with at
most one degree-two site. No isolated vertex fits that deficiency bound.
Use any remaining component.

If $s,t$ were adjacent, delete them both; there are at most two other
lost incidences, and the remainder is nonempty by the degree assumptions
and simplicity. Hence $F=H+st$ is simple. For a separator $W$ of size
at most three in $F$, take any nonempty union $U$ of components of
$F-W$ with no surviving terminal and with at least one omitted component.
Such a choice exists for any separation, since surviving terminals are
adjacent in $F$ whenever both survive. All incidences from $U$ into $W$
are physical edges of $H$.

Retain $U$ and each $w\in W$ with at least two neighbors there. Omit
edges inside $W$. Each one-contact $w$ costs at most one deficiency
unit at its former neighbor, and each two-contact $w$ costs one unit
at $w$ itself. Higher-contact and zero-contact types cost nothing.
At size at most two the result is impossible, proving 3-connectivity.
The order of $F$ is at least four by its minimum degree and simplicity.

When $|W|=3$, every $w$ has one or two contacts and all three
deficiency units must actually occur. A one-contact $w$ therefore
attaches to a vertex cubic in $H$. If two such attachments coincide
there, the site is a leaf or an isolated vertex. Deleting the leaf saves
at least one unit and leaves a nonempty graph. An isolated vertex accounts
for all three units; deleting it works unless nothing remains.
Consequently the unique exception is $U=\{v\}$, where $v$ is cubic
and $W=N_F(v)$. All three attachments coincide in this case.

For a component $U$ of size at least two the retained graph is a
genuine smaller three-pole with distinct degree-two sites. It is
2-connected: in a connected graph of minimum degree two, each end block
must have at least two deficient sites other than its articulation, or
that block alone has at most two deficient sites.

The physical edges of $H[W]$ form a matching on one-contact types.
To see this, add to the preceding shell all ends of proposed internal
edges, restore their $U$ incidences, and keep those internal edges.
At each $w$ of internal degree $r>0$ this now costs
$(3-|N(w)\cap U|-r)_+$, including all its formerly lost incidences.
Either an incident two-contact site or a site with $r\ge2$ saves a unit,
which is impossible. This argument works for the isolated exception as
well, since retaining an internal edge and its two ends gives a nonempty
shell. It applies only to physical edges, never to the added $st$.

If a marked component $M$ exists, let $U$ be the union of all others.
Then

$$ |N_H(w)\cap M|\ \ge\ d_H(w)-2 \qquad(w\in W). $$

Indeed $w$ has at most two neighbors in $U\cup W$. There are at most
two unmarked components, since each requires a neighbor of each $w$.
If there are two, each has exactly one edge to every $w$, and at most
one is a singleton since two would give $K_{2,3}$. If no marked component
exists, both terminals are in $W$. Their degree two and the necessity
of one contact in every component show there are exactly two components
and $H[W]$ is empty. The remaining separator vertex has degree at most
four, by the per-component two-contact bound.

## Acyclic sides

For an unmarked component $C$ of order $k$ and cycle rank
$h=|E(C)|-k+1$, put $d=\#\{w\in W: |N(w)\cap C|=2\}$.
Counting internal and boundary edges gives the equality

$$k+\sum_{v\in C}(d_H(v)-3)=2h+1+d\le2h+4.$$

In particular, every acyclic $C$ is a singleton, an edge, or a four-site
path. For a tree the bound gives $k\le4$. Leaves have at least two
neighbors among the three sites of $W$. Two leaves at distance two would
share a neighbor there and form a square, excluding the three-site
path and the four-site star.

On an isolated edge, write the $W$-sets of its ends as $\{A,B\},\{A,C\}$;
two common neighbors would give a square. The retained three-pole
is a triangle. For a four-site path $x,y,z,v$, equality forces every
site cubic and every separator vertex to have two contacts. Take the
same notation for the leaf sets at $x,v$. To avoid a square using a
distance-two pair, $y$ must attach to $B$ and $z$ to $C$. The resulting
shell is the seven-site three-pole with triangles on $xy$ and $zv$,
linked by $yz$ and $x$–$A$–$v$. Its $AB,AC,BC$ path menus are
$[2,6],[2,6],[3,6]$. In each of the two nontrivial acyclic cases the
physical graph $H[W]$ is empty: on the edge side its sole remaining
candidate $BC$ creates a square, and on the four-site path all three
separator sites have two contacts.
