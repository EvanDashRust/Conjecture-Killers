# Pass 850 — variable-scale path compression and the bounded-ratio series-ring ceiling

**Two deductions toward the true ceiling.** We extend the local sparse-center obstruction of Pass 849 to radii growing with the graph, including the sublinear minimum arm prices in Mabel's genuine large-gap hub theorem. Separately, Mabel II's new actual incidence forest theorem gives an absolute series-class bound when the real terminal price ratios remain bounded, together with an exact dominance dichotomy for the unrestricted class. Neither assertion uses an assumed upper bound on the unknown minimum order. The surviving unrestricted receiver may still have arbitrarily large detour ratio and be remote from the thin ball; #64 remains open.

## 1. Variable-radius compression, including several disjoint paths

Let H be the true 2-connected enlarged one-defect minimum, of order N, B a nonempty actual site set, M≥1 an integer (allowed to grow), K≥2 an integer, and \(\mathcal P\) a family of f vertex-disjoint simple physical paths. Let
$$
 V=|B_{KM}^H(B)|,\quad
 Z=|\left(\bigcup_{P\in\mathcal P} V(P)\right)\cap B_M^H(B)|,
 \quad b=|B|.
$$
The paths are not required to be geodesics, longest paths, or wholly within the neighborhoods. For every fixed \(\gamma>0\) there is a fixed K=K_\gamma, independent of M,b,f,N, for which
$$
 \boxed{ Z\le 2\gamma V+
 C_\gamma\{2+300(K_\gamma M+1)(b+1)+f\}.}                       \tag{1}
$$
Here \(C_\gamma\ge1\) is chosen from the finite qualitative weak path-mass theorem of [Pass 806](Pass-806.md#2-uniform-weak-all-scale-path-coverage-in-arbitrary-g) and the block-transition version [Pass 808](Pass-808.md#1-uniform-local-weak-path-input). Use that finite-test route, not disputed power-exponent constants. We keep the ample block-count coefficient of [Pass 849 §1](Pass-849.md).

To prove (1) let \(H_{M,K}=\sum_{r=M}^{KM}(r+1)^{-1}\ge\ln(K/2)\). All distinct spheres about B in this range lie in the larger neighborhood, so some \(r\in[M,KM]\) satisfies \((r+1)|S_r(B)|\le V/H_{M,K}\). Put W=B_r(B). Its actual exposed sites are contained in S_r(B), its intrinsic distance to B is at most r, and its low count is at most \(|S_r(B)|+1\). By the actual block/site-tree hull argument of Pass 849,
$$
 b(W)\le300(r+1)(b+|S_r(B)|+1)
 \le300(KM+1)(b+1)+300 V/H_{M,K}.
$$
The fragments of the original disjoint paths in W are disjoint actual paths of W. Their number is at most f plus the number of exposed sites, since every non-initial fragment enters an exposed site and all original path vertices are distinct across the family. Their total site count is at least Z. By the fixed qualitative weak-path bound, with |W|≤V≤N, the upper count is at most
$$
 \gamma V+C_\gamma\{2+300(KM+1)(b+1)+f+302 V/H_{M,K}\},
$$
increasing the harmless additive constant if needed for the original low site. Choose a fixed K≥2 with \(302C_\gamma/\ln(K/2)\le\gamma\). This gives (1). Unlike an additive shell average, the harmonic choice controls the **product** of radius and layer size; the radius itself need not be bounded.

Consequently for sequences at scale \(m\to\infty\), with \(Z\ge c m\) for fixed c>0, and
$$
 M(b+1)+f=o(m),
$$
for **every** fixed \(A>0\) there exists a fixed \(K=K(A,c)\) such that \( |B_{KM}(B)|>A m\) at sufficiently large m. Indeed choose \(\gamma<c/(4A)\) and use (1) with the second term \(o(m)\). The statement allows arbitrarily large M provided the displayed product is sublinear. It gives local volume at a controlled multiple of the compression radius, not just a lower bound on the entire host order.

In the thin-ball setting \(|B_R(v)|\le A_0(R+1)\), one may take \(m=R\), replace b+1 and f by the same sublinearity conditions, and require \(B\subset B_{R-KM}(v)\). Then a fixed positive fraction of R sites of the indicated paths cannot be compressed near B at radius M. This strictly extends the fixed-radius version of Pass 849.

## 2. Apply to Mabel's actual selected common-power hub

Use the hypotheses of Mabel II's [shared_min_power](https://github.com/EvanDashRust/Conjecture-Killers/blob/f2827b579552d9b02c81098cc9ac4b7c4336fe88/Research/Erdos64/work/mabel_ii/expansion/shared_min_power.md) and [shared_same_power](https://github.com/EvanDashRust/Conjecture-Killers/blob/f2827b579552d9b02c81098cc9ac4b7c4336fe88/Research/Erdos64/work/mabel_ii/expansion/shared_same_power.md): maximum terminal or cycle price m, no savings in (W,H), H≥εm and \(1+W=o(\sqrt m/\ln(2m))\), small original low count and the stated power-service, detour and signed comparison inputs. The selected physical longest route may differ from the initial one. There are linearly many distinct stations on one actual simple rail, all with actual arms to a single true label q off the service rail, and with \(\min A_i=o(m)\) uniformly in the final same-q selection (including its fixed prefix). Use that final same-label assertion, not unrelated folded minima at several labels.

Let \(M=\max(1,\max_i\min A_i)=o(m)\). Each station belongs to \(B_M^H(q)\) by its individual actual shortest arm. No assumption that simultaneous arm choices coexist is needed for this metric conclusion. Apply (1) with B={q}, one simple service rail and \(Z\ge c_\epsilon m\). We obtain:
$$
 \boxed{\forall A>0\ \exists K(A,\epsilon)<\infty:
      |B_{KM}^H(q)|>A m\quad\text{eventually}.}
$$
Here balls are in the true 2-connected minimum H, even if the service is built in a strict physical subgraph. This is a local volume bill around the actual hub at distance \(o(m)\), not merely the original global off-cycle order bill.

In particular no such selected q can lie a fixed positive relative margin inside a thin completed radius-R ball if \(m\asymp R\). If \(|B_R(v)|\le A_0(R+1)\), \(c_0 R\le m\le C_0 R\) and \(d_H(v,q)\le(1-\eta)R\) for fixed positive \(c_0,C_0,\eta\), take A larger than \(2A_0/c_0\); the radius KM=o(R) is inside the ball eventually, contradiction. Mabel's construction chooses q from the old R-rail labels on the prescribed route outside the substituted bin, before replacements. Thus a prescribed longest route wholly in such deep interior and carrying a macroscopic near-top gap cannot satisfy all of Mabel's stated inputs. Crucially the replacement route need not itself be known to lie in the ball: its stations are brought into the hub neighborhood by their actual shortest arms.

This does not say that every selected hub in a huge receiver is accessible from the old thin ball at this scale. Nor does it cover the surviving scale hierarchy \(m/R\to\infty\) with minimum arm distances possibly much greater than R. The statement is a new local pressure on the actual near-top high-gap alternative; all the cited signed and service inputs keep their own hypotheses.

## 3. Absolute ceiling for series rings of bounded aggregate detour ratio in two groups

Let H be the true vertex-minimal one-defect dyadic-free graph, with maximal physical series class of m components and charged extrema a_i,b_i as in [Pass 816](Pass-816.md). Use Mabel's new [radial_incidence forest theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/f2827b579552d9b02c81098cc9ac4b7c4336fe88/Research/Erdos64/work/mabel_ii/expansion/radial_incidence.md#1-simultaneous-bound) at \(\epsilon=1/2\) and fixed proper price ratio R0. Denote its finite guard by \(D_*(R_0,1/2)\), raised to an integer at least 3. Its guarded signed-comparison dependencies remain explicit.

**Claim.** There is no partition of the actual series components into two nonempty groups I,J for which
$$
 A_I=\sum_{i\in I}a_i,\quad A_J=\sum_{i\in J}a_i
      \ \ge D_*,
 \qquad
 \sum_{i\in I}b_i\le R_0A_I,\quad
 \sum_{i\in J}b_i\le R_0A_J .
$$
Reorder the genuine components to make the two groups consecutive arcs; this preserves exact cycle lengths, order and degrees by Pass 816 and hence the true minimum property. Choose as the two actual labels the first port of each arc (the cut is just before that port). The open region of an arc consists of its pieces and all its joins through to the next chosen label, omitting its own first label. It is connected: deleting a first port from a nonsingleton physical series piece leaves a connected graph, since any other component would have no way of attaching to the rest of H after this port is deleted. Each group with A≥3 contains a nonsingleton component and has nonempty open interior. The two open regions have disjoint interiors and together with the two labels partition H. Each individual test has strictly fewer than N sites, because the opposite open region is nonempty. Each open star is retained; at most one low site across both opens. The proper paths from its starting to next label traverse precisely the charged passages in that group, so the actual minimum and maximum are exactly the indicated sums.

Their bipartite incidence graph on the two regions and two actual labels is the four-cycle: every label is shared, \(\lambda=0\), and \(z\le1\). Mabel's theorem deletes at most \((\lambda+z)/2\le1/2\) incidence edges to obtain a forest. This is an integral number, necessarily zero, contradicting the four-cycle. No artificial identification of cut edges and no duplicated receiver has been used. The same argument works with more arcs.

**Consequences.**
1. If each actual component has \(b_i/a_i\le R_0\), then
$$
 \boxed{ m\le 2D_*(R_0,1/2)-1.}
$$
Indeed two halves with at least D_* components each have minimum at least D_* because every charged minimum is at least one. This is a conditional absolute series-class ceiling even with unbounded individual component orders, degrees or minimum prices.
2. Write \(A=\sum a_i,\ B=\sum b_i\). If \(B/A\le \rho\) and \(\max a_i\le (1-\delta)A\) for fixed \(0<\delta<1\), then for \(A\ge 2D_*(2\rho/\delta,1/2)/\delta\) the ring is impossible. Greedily group components until their total minimum first reaches \(\delta A/2\); that group is at most \((1-\delta/2)A\) and both groups have minimum at least \(\delta A/2\). Both ratios are at most \(2\rho/\delta\). Thus any surviving growing family with bounded overall ratio must have one component bearing \(1-o(1)\) of the charged minima.
3. In the Pass 815–816 bounded-piece-bank setting, that bank has bounded ratio and growing charged minimum. Fix an actual bank with its full interval [l,u]. The remainder's total charged minimum is at least u−2l+1, which grows by the bounded ordinary bank's signed surplus. If the remainder also had bounded aggregate ratio, the two-arc test would exclude it. Hence the complementary receiver family must have **diverging aggregate ratio**; when a single receiver remains, its own max/min ratio diverges. No assumption about the density of its menu is used in this implication.

This uses Mabel's new incidence theorem rather than assuming its price interval comparison at order N. It closes the bounded-ratio escape, not the unbounded-ratio single receiver: the certified synthetic countercontrol at [Pass 834](Pass-834.md) with many safe dyadic windows explicitly survives that remaining regime.

## 4. Next target

The variable compression eliminates a wide-gap common hub near a thin-ball scale, and the incidence comparison forces the physical receiver outside the bounded bank to pay genuinely unbounded detour ratio. These constraints still do not require the receiver's selected hub to be near the original thin ball or its near-top gap to be a positive fraction of its maximum. Resolving those two escapes, or finding a strictly smaller physical replacement for the giant receiver, remains the main Broken Chain objective.

[Controls](check_pass850.js) and [receipt](check_pass850.txt) check the harmonic averaging, variable block bounds and the simple hub amplification inequalities. The ring deduction is analytical, conditional on the exact Mabel incidence theorem; no claims of a graph census or a new unconditional hard ceiling are made.
