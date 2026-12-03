# A singular ordering with gaps at every relevant dyadic endpoint scale

The physical cell-shortening theorem works for arbitrary ordering if a baseline rectangle has an even surplus in the attainable interval. The following example isolates a geometric obstruction to *choosing the two endpoint rungs*. It does not rule out stronger shortenings in the cells, different initial circuits, or dyadics contained elsewhere. [Cell-shortening theorem](ScrambledCellLosses.md)

## A limiting ordering

Take a uniform random variable $X$ on $[0,1]$, using independent fair binary digits. Define $Y$ by complementing every odd-position binary digit and retaining the even-position digits. Both marginals are uniform. The support is the compact image of all infinite digit sequences; using both expansions at dyadic endpoints causes no problem. Put $U=X+Y$, $V=X-Y$. Differences of $U$ depend only on even input digits, and differences of $V$ only on odd input digits. Each nonzero absolute difference in either coordinate therefore belongs to

$$\bigcup_{q\in\mathbb Z}2^q E,\qquad
E=\left\{1+\sum_{r\ge1}e_r4^{-r}: e_r\in\{-1,0,1\}\right\}.$$

To see this, factor out the first nonzero signed binary-place contribution, which is a power of two, and choose the sign making it positive. Remaining contributing positions have gaps two, giving successive powers of $1/4$. Every Manhattan distance between two support points belongs to the same union, since it equals $\max(|\Delta U|,|\Delta V|)$. The set $E$ lies in $[2/3,4/3]$ and misses $(13/12,7/6)$. If the first fractional coefficient vanishes, the rest has magnitude at most $1/12$. If it is positive, the fractional part is at least $1/4-1/12$, and a negative first coefficient is smaller. Successive scaled hulls meet only at their endpoints. Thus this open gap, and each of its dyadic dilates, contains no support distance.

For example, at any target $D=(9/8)2^q$ every support distance $z\ge D$ satisfies $z-D\ge z/28$. Since the mass of its open axis-parallel rectangle is at most $\min(|\Delta X|,|\Delta Y|)\le z/2$, surplus is at least one fourteenth of that mass. An arbitrarily accurate approximation *from above relative to interior mass* does not follow from uniform marginals.

## Finite strips where the actual guaranteed shortening window is too short

Take $4^m$ equal cells along each rail. Match interval number $i$ on the top to interval $\pi_m(i)$ below by complementing alternating bits of its $2m$-bit integer address, for $0\le i<4^m$. Let each cell have $K=7\cdot 2^r\ge56$ sites on each rail, with any internal matching. The finite-digit versions of the same calculations show that every positive distance in cell coordinates,

$$z=|i-j|+|\pi_m(i)-\pi_m(j)|,$$

lies in $\bigcup 2^q E$. For any physical dyadic $D$, the cell-coordinate value $D/K$ is $(8/7)2^q$ for some $q$. The number $8/7$ lies strictly in the forbidden gap. If $Kz\ge D$ then

$$Kz-D\ge Kz/49,$$

using the next allowed upper value $7/6$. If $Kz<D$, then $Kz\le91D/96$ using the preceding lower value $13/12$. The physical rectangular cycle on arbitrary endpoint rungs in cells $i,j$ has baseline length $B$ differing from $Kz$ by at most $2K$: the two within-cell coordinate errors are at most $K-1$ each, and the two closing rungs contribute two. At most $n\le\min(|i-j|,|\pi_m(i)-\pi_m(j)|)+1\le z/2+1$ cells can have both rails available inside the endpoint rectangle.

For $z\ge200$, $D\le B$ is impossible in the $Kz<D$ case, since the lower gap exceeds $2K$. In the other case

$$B-D\ge Kz/49-2K>z/2+1\ge n$$

for $K\ge56$ and $z\ge200$. Thus **no large endpoint rectangle** in these strips puts a physical dyadic inside the entire guaranteed window of shortenings up to $n$, even before parity and constant end losses are considered. Cells at small bounded distances and other physical cycles are unrestricted.

## Degree and girth can be retained in this geometric test

For any prescribed fixed $g\ge4$ choose $K=7\cdot2^r$ sufficiently large. Start a physical cell with its two disjoint $K$-site paths and one temporary hub adjacent to all four rail terminals. The initial cycles have length $K+1$. Grow a matching between the rails while keeping girth at least $g+2$. Apply the distant-edge augmentation from the chord construction, here with maximum degree four. At every step the radius-$(g+2)$ ball size is bounded by a constant depending only on $g$. If a free site has a distant opposite free partner, add that edge. Otherwise some matched edge far from both free sites is available for a two-edge switch, once $K$ is greater than three times the ball bound. Cycles introduced by the switch either use a long old connecting path or use the old alternative path to the deleted edge, of length at least $g+1$. [Augmentation proof](HamiltonianShoreChords.md)

Remove the hub. Every nonterminal of the cell has degree three and its four terminals have degree two. Its internal girth is at least $g+2$ and the distance between any two distinct terminals is at least $g$, since their path could close through the former hub. Join successive cells by unit rail edges according to the specified top and bottom order. All internal joins restore the appropriate terminal degrees, with just the four full-strip rail ends bivalent. A cycle using any join traverses at least one cell between distinct terminals and has length at least $g$. Consequently arbitrarily high preassigned finite girth can coexist with the geometric obstruction. This family carries no certificate excluding all dyadic lengths.

The finite checker uses a 224-site-per-rail cell from a deterministic augmentation. Its actual girth is 9 and minimum corner distance is 7. The script tests the nearest dyadic on either side of every cell-coordinate distance at levels one through five, including all 523,776 unordered cell pairs at level five. The all-orders conclusion follows from the digit proof. [Generator and checker](xor_cell_endpoint_gap.py) · [Physical matching and counts](xor_cell_endpoint_gap.json)

    python work/shore_push/xor_cell_endpoint_gap.py --check work/shore_push/xor_cell_endpoint_gap.json
