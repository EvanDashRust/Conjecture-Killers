# Independent local activations on a geodesic at arbitrary degree

31 December 2026 UTC. Written proof under the [thin-rail theorem](fan_thinness.md), [log-volume bound](unrestricted_log_volume.md) and [pathwise width rank](width_rank_budget.md). A geodesic need not itself lift between the marker ends. We test an open side by a new marker route and preserve disjointness of the resulting substitutions by localizing their entire supports.

## 1. Statement

Take a rigid opening \(G=R-e\) in a genuine ordinary derivation strictly below the one-defect minimum N, with R simple and 3-connected. Write M for the maximum marker-free logical circumference in the derivation and w for the longest consecutive physical width at the starting terminals. Increase M to three and w to one. With no degree bound and any fixed \(\eta>0\),
\[
                \operatorname{diam}(G)
                    =O_\eta\big(w(w+M^{1/2+\eta})\big).          \tag{1}
\]
In particular the exponent on M is \(1/2+o(1)\) for \(w=M^{o(1)}\). The metric here counts **logical edges** between arbitrary sites. The estimate need not improve on the longest-path bound when w is large.

Let s,t be the ends of e. Set \(U=1+w+M^{1/2+\eta}\). Use distances in G unless specified otherwise. Every simple path has logical length \(L=O(M+w)\) by [the path bound](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw), and individual slot maxima are polynomial in M by [circuit pricing](nearly_linear_prices.md). Thus
\[
                       \log(2+|G|)=O_\eta(U)                   \tag{2}
\]
by [the logical volume estimate](unrestricted_log_volume.md) with the marker ends marked.

## 2. One ordinary contact, with arbitrarily many other exits

Let D be a nonempty connected open part of G and u an outside neighbor. Suppose all its other exterior neighbors lie in a set F containing both s,t and disjoint from \(D\cup\{u\}\). Suppose u can be reached from at least one marker end outside D. Then
\[
                              d_G(u,F)=O_\eta(U).              \tag{3}
\]
There is **no charge at all** to the number of sites of F, its components or its incidence degrees.

Choose a neighbor a of u outside D reachable from s or t outside \(D\cup\{u\}\), using the assumed path. In \(R-u\) contract D to one site q. There are disjoint paths from s,t to a,q in this graph. Indeed no single vertex separates the two sets, allowing deletion of endpoints. For a deletion other than q some source can still reach q since \(R-u\) before contraction is 2-connected. For deletion of q use the path to a. This proves the assertion by Menger, counting a trivial approach if necessary. Neither path uses e since they start at its different ends. Open the contraction at the first D site on the approach to q.

Name the sources so that the approach A from s ends at a. It avoids D. The other approach reaches D from t outside A and u. Thus from some neighbor b of u in D there is a path to t avoiding \(V(A)\cup\{u\}\), by connectivity of D. Choose a shortest such path X, minimizing over **all** these b. The path
\[
                        Q=A\cdot(au)\cdot(ub)\cdot X
\]
is a simple actual terminal route in G. The edges \(au,ub\) stand for actual slots. The path X is geodesic off the single path consisting of A and the edge au, which covers the rest of Q.

Put \(d=d_G(u,F)\). Suppose d is large and take h at step \(r=\lfloor d/3\rfloor\) on \(ub\cdot X\) starting from u. The path stays in D through h, since it does not return to u and every other exit is in F. By the triangle inequality \(d_G(h,F)\ge d-r\). We have \(d_G(h,u)=r\). Indeed a shorter return cannot reach F, so must use only D before its last step. Reversing it and continuing through X from h to t, erasing loops if needed before adjoining the initial edge at u, would shorten the chosen minimum over b. It follows that h has distance at least r to \(V(A)\cup\{u\}\), since any path leaving D hits u or F. It also has distance at least \(r-1\) from b and t.

The [thin-rail conclusion](fan_thinness.md#1-statement) on Q,X now gives (3). In particular no permission to visit a contracted site or two incompatible terminal labels on the same physical route was needed.

## 3. An activation confined to every long enough tube

Choose v in G and let P be a shortest path to v from the nearer of s and t, naming this end s. Each site in position i on P has distance i to s and at least i to t by the choice at v. The site t is not on P. A proper P-ear has two distinct P ends, no other P visit and no P edge. Call a slot active if it is nonbare.

For any fixed positive integer J, take an interval I of m successive **vertices** of P missing both ends. In the closed G neighborhood of I of radius m, there is one of the following whenever \(m\ge C_{\eta,J} U\).

* A slot along I of maximum above J.
* A proper P-ear wholly in this neighborhood with both tips in I and some slot of maximum above J.

Suppose neither occurs. Let B be this neighborhood and put
\[
                   F=(V(G)-B)\cup(V(P)-I)\cup\{t\}.
\]
In \(G-F\) take the core K on I, namely I with every logical path between different I sites. All K slots have maximum at most J by splitting paths at consecutive I visits. Every component off K touching it within \(G-F\) has just one joint on K. Indeed adjoining a new vertex joined to I, the block through the new vertex consists precisely of the core with those extra incidences.

For each such component D with joint u, every other exterior neighbor in G is in F. Moreover u reaches s outside D by the core and P, shortening a walk if needed. Thus \(d_G(u,F)=O_\eta(U)\) by (3). The only other possible losses in K are at direct neighbors of F. In particular **all** K sites missing an R incidence are within \(O_\eta(U)\) of F in G, since F also contains the marker ends.

Let c be a middle site of I. It has distance at least \((m-1)/2\) to F by the true geodesicity of P and the radius used for B. In a denial with \(m/U\to\infty\), all K sites within K distance \(m/5\) of c have their full R stars in K eventually. Let \(b_i\) be the K ball size at c to radius i. Restore its next layer and mark precisely that layer, keeping all incidences of the inner ball. Every unmarked site has its original star, so the three-neighbor condition holds. All slots in the comparison have maximum at most J. The [marked slot bound](marked_slot_loss.md) therefore implies
\[
                   b_i\le C_J(1+b_{i+1}-b_i)
                                  \qquad(0\le i\le m/5-1).
\]
The initial growth is at least linear along I. Once \(b_i\ge2C_J\) the growth has a fixed exponential factor. This contradicts (2) and proves the assertion.

## 4. Summing on an arbitrary simple path

Set \(J=1\) and \(m=\lceil C_{\eta,1} U\rceil\). Place intervals of m sites on P in order, starting at position one and advancing by \(4m\), as long as they fit off the two ends. Their **whole tested neighborhoods** are disjoint since P is geodesic in G. Thus all the supplied ears may be inserted simultaneously on P. For an interval already carrying an active slot keep its original edges. This gives one simple logical path with at least \(|E(P)|/(4m)-2\) nonbare slots.

Apply the [width bound on arbitrary paths](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root). It charges one unit at least per such slot and gives \(|E(P)|=O_\eta(wU)\). It is only here that arbitrary-path coverage is needed, since P need not itself be extendible to a marker route. Combining the bound at two arbitrary sites with [the marker distance bound](distance_nearly_quadratic.md) proves (1).

The neighborhood restriction in §3 is essential to this argument. Merely selecting ears with disjoint intervals of P would not imply that their open interiors were disjoint.

## 5. Local connectivity after a single deletion

At any site u sufficiently far from both marker ends, all its neighbors stay in one connected piece locally after removing u. More precisely, some \(r=O_\eta(U)\) works so that if \(d_G(u,\{s,t\})>r\), the open ball of radius r around u, with u deleted, is connected. Otherwise choose a shortest marker approach to u. Its last site before u belongs to one of the open components. A different component is a D in §2 with the outside of the open ball as F. It has a neighbor u by shortest paths in the ball, and the chosen marker approach misses D. Thus (3) gives a contradiction for r sufficiently large times U. This concerns connectivity inside a ball, without bounding the path length inside that ball.

The [finite checks](check_geodesic_activation.py) and [receipt](check_geodesic_activation.txt) test the sink, avoidance and metric steps on 29,428 random admissible choices in small 3-connected graphs and on 25 longer synthetic tubes. They test the geometry only. The diameter conclusion is a written implication under the indicated inputs.
