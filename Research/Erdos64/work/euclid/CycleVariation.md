# All incidence delays in one cycle-basis budget

2 January 2027 UTC. Combine [PathVariation](PathVariation.md) with the actual lock of [Vivian 954](https://github.com/EvanDashRust/Conjecture-Killers/blob/70a7d8eb56bb19eac645a73a001d85e7f29b664e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-954.md). This gives a simultaneous estimate across **all** ages, not merely the charge at one low hull. Only the last application requires a minimum.

## 1. Heights of edges and a local identity

Let C be a genuine two-pole graph, with poles s,t, in a finite simple graph H. All C sites except s,t have their entire H stars in C. Assume every edge of C lies on a simple s,t path in C; a two-connected completion suffices. Define \(\mu(v)\) as in PathVariation, using the actual s,t paths in C, and \(d=\mu(s)\). Give each C edge e the height
\[
                    w(e)=\min\{|P|:P\text{ simple s,t in C},\ e\in P\}.
\]
Give all other H edges constant height d. On any C passage P the heights of the vertices and intervening edges in their **alternating** order obey (1) of PathVariation, by subdividing every edge and assigning cost one half to each half-edge.

Each ordinary v has at least two incident edges of height exactly \(\mu(v)\), and every incident edge has height at least \(\mu(v)\). This follows from one minimizing path through v. A minimum path through a site or an edge is unimodal even in the alternating order. In particular for every lower threshold a, its edges of height above a form one consecutive string when nonempty, and all internal sites of that string have age above a. The statement for a below d is immediate.

## 2. A cycle inequality

For each actual simple H cycle Q, put \(V(Q)=\frac12\sum|w(e')-w(e)|\) in cyclic edge order. Then
\[
                                  V(Q)\le |Q|-2 .               \tag{1}
\]
If Q uses no C edges the charge is zero. If it uses both kinds, it contains exactly one s,t passage of C, with complementary part outside C. This follows from the full interior stars and simplicity. The alternating inequality on the passage gives \(V(Q)\le |Q\cap C|-d\le |Q|-2\), counting edges in the intersection.

Otherwise take a least-height edge of Q and a minimizing s,t route P through it, of price m. Every Q edge on P has height m. Split Q between successive visits to P. For each resulting segment R, including a single common edge, write l for its length and j for the distance along P between its ends. Replacing that P part by R is simple. It gives a passage of price \(m-j+l\) containing R and hence costing at least m. On it apply PathVariation, retaining just the edges of R and clipping all other values down to baseline m in the following sense. Replace every height below m by m, which cannot increase total variation. The initial and final values are now m. For a path of cost p the rise budget above that baseline is at most \(p-m\): the first climb to m has spent at least \(m-d\) of the old budget, and the positive variations below m cost at least that amount. Deleting other terms of the sequence cannot increase variation. Thus the cyclic charge of the edge list of R with m at each end is at most \(l-j\).

Joining all these edge lists with an intervening m can only overestimate \(V(Q)\) by the triangle inequality. The j values are absolute displacements in P order around the circuit of hits, with sum at least twice their span, hence at least two since the minimum edge is present. This proves (1). At no point was the whole cycle inserted at once as a new passage.

## 3. Every vertex, all thresholds

Now let H be 2-connected. At each site v sort the **distinct** incident heights and let \(\mathcal G_v\) be the list of gaps between successive terms. For every basis \(\mathcal B\) of actual simple cycles of H and every real \(q\ge1\),
\[
             \boxed{\quad \sum_v\sum_{g\in\mathcal G_v} g^q
                               \le 2\sum_{Q\in\mathcal B}(|Q|-2)^q .\quad}   \tag{2}
\]
In fact at any threshold h one can keep just \(g>h\) on the left and \(|Q|-2>h\) on the right.

Indeed at v each incident edge is a name. Join the two names used by each basis cycle visiting v. This graph is connected. Otherwise the parity on a connected component of names would vanish on the entire cycle space, although any two incidences belong to one actual simple cycle by connectivity of \(H-v\). Every positive gap in the ordered list is spanned by at least one such pair of names. For a single transition the sum of the q-th powers of the spanned gaps is at most the q-th power of its absolute jump. This charges each incidence gap once without bounding the degree. On each Q both the upward jumps and the downward jumps sum separately to \(V(Q)\), so their q-th powers total at most \(2V(Q)^q\). A transition paying a gap above h must have \(|Q|-2>h\). This proves the assertion.

In particular write \(F_a\) for the site hull in C. At integer \(a\ge d\) let \(b_a\) count ordinary hull sites adjacent in C to at least one site outside the hull. Every such site has an incident height at most a and another one greater than a. Hence
\[
                       \sum_{a\ge d} b_a
                                \le 2\sum_{Q\in\mathcal B}(|Q|-2).         \tag{3}
\]
One can use instead the larger mixed-site count for the union of **edges** on paths of cost through a. The two counts can differ when a high edge has two early ends.

## 4. Lock cost at the original minimum

Use the full H comparison of V954 with a true exterior bypass. At a hull threshold a a nonempty outside component Z requires a contact, originally full, with precisely two retained neighbors after Z is removed. Otherwise H minus Z is a smaller admissible subgraph: every contact keeps the two neighbors of a low witness or, at a pole, an inside and an outside incidence. The original bivalent cannot drop below two. If the defect is removed or absent at least two such contacts are needed. The sites with this property at a given level are private to their respective Z. We discuss ordinary contacts only below.

At such an ordinary lock v the two retained edges have heights exactly \(\mu(v)\), and every other edge enters Z. Write \(h_3(v)\) for the third smallest incident edge height counting multiplicities. Let \(m_Z\) be the least price of an original route visiting Z. Then
\[
             h_3(v)\ge m_Z,\qquad
                     h_3(v)-\mu(v)\in\mathcal G_v .
\]
In particular at any one level every lock costs at least \((m_Z-\mu(v))^q\) in (2). Across many levels use the **same** interval \([\mu(v),h_3(v))\) at a repeated lock. Its total number of lock levels costs at most its length. For any selection using each physical lock at most once, even at different thresholds,
\[
             \sum_{(v,Z)}(m_Z-\mu(v))^q
                              \le2\sum_{Q\in\mathcal B}(|Q|-2)^q .
\]
The threshold version keeps just the long basis cycles. If the cycle space is generated through length S, every such lock has \(m_Z-\mu(v)\le S-2\). The transition paying this gap is at the actual site v.

These statements measure the loss of two distinct early incidences against a later one. They give no reverse inequality on how many late locks have to occur at every price. In particular a whole receiver may already lie in the low hull. The proof does not use the disputed quantitative inputs of Pass 804.
