# Pass 719 — recursive services eliminate the density-5/4 limiting core

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 718](Pass-718.md) proved an elementary fixed one-layer expansion theorem below induced edge density \(5/4\) per vertex, using private power-route projections. We can now push that threshold **strictly above \(5/4\)**. If an induced set has density near \(5/4\) and very small external vertex boundary, the two-stage projection forces a nearly pure internal cubic core of triangles linked by two-vertex corridors. Three consecutive triangles in this real quotient supply a private length-sixteen path between external labels, contradicting a large supply of such triangles with too few labels. The resulting theorem is an explicit absolute fixed expansion factor at density \(5/4+1/5000\), still not for arbitrary balls.

## 1. The growth theorem

Let H be a true order minimum in either the full or the one-defect class, as in Pass 718. Thus no smaller graph of minimum degree three is dyadic-free, there is at most one original degree-two defect, and H is connected. The projection lemma of Pass 718 says that for a bank of actual internally disjoint routes of common power-of-two length with real exterior labels, all interiors disjoint from those labels, the number of routes is at most twice the number of labels. Equal endpoint labels would give a forbidden power cycle (for length≥4), duplicate endpoint pairs a forbidden twice-power cycle, and a simple dyadic cycle in the resulting smaller simple graph lifts to an actual dyadic cycle. The latter graph is therefore 2-degenerate by true minimality. This works in each bank separately, not for arbitrary mixed lengths.

For every nonempty proper induced vertex set U in H, let \(u=|U|\), \(b=|\partial U|=|N_H(U)\setminus U|\). We prove
$$
 \boxed{\displaystyle
    e_H(U)\le\left(\frac54+\frac1{5000}\right)u
       \quad\Longrightarrow\quad
            |N_H[U]|\ge (1+1/30000)|U|.}                        \tag{1}
$$
Neither the density threshold nor the expansion factor is optimized. They are explicit absolute constants, independent of H, the maximum degree, and the actual radius. In particular any consecutive completed radial balls satisfying the density premise grow geometrically at this fixed factor on every such step. We do not yet know that arbitrary radial balls satisfy the premise.

## 2. The length-two service assignment counts all competing contacts

Partition U by actual induced degree into
$$
        L=\{d_U\le1\},\quad T=\{d_U=2\},\quad Y=\{d_U\ge3\}.
$$
Write \(l,y\) for the orders of L,Y. Partition the actual path/cycle components of \(H[T]\) into isolated vertices (total \(t_0\)), pairs (total number of vertices \(t_1\)), and components of order at least three (total \(t_\ell\)). Thus \(u=l+y+t_0+t_1+t_\ell\). Set
$$
     X=\sum_{a\in Y}(d_U(a)-2),\qquad
                     D=\sum_{a\in L}(2-d_U(a)).
$$
Then \(y\le X,\ D\le2l,\ e_H(U)=u+(X-D)/2\). As b≥1 by connectedness and properness, Pass 718 supplies
$$
                 l\le2b+1\le3b,\qquad
               t_\ell\le10b+5\le15b,\qquad D\le6b.             \tag{2}
$$
These inequalities use real length-two and length-four banks, including the one possible original defect.

Each nondefect vertex a in a small T component (isolated or paired) has one or two actual nonT incidences into \(L\cup Y\), and at least one neighbor in \(B=\partial U\). Choose and fix one true outside neighbor for each such a. **Independently for each a**, choose uniformly one of its actual nonT neighbors, giving a real length-two service route from its exterior label to a site in \(L\cup Y\), with a as interior. For every outcome we have the simple bipartite projected graph J of Pass 718: equal label pairs would form a square, and all routes are private. Its right vertices with projected degree at least two number at most \(2b\), by taking two different length-two services at each such right label, concatenating through that label to length four, and projecting onto B (Pass 718 (7)). Their total projected incidence count is at most \(2(b+2b)=6b\), by the edge bound in the first projected graph restricted to these right vertices and B. This is true for **every** choice of services, not only for a favorable random choice.

Now let \(k_z\) be the actual number of ordinary small-T neighbors of a site \(z\in L\cup Y\) before choosing the services. If \(k_z\ge2\), each of these incidences is assigned to z with probability at least \(1/2\). Independently at least one other such incidence is assigned to z with probability at least \(1/2\). Thus its probability of being a counted projected edge into a right label of degree≥2 is at least \(1/4\). Taking expectation of the preceding total \(6b\) bound gives the stronger **actual contact multiplicity inequality**
$$
                 \boxed{\sum_{z:k_z\ge2} k_z\le24b.}           \tag{3}
$$
The randomness is solely a finite averaging of legal real choice assignments; no random model of H is used. Isolated small-T sites contribute two actual nonT incidences, paired T sites one each. At most two such incidences can be lost by skipping the genuine defect. Counting unique right labels once, and repeated labels by (3), yields
$$
                  2t_0+t_1\le l+y+24b+2\le y+29b.             \tag{4}
$$
This is stronger than the earlier \(t_0+t_1\) charge, because it keeps **both** actual nonT contacts of isolated T vertices in the count, not just the single chosen one.

## 3. In a nearly density-5/4 stalled region, almost all internal high sites belong to clean triangles

Assume \(e_H(U)\le(5/4+\eta)u\), with \(\eta\ge0\) to be chosen as an absolute small constant. We keep the constants explicit enough to obtain (1).

Equations (2) and (4) give \(u\le2y+47b-t_0\). The actual degree identity gives
$$
                  X\le(\tfrac12+2\eta)u+6b .
$$
Since \(y\le X\), it follows that
$$
 \begin{split}
               y&\ge(u+t_0-47b)/2,\\
              t_0&\le4\eta u+59b,\\
               X-y&\le2\eta u+30b,\\
               t_1&\ge(\tfrac12-6\eta)u-83b.
 \end{split}                                                   \tag{5}
$$
For the last line use \(u=l+t_\ell+t_0+t_1+y\), the upper bounds just given and (2). In particular if both eta and b/u are small, most small-T vertices occur in **pairs**, not isolated small-T sites. This is a quantitative description of the limiting density-5/4 configuration from Pass 718.

Call a site \(z\in Y\) served if it has exactly one ordinary small-T neighbor, that neighbor lies in an actual paired component of \(H[T]\), and the chosen neighbor provides its two-edge path to a real exterior site. Each ordinary paired T site has exactly one nonT neighbor \(z\in L\cup Y\). Excluding the one possible defect, all repeated recipients charged in (3), and unique recipients in L, at least \(t_1-28b\) of these sites have distinct served high recipients. Thus at most
$$
                  y-(t_1-28b)\le8\eta u+117b
$$
sites of Y fail to be served. The services for all served sites are physically private: each uses its unique ordinary paired T neighbor as the one interior vertex, and different recipients have distinct such interior vertices. Exterior labels may be shared.

Now call a served site clean if \(d_U(z)=3\) and it has no neighbor in L, in the long-T components, or in an original-defect small-T site that was skipped. (The last exclusion costs at most two incidences.) By (5), there are at most \(X-y\le2\eta u+30b\) sites of internal degree greater than three. The total possible adjacencies to L or long T sites is at most \(l+2t_\ell\le33b\). Hence for the set Z of clean high sites,
$$
                            |Y\setminus Z|\le10\eta u+182b .
$$
Each clean site has **exactly two** neighbors in Y. Its unique small-T neighbor is an ordinary paired site, there are no other ordinary small-T neighbors by uniqueness, no skipped defect neighbor by construction, and no L or long-T neighbors. This justifies the exact two-neighbor assertion rather than an approximate degree statement. Its true service to B has length two and all such services have private internal sites. The induced graph H[Z] has maximum degree two.

The total induced-U degree of \(Y\setminus Z\) is at most
$$
                   3|Y\setminus Z|+(X-y)\le32\eta u+576b.
$$
A short path component of H[Z] of order≤4 has a site with fewer than two Z neighbors, hence an edge to \(Y\setminus Z\). Its number of components is bounded by this edge count. Thus their total order is at most \(128\eta u+2304b\). For every path or cycle component of order L≥5, select disjoint five-vertex subpaths (four edges); at least L/9 can be chosen in each. The real endpoint services both have length two, so each chosen path plus its two private services gives a genuine **length-eight** route between actual exterior labels. The chosen interiors in U are pairwise disjoint (service sites in T, path sites in Z). By power projection their count is at most \(2b\). Hence all these long components together have order at most \(18b\).

The only remaining components of H[Z] are triangles (a 4-cycle is forbidden; cycles of length≥5 were treated above). Let z_\triangle be their total number of actual vertices. Combining the charges,
$$
 \boxed{
       y-z_\triangle\le138\eta u+2504b,\qquad
             z_\triangle\ge(1/2-138\eta)u-2528b.}               \tag{6}
$$
Thus almost every internal high site in a near-density-\(5/4\) strongly stalled region would be part of one of these **genuine clean triangles** with private two-edge services to the actual exterior. Every triangle vertex has precisely one ordinary paired T neighbor; no fictitious triangle is created by a projection. The last degree and incidence count includes all the losses at actual high vertices of unbounded degree.

## 4. The clean triangles force length-sixteen service routes

Let \(\mathcal T\) be the set of the genuine clean triangle components, of cardinality \(q=z_\triangle/3\). For triangle vertex z, its unique ordinary paired T neighbor a has exactly one T partner c, and the two vertices a,c of that actual two-site T component each have one nonT neighbor in U. If the partner c has its nonT neighbor z' in another clean triangle, the real route z-a-c-z' is a **length-three** link between triangle ports. Different such links have private interiors, since their interiors are the two paired T sites. These links can be viewed as edges of a quotient whose vertices are the actual triangle components, but their lengths remain three in H.

This quotient is simple, has no loops, and has maximum degree three:
* A loop between two distinct vertices of the same triangle would yield a real 4-cycle by the link and the triangle edge. If both ports coincide it contradicts the clean vertex having exactly one small-T neighbor.
* Two distinct links between the same two triangles use distinct ports at both ends, since every clean vertex has exactly one paired T neighbor. The two links plus the two respective actual triangle edges form a simple real 8-cycle (three plus three plus one plus one). Hence parallel links are impossible.
* A triangle has only three vertices, each with its one possible paired link, giving the degree bound.

We do not use a dyadic-free projection with multiplier three. It would be invalid. The above are direct square and octagon exclusions in the **physical graph**, using actual private link interiors. Only the following length-sixteen construction will be projected.

Each triangle port not supplying such a link has a paired partner whose nonT recipient is outside the clean-triangle family. If the partner is the original defect there is at most one such port. Otherwise if its recipient has repeated small-T incidences it is covered by (3). All unique recipients in L or in \(Y\) outside the clean triangles number at most \(l+(y-z_\triangle)\). Because the partner correspondence is injective on these distinct triangle-port sites, the total number of missing ports of the triangle quotient is at most
$$
      1+24b+l+(y-z_\triangle)\le 138\eta u+2532b .               \tag{7}
$$
Therefore its total degree deficiency from three is at most the right side, and its number q_{\ge2} of vertices of degree at least two is at least \(q-(138\eta u+2532b)\) (conservatively each degree≤1 uses at least one missing port). From (6),
$$
 \boxed{
            q_{\ge2}\ge (1/6-184\eta)u-3375b .}                 \tag{8}
$$
We have rounded the boundary coefficient upward.

In a simple graph of maximum degree three, take a maximal vertex-disjoint collection of paths of length two (three different triangle nodes). If there are k such paths, their union has 3k vertices. Every degree≥2 vertex not in that union must have a neighbor in it, otherwise it and two of its neighbors would constitute another disjoint length-two path. At most \(9k\) other vertices touch the union. Thus \(q_{\ge2}\le12k\). Triangles in the quotient do not invalidate this greedy path packing; a length-two path need not be induced there.

For each selected triple of distinct triangle nodes X,Y,Z along its two genuine length-three links, construct an actual path in U as follows:

1. At X choose an endpoint port different from its link port toward Y, and use the two-edge triangle arc from it to that link port (through the third triangle vertex).
2. Follow the actual three-edge T-pair link to Y.
3. Traverse Y from its incoming port to its distinct outgoing port by the two-edge triangle arc.
4. Follow its actual three-edge link to Z, then traverse the two-edge triangle arc to a port of Z different from the incoming link.
5. At the two endpoint ports use their private real length-two services to their respective labels in B.

The whole true exterior-label route length is
$$
                         2+2+3+2+3+2+2=16.
$$
Its open sites are all in U. The two endpoint service interiors are distinct from the two internal link interiors because their ports are different. Different selected quotient paths use disjoint real triangles. Their link interiors and endpoint service interiors are private across the selected paths. For this last assertion note that every clean port has exactly one ordinary paired T neighbor; that T vertex can be used internally in a link only if its own recipient port is one of that link's two ends. Thus a service at an endpoint port of another disjoint triangle path cannot reuse an internal link vertex from this path. A T-pair edge may join service vertices belonging to two different paths, but neither route uses the other route's service vertex, and the presence of unused edges does not spoil simple lifts. If the two exterior labels of any constructed path coincide, it is a forbidden genuine 16-cycle. Otherwise (1) with multiplier 16 applies to these private routes, including the duplicate-label-pair exclusion by a real 32-cycle. Thus \(k\le2b\), and \(q_{\ge2}\le12k\le24b\).

Combining with (8) gives
$$
                    (1/6-184\eta)u\le3399b .                   \tag{9}
$$
Choose \(\eta=1/5000\). Since \(1/6-184/5000>1/8\), we obtain \(b>u/(8\cdot3399)>u/30000\). This proves (1). All constant bounds are deliberately rounded conservatively; no numerical search or estimate of an asymptotic signed-distance constant enters the result.

## 5. Interpretation and controls

At an apparent growth stall, the limiting internal density \(5/4\) from Pass 718 was achievable in its accounting only by arranging roughly half of the vertices as internally cubic high sites, supported by paired degree-two sites. The new actual contact-multiplicity bound forces those pairs to have almost distinct recipients, and the length-eight projection forces the remaining service core into triangles. Square and octagon exclusion make the triangle network simple. Three connected triangles then produce the real power-sixteen routes that force a linear exterior vertex bill. This excludes the previous limiting sparse-density configuration, not just one sample pattern.

The density-to-boundary conversion remains conditional: a ball that fails (1)'s growth factor must have internal edge density strictly above \(5/4+1/5000\). The current proof gives neither that arbitrary balls must lie below that density nor that the denser alternatives cannot persist. One could attempt to continue the method on higher-density cores, or use the existing density ceiling and positive signed price structure to narrow the gap. The actual constants are usable without solving any of the huge comparison catalogues, but the unrestricted fixed-factor question remains OPEN.

[Deterministic controls](check_pass_719.js), [receipt](check_pass_719.txt) check the finite expectation inequality for real one/two-choice incidences, actual three-triangle length-sixteen routes and their private interiors, the self-link square and parallel-link octagon, and the explicit numerical inequality. Generic fixtures may contain forbidden cycles and are not true minima. The written proofs, not the random fixture counts, establish the theorem. No end-to-end Lean verification or numerical radius floor improvement is claimed.
