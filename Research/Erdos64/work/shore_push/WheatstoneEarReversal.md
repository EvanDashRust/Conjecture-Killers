# Comparable terminal spans can require arbitrarily many separate reversals

This written construction tests the geometry of ear substitutions. Its final physical graph is simple, 2-connected, and subcubic. It has vertices of degree two and a simple dyadic cycle. Its two shores contain no internal simple dyadic cycle. Both shores have the same, unique, longest terminal spine. The unique dyadic crossing path on each shore must run backwards along at least $m$ separate segments of its longest spine, for arbitrarily large $m$.

## One sector

Take distinct sites $s,t,x,y$ and replace $sx,sy,xt,yt,xy$ by internally disjoint paths with respective physical lengths $(3,1,1,8,5)u$. The paths between $s$ and $t$ have four possible orders of branch sites. Their lengths are

| Order | Length | Order on the longest spine |
|---|---:|---|
| $s,x,t$ | $4u$ | increasing |
| $s,y,x,t$ | $7u$ | reversed between $y$ and $x$ |
| $s,y,t$ | $9u$ | increasing |
| $s,x,y,t$ | $16u$ | unique longest |

Every terminal path and cycle is accounted for by suppressing the private subdivisions. The three internal cycles have lengths $9u,13u,14u$. For every positive integer $u$ each contains an odd divisor greater than one. For two unit-scale sectors joined at corresponding terminals by two seam edges the unique dyadic has length $7+7+2=16$. It physically travels from $y$ to $x$ on both shores. Each shore contains 13 interior sites of degree two. The complete joined graph has 34 vertices and 38 edges. The saved certificate lists all 22 simple cycles by length and the unique dyadic by vertex list. [Physical edge list and winding checks](wheatstone_ear_reversal.json)

## Arbitrarily many reversals

Choose $m$ to be a positive power of two and use $m$ disjoint sectors in order per shore. Set

$$u_i=9m\,64^i,\quad 0\le i<m,\qquad U=\sum_i u_i=\frac{m(64^m-1)}7.$$

Join the $t$ terminal of sector $i$ by a single physical edge to the $s$ terminal of the next sector. The first $s$ and last $t$ are the seam endpoints. Make a second copy and join corresponding seam endpoints by one edge apiece. A simple internal cycle stays in one sector. Each sector is 2-connected, and the cyclic order of the sectors in the assembled host gives connectivity after deletion of any one vertex. In detail, an interior deletion preserves the connection between the two surviving terminals of each sector. A terminal deletion removes one connection around the ring, and the rest of that sector still joins the other terminal. The assembled graph stays connected. The same argument applies to a single shore capped at its endpoints.

Every winding cycle picks one simple terminal path in every sector on each shore. The longest span on each shore is $16U+m-1\ge15$ and the unique longest spine uses $s,x,y,t$ at every sector. The winding lengths have exactly the form

$$2m+\sum_i c_i u_i,\qquad
c_i\in\{8,11,13,14,16,18,20,23,25,32\}.$$

The $2m$ actual joining edges include two seam edges. Put $D=14U+2m=2m64^m$, a power of two. The smallest winding length exceeds $D/2$ and the largest is below $4D$. The alternative $2D$ is impossible, since every winding length is $2m$ modulo $9m$, while $2D$ is $4m$ modulo $9m$. To reach $D$, division by $9m$ gives $\sum_i c_i64^i=14\sum_i64^i$. Base-64 uniqueness forces $c_i=14$ everywhere. Only $7+7$ gives $14$. Thus both shores must reverse the physical $xy$ segment of every independent sector. These reversed spine segments are separated by joining edges traversed in the increasing direction. In particular switches with any fixed bound on separate decreasing runs cannot recover a winding dyadic in this family.

All actual seam terminals have degree three in the joined host. The remaining degree-two sites are private subdivision vertices, numbering $\sum_i(18u_i-5)$ per shore. This is also why the example supplies no conclusion about globally least unrestricted counterexamples. A fixed vertex set per sector has odd order $18u_i-1$, so two bivalent roots plus otherwise cubic degrees on exactly those sites cannot hold even by parity. With several sectors this last parity observation alone need not apply to the entire shore.

## Replay

    python work/shore_push/wheatstone_ear_reversal.py --check work/shore_push/wheatstone_ear_reversal.json

The checker enumerates the simple physical paths and cycles in the unit example, checks single-vertex deletions, and separately evaluates all 16, 256 and 65,536 digit choices for $m=1,2,4$. The all-$m$ claim follows from the written radix argument.
