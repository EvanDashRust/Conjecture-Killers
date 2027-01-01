# Charging every exterior component of a low-price region

1 January 2027 UTC. This is a further transfer from a [lower-end price gap](gap_direction.md), useful when the two-terminal receiver is much larger than the prices under test. It places a superquadratic bill in **every individual region beyond the low paths**, multiplied by the number of its distinct contacts back to those paths. It uses the [whole-cut estimate](radial_uniform_cut.md#1-disjoint-sides) at an order depending on the region itself.

## 1. The geometry of all exits

Take a finite 2-connected simple graph X with distinct terminals x,y and consecutive simple x,y prices \(a<b\). Let F consist of all sites and edges on any x,y path of price at most a. This is a connected subgraph. Define \(g=b-2a\), assumed positive.

Every proper ear of F, including an extra edge, has length at least g. Indeed for its two different ends choose one path of price at most a witnessing membership in F for each. In their union there are disjoint links to the two terminals in some assignment. For any deleted site, every remaining contact still reaches a surviving terminal on its own witnessing path, so the two-source vertex Menger test holds, including endpoint coincidences. The total length of the links is at most \(2a\). The ear concatenated with them is a simple terminal path using an edge outside F and hence has length at least b. In particular at \(g>1\) the low subgraph is induced.

Every component U of \(X-V(F)\) has at least two different contacts \(Y_U\) on F by 2-connectivity. For different contacts c,d, the feet of any two corresponding incidence edges into U are at distance at least \(g-2\) in U, by the ear estimate. No analogous assertion for two incidences at the same c is required.

## 2. Each region pays on its own

Now assume X dyadic-free, of order at most \(2N\), with at most three original low sites. Write \(v=|U|,\ h=|Y_U|\). Keep U, **all** U incidences to \(Y_U\), and in F just one connected union of at most h of the short witnessing paths reaching all these contacts. One can take one per contact since all contain x,y. The result J has order \(w\le v+h(a+1)\), is connected, and has low count at most \(3+h(a+1)\). It is a true subgraph of X. In particular \(w\le2N\), and an incidence at an outside hub is never counted as a new site in U.

Assume \(a/b\to0\) and \(b\to\infty\). Then uniformly for every such component,
\[
            \boxed{\displaystyle
                   v\gtrsim h\, b^q/\log^p(2b),\qquad
                p=\frac1{1-\delta},\quad q=1+p>2 .}               \tag{1}
\]
Use the quantitative inputs of [the activation proof](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host). To see the estimate, use the token classes at \(L=\lfloor g/2\rfloor\) of [the cut inequality](radial_uniform_cut.md#1-disjoint-sides) on U in J. Both sides are connected. Different contacts must give different classes by §1, even after taking transitive closure. The count above the allowance one is at least \(h-1\ge h/2\). We obtain
\[
          h/2 \le C\{(3+h(a+1))/L+w L^{-q}\log^p(2L)\}.
\]
Absorb the first term, and then remove \(h(a+1)\) from the order bill to get (1). The same holds for \(a\le c_* b\) at sufficiently small fixed \(c_*>0\) depending only on the constants, not on h. For arbitrary low count, charge the actual low sites in U in place of three. The result then holds whenever those sites cost at most a sufficiently small multiple of \(h b\).

Every U also has its own long test in J. The parity at one real contact c of its edges entering U is nonzero since another contact is connected to it in both U with incidences and the retained part of F. Every witness with nonzero parity uses an ear to a different contact. Thus a short-cycle cap cannot be satisfied by paying only for a long route elsewhere in the receiver.

## 3. Sum and incidence consequences

At large \(b/a\) at least one U exists. Indeed the central-site calculation of [the finite obstruction](gap_direction.md#1-finite-statement) produces a site on no path of length at most a. The open sets U are disjoint. Even if their chosen closures in F share vertices, (1) charges only the open sets, giving
\[
                \sum_U |Y_U| \ll |X|\,\log^p(2b)/b^q.             \tag{2}
\]
In [the series-class application](ring_receivers.md#3-every-large-receiver-has-its-own-order-bill), a block with \(d_i=o(m)\) above the fixed cap has a first cluster of adjusted upper price \(O(d_i+1)\) and a next price at least \(m+1\). Apply (1) at that gap after subtracting the unit adjustment. Each escaping component therefore costs \(\gtrsim |Y_U|m^q/\log^p(2m)\) of the **actual sites of that block**. This also applies to the block containing the original bivalent since it has at most three low sites, provided its first gap is as specified. For an oversized block of the ordinary minimum the existence of the first gap must still be checked, as in the order convention there.

These graphs can have many edges to one contact and arbitrary interactions among different contacts inside U. If \(|X|=O(b^q/\log^p(2b))\), only boundedly many contacts and escaping regions are possible, but one region can still account for nearly all the vertices. The approximation term in the price gap was local to the cheap terminal paths. No estimate for a large gap at an arbitrary high price is deduced.
