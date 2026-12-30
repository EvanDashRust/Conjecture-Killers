# Linear deletion menus on the logical circumference scale

30 December 2026 UTC. The price count in [two different deletions](two_deletion_count.md) can be measured against the original long circuit even when a single slot touches both deleted vertices. The key is the combination of an interval in the remainder with the **mesh** of that very slot. The number d of original deficient sites is kept separate from the number of vertices at the receiver.

## 1. Conclusion for a top opening

Use any ordinary derivation strictly below N. Let M be the maximum marker-free logical circumference over the derivation, increased to at least three, and suppose a rigid opening has a marker-free circuit of at least \(\alpha M\) logical steps for fixed \(\alpha>0\). Use a growing sequence with \(M\to\infty\).

For each actual skeleton vertex y remove y and all its incident slots. In either of the following settings write \(k_y\) for the number of distinct lengths at a permitted choice of two distinct surviving skeleton sites.

* **Inside the body alone.** If the marker ports both survive, prescribe them as the pair. If one port is y, any pair of surviving skeleton sites is permitted. Use all actual paths between the prescribed sites. No marker path is required and no enclosure at the root is assumed.
* **With a true exterior.** The physical body sits in an actual simple 2-connected dyadic-free X of order at most N, meeting its nonempty exterior just at the marker ports. Assume \(o(M)\) vertices of X have degree below three. Use all paths in \(X-y\) and **any** surviving skeleton pair. When y is a port the exterior cannot contribute to such paths.

In either setting, for some absolute \(c>0\) and sufficiently large M, **all but at most one receiver** satisfy
\[
                              k_y\ge c\alpha M                     \tag{1}
\]
at **every** permitted pair. One can use the same exceptional receiver for both settings when both are available. For a common test at a port pair use the smaller internal menu. The proof below also covers mixed choices. An unevaluated absolute c and a sufficiently late sequence threshold are meant. The estimates work on an arbitrary actual long opening, with no condition on degree, total order ratio, or existence of a narrow pair.

## 2. Opening the marker in the two-deletion proof

Let \(p_y\) be the maximum in the menu being counted. First work entirely inside the body P without its marker. We show that
\[
                 p_y+p_z\le C(k_y+k_z+1)                           \tag{2}
\]
for different receivers in the first setting. Use [the two-deletion proof](two_deletion_count.md). Here P has just two deficient vertices. The original proof uses a 2-connected block on the surviving skeleton vertices in two places. We give the replacement since one must not use the marker to measure a deletion menu.

After deleting z let \(D_z\) keep all vertices of surviving slots and all surviving skeleton vertices. If z is a port, \(D_z\) is 2-connected. Treat it as a one-block chain with the prescribed surviving pair as its entrance and exit in both steps below. Otherwise its block tree is a single chain between the marker ports, by [Vivian 583 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/e96cf623/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-583.md). A simple path between any two surviving skeleton vertices stays in \(D_z\), since a slot formerly incident to z can only be entered and left at the same remaining end. Skeleton endpoint paths in \(P-z\) and \(D_z\) thus coincide.

1. For any trimmed fan of §2 there with at least two spokes on one side of z, the entire union of the trimmed rail and those spokes is in **one nonbridge block** of \(D_z\). Indeed take the first and last spokes and the intervening rail. They form a simple cycle even if the contacts coincide. Any further spoke makes a cycle with the first, sharing the first spoke. All contacts and y are surviving skeleton sites, so the trimmed portions and the spokes are in \(D_z\). As this block belongs to the port chain, count its paths between its chain entrance and exit. Their translated prices all occur at the prescribed ports by fixed choices in the other blocks. Thus the same \(2k_z+2\) estimate holds per side. For a singleton it is immediate.
2. Any simple path in \(D_z\) has at most \(4p_z^2\) edges. In a nonbridge block with maximum t between its two chain contacts, circumference is at most \(2t\) and the [vine estimate](vine_triples.md#a-vine-and-the-path-intervals-it-omits) bounds its contribution by \(4t^2\). A bridge costs one. The t values and the bridge contributions sum to \(p_z\). This gives the bound also for the exceptional spoke calculation of §3 there.

The rest of that proof uses ordinary paths in the original graph with a receiver absent, so it applies directly. This proves (2).

For the second setting alone [the original theorem](two_deletion_count.md#1-precise-scope) applies to X with all real exterior paths in the network of the marker. Thus, with d deficient sites of X, the right side of (2) is \(C(k_y+k_z+1+d)\). In mixed choices we may instead always take **both** internal port menus when the second choice also uses the ports, but this alone need not compare an arbitrary prescribed pair to the port pair.

Here is a direct way to handle a mixed pair. Suppose the y test is internal and the z test uses arbitrary endpoints with an exterior. When either deletion is at a port, its full and internal tests there agree and are already permitted at arbitrary pairs, so the appropriate one of the two previous proofs suffices. Otherwise let m be the maximum length of a real marker return. The z test uses a translate of the entire exterior menu, by taking a path through a marker return and fixing the rest as in [exterior visibility](nested_deleted_receivers.md#2-visibility-from-the-exterior). Hence \(m\le C(k_z+d+2)\) by the ordinary terminal count in the exterior. Use only one such path of length m, calling it L. The maximum \(p_z\) is unchanged, since every use of the exterior is one whole traversal and can take its maximum. The price count can only decrease. Pay for at most m new low sites in this restricted graph.

Apply the counting proof first to y inside P. The z test on the graph with L sees every surviving skeleton contact and its block is 2-connected on those sites. This direction is unchanged. For the opposite direction work in P plus L. To count a private family of power spokes to z against the internal y test, split the rail at y and also cut out the open L passage, including its edges, if used. This gives at most three rail pieces. No contact to z can be in the open interior of L on the rail. At most one spoke uses an edge of L since its ends are skeleton sites and the open L has degree two. Count all remaining spokes avoiding y separately on each piece as in step 1, now in \(D_y\). In the exception at foot y the required path from the assigned site to z avoiding y has length at most \(8p_y^2+m\), by step 2 on either side of a possible L traversal. This changes only the harmless logarithmic error in §3 of that proof. Absorbing it and the cost of m gives (2) with \(C(k_y+k_z+1+d)\) for mixed tests as well.

## 3. The only slot both tests could miss

Set \(K_0=k_y+k_z+1+d\), using \(d=2\) for an internal comparison. In the original physical P omit the entire slot e joining y,z if it exists, keeping both ends. Call the resulting graph B, equal to P if there is no such slot. It is connected because at most two edges of the completed 3-connected skeleton have been removed. It has at most four original or new low sites, and order below N. We claim
\[
                             \operatorname{circ}(B)=O(K_0).        \tag{3}
\]

Any cycle avoiding one of the two receivers and using no open remnant of that receiver's slots is seen in its deletion graph. Its length is at most twice the corresponding maximum, by linking the prescribed ends to the cycle or using the entrance and exit of its chain block. A cycle wholly inside one slot can always use this test at the receiver **not** incident with that slot. A cycle using several slots and missing a receiver cannot use a slot incident to the missed receiver.

A remaining cycle has y and z as nonconsecutive skeleton sites. Join the open portions of its two arcs by a path in \(R-\{y,z\}\), stopping at first hits so no other cycle site is used. The two arcs of the original cycle **between the endpoints of this connector** each contain exactly one receiver. Take the longer of these two arcs by physical length. It misses one receiver, say y. If the connector needs no marker, closing that arc proves the bound as before. If it uses the marker, opening the resulting logical cycle there provides an actual port-to-port path containing the whole long arc in \(D_y\). This is already a valid test in the internal port case. For the test using an exterior, instead close the connector with a real exterior return to get a cycle in the 2-connected deletion block. This proves (3).

Write \(\ell\) for the maximum **logical** length of a circuit in the opening with no marker. If e is absent, (3) suffices. Otherwise let p be the longest y,z length in B and j the largest consecutive price gap of the **one** real slot e (zero on a singleton). By [linear omission](linear_omission.md#1-statement), the y,z menu in B contains an interval of excess at least \(c'p-C'K_0\). If this exceeds \(j+2\), the interval is wide enough to absorb all prices of e by overlapping translates. The excess in the resulting interval of simple cycle lengths is at least
\[
                      c'p-C'K_0+\max A_e-2\min A_e .
\]
The last two terms involving the slot together are at least \(-1\) by the [charged margin](general_pole_geometry.md#physical-bodies-and-decomposition), including the bare case. This forces a dyadic, impossible. Each lifted cycle is simple since the slot and remainder are private and P is simple. Closing with just the minimum slot price gives a second bound. Thus
\[
              \boxed{\quad
           \ell \le C''\big(K_0+\min(j,\min A_e)\big) .
                  \quad}                                          \tag{4}
\]
Indeed any circuit through e contributes at most \(p+1\) logical edges. The omitted-slot term in (4) is zero when e is absent. The same argument bounds the true total maximum **off e** on any one lifted circuit. No control of the maximum of the omitted slot is needed.

## 4. Scale and limitations

At any opening in the ordinary derivation, [the mesh theorem](circumference_mesh.md) gives \(j=o(M)\) for every slot, since its raw children are proper. This is uniform even at an unqualified root. Thus (4) gives (1) by comparing the two smallest ratios to \(\alpha M\) at distinct vertices. In particular a linear family of distinct receivers cannot be exceptional merely because their occupied arms have high physical prices. A single actual receiver might still carry a linear bank of starts.

Even without a growing derivation the same argument for a 3-connected physical X of order at most N, using only unit edges and no marker, gives \( \operatorname{circ}(X)\le C(k_y+k_z+1)\) for arbitrary distinct deletions and arbitrary surviving pairs. In (3) use X itself, and if yz is an edge then X minus that edge has two low sites at most, to which (1) of linear omission applies even at order N. No assumption on a defective terminal comparison at the same order is needed.

This counts ordinary lengths. It leaves the problem of realizing an integer interval or a single cycle using several pairs.

[Controls](check_absolute_deletion_count.py) and [receipt](check_absolute_deletion_count.txt) check terminal coverage, the separated receiver geometry and absorption across all 157 three-connected skeletons in the graph atlas and in synthetic menu tests. They use arbitrary positive integer weights for the geometric parts, without imposing dyadic avoidance. No quantitative value for the asymptotic cutoff follows from them.
