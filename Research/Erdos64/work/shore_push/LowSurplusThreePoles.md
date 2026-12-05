# Classifying negative three-port turns

Let $K$ be a physically embedded dyadic-free 2-connected cubic three-pole in a globally least generalized narrow graph $H$, with exactly three distinct bivalent ports $s,t,w$. Allow $w$ to occur internally on a simple $s$–$t$ path. Write $d,b$ for the minimum and maximum physical lengths of those paths. The turn excess (including one seam edge) is $\varepsilon=b-2d-1$.

If $\varepsilon<0$, then $\varepsilon=-1$ and $K$ is either a triangle or the seven-site pole Seven A. In Seven A only the port pair with spectrum $[3,6]$ has negative excess. The other two turns have excess $+1$.

The reduction to $b=2d\le10$ uses [LongThreePoleAndOneExcess.md](LongThreePoleAndOneExcess.md) and its stated leastness hypothesis. The remaining order bound uses an ordinary two-pole floor, a weighted circumference theorem and the recorded finite three-pole census.

## A small longest path forces a 3-connected cap

Add a hub $z$ joined to all three ports. This simple cubic cap is 2-connected. No separating pair can contain $z$, since $K$ itself is 2-connected. For a supposed separating pair $\{a,b\}$ take a component $C$ of the remainder not containing $z$. It contains none of the three ports, since each surviving port is joined to $z$. Both $a$ and $b$ have neighbors in $C$ and in the rest: otherwise deleting just one of them disconnects the cap. They therefore each send one or two edges into $C$.

Normalize the branch on the $C$ side into a network with two raw tips. If $a$ sends two edges, include $a$ as the first tip. If it sends one, omit $a$ and use its unique neighbor in $C$ as the first tip. Make the same choice for $b$. All non-tips are cubic, and the two tips are bivalent. They cannot coincide: that would require both $a,b$ to send just one edge to the same vertex of $C$, forcing it to be a cutvertex when $|C|>1$ and to have degree two when $|C|=1$. If $ab$ is present, both $a,b$ can send only one edge into $C$, so it introduces no extra internal raw edge.

Each component after deleting a raw vertex must reach one of the surviving raw tips, since the rest of the cap can access the raw network only through them. Thus deletion of any internal cutvertex separates the two tips. Its block-cut tree is a chain and begins in a cyclic block at either end: a tip is bivalent, is not a cutvertex and has two distinct neighbors. Each cyclic block on the chain is an ordinary cubic two-pole in its own right. A cutvertex at an end of such a block has two incidences in it and only one remaining incidence, and consecutive nonbridge blocks cannot share a cubic site. Its two attachment sites are distinct. In particular at least one ordinary cyclic block occurs.

Every transit of such a block is visible to the original $s,t$ longest-path bound. The simple graph obtained from $K$ by deleting $C$ and adding $ab$ if needed is 2-connected. Any path proving connectivity after a single deletion in $K$ has its excursions into $C$ removed or replaced by $ab$. There are at least three remaining sites, since the three physical ports all survive. The two-fan from $s,t$ to distinct $a,b$ in the remaining graph gives a simple $s$–$t$ path using $ab$ (zero-length stems allowed; the stems cannot use $ab$ since both ends are occupied). Replace this use by the passage through the raw network and the optional one-edge terminal stubs. A longest path in any chosen cyclic block can be inserted into the series passage. [TopTwoAtSurplusFour.md](TopTwoAtSurplusFour.md) proves that every dyadic-free ordinary 2-connected cubic block has physical terminal maximum at least 17. Hence the supposed separating pair forces $b\ge17$, a contradiction for $b\le10$.

The cap is therefore simple and 3-connected. The weighted adjacent-hub-edge bound used in the long three-pole proof gives $|K|\le2+(b-1)^{5/4}<18$. The [three-pole census and path spectra](../reviewer/three_pole_networks.md) through this order leave precisely triangle, Seven A, Seven B and Fifteen. Inspecting the three pairs of each gives the claimed classification.

## Exact descent for any complete mixture of the four small types

Suppose a finite cubic graph is obtained by replacing every site of a simple cubic quotient by one of those four poles, using one independent unit join per quotient edge. Build a smaller graph on the same quotient by replacing a physical triangle by a single cubic site, each physical Seven A or Seven B by a triangle, and each physical Fifteen by Seven B. All port labelings may be retained. The result is simple, finite and cubic. Every internal substitute is dyadic-free. A dyadic in this smaller graph therefore crosses joins. At any visited substitute its three-edge boundary is crossed exactly twice and its physical internal passage has length $x$ (take $x=0$ at a single cubic site). The corresponding original pole admits a passage of length $2x+1$ for every possible $x$ on that port pair:

* A triangle admits 1 on every pair.
* Both seven-site poles admit 3 and 5 on every pair.
* Fifteen admits 5, 7, 9, 11, 13 on every pair, while Seven B has exactly $[2,6]$.

Including one unit join per visit changes every $x+1$ to exactly $2(x+1)$. The original passages occupy distinct poles so form one simple cycle. In particular a globally least counterexample among all finite minimum-degree-three graphs cannot have such a complete tiling. Applying this last descent to a cap with a designated nonphysical edge would require ensuring the smaller witness avoids that edge or accounting for its lift. Large positive-excess poles need not have these same decoder menus.
