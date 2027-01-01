# Consecutive terminal prices at the cost of logarithmic order

1 January 2027 UTC. This uses [quantitative access](priced_access.md) and the [thin-step estimate](../astra63/cheap_paired_runs.md#2-a-bound-on-exceptional-thin-steps). Unlike the separate [direct-rung count](sparse_midpoints.md), it only needs the **number** of binary choices. The permitted order here can be close to exponential in price.

## 1. Statement

Let X be an ordinary raw below N, of order v, true terminal minimum d and maximum p. For any fixed \(r\ge1\) and sufficiently large p there are \(r+1\) consecutive true terminal prices, all at most
\[
              \boxed{\quad d+C_r\big(\log_2(2+v)+T(p)\big),\quad
                  T(p)=p\,2^{-c\sqrt{\log_2(2+p)}} .\quad}        \tag{1}
\]
Here \(c>0\) is absolute. A single genuine serial slot with these parameters has the same property for its complete terminal prices. We do not require \(d=O(T(p))\). In particular all fixed moduli are covered in this price window. The elementary maximum p is stronger when the displayed upper bound exceeds it. The [earlier qualitative conclusion](../astra63/cheap_consecutive_prices.md) at scale p remains useful for very large v.

## 2. Counting all the levels before fixing an uninterrupted subtree

Write \(L=\log_2(2+p)\). Take \(c_0>0\) small enough that \(T_0=p2^{-c_0\sqrt L}\) bounds, up to fixed constants, the errors in [priced access](priced_access.md#1-statement), in the [proper raw and slot minimum test](../astra63/signed_global_tradeoff.md#1-result), and in the thin count below. Use \(0<c<c_0/3\). Suppose no run as required exists through \(d+B\) for some \(T(p)\le B\le p\). We will prove
\[
                              \log_2 v\ge c_r B                  \tag{2}
\]
with a fixed positive constant, uniformly in B.

Take the live threshold \(b=B/(1000(r+1))\). Use the [fixed-cutoff search](power_grid.md#2-the-tree-search-at-a-decreasing-relative-scale) with \(J_0\) large enough that a raw above \(J_0\) supplies \(r+1\) consecutive integer prices. A slot of maximum above \(J>(2r+3)(J_0+2)\) with no live child supplies the run at cost at most its minimum plus \(b+O_r(1)\). Activate such a slot at the stated cost when the search reaches it. Otherwise retain one live child at a rigid step reached by priced access, or in any nonplain continuing parallel alternative when present. At a remaining parallel step retain **every** continuing child, each with two actual unit leads, and call this a plain level. There are one or two children at such a level, and a single child has an opposite cap of maximum at most J. Every live node can make the indicated choice for sufficiently large p as in the cited search. All selected paths are physical with their actual leads, and movement choices on one descent add independently.

Along a ray, all minima for nonplain movements have cost \(O_r(T_0)\) apiece except that the initial step can add d. The number with maximum at least b is at most \(p/b\) by simultaneous extension. Any nonplain movement without a unit change is thin. From [the clock at thin steps](../astra63/cheap_paired_runs.md#2-a-bound-on-exceptional-thin-steps) there are \(O(T_0)\) such steps, each of bounded maximum. Specifically the signed clock at total advance at most p gives \(O(p2^{-c_1\sqrt{\log_2 p}})\) for fixed bounds on the movement and connector. The clock uses arbitrary descent choices. Its two constant bounds follow from the single nonbare-slot reduction and [embedded loss](../astra63/embedded_loss.md). This is the explicit estimate in the proof there, before conversion to the common logical circumference scale.

Stop each ray at \(\lfloor B/100\rfloor\) levels, or at an immediate activation or at r nonplain movements with unit difference and maximum below b. In the latter case vary their r unit pairs independently, paying at most rb beyond minima, and minimize the last live raw. Until this stopping point the entire bill at minima including the last chosen raw is at most
\[
             d+B/50+O_r\big((1+p/B)T_0+T_0\big)
                             \le d+B/20
\]
eventually, uniformly since \(pT_0=o(B^2)\). At a direct activation the same estimate includes the access route, and adding \(b+O_r(1)\) is affordable. Thus under denial there is no early stop. The number of nonplain levels on each ray is \(O_r(1+p/B+T_0)=o(B)\), and their total cost at minima beyond the possible initial d is \(o(B)\). We needed their **total** cost here. No bound on a longest uninterrupted stretch is used.

In any contiguous plain portion of a ray of length s the number of binary levels is at least \((s-8S_0-6)/14\) by [aligned service](../astra63/mixed_aligned.md#counting-lemma), with one fixed dyadic \(S_0>J\). Use the unit edge or an actual power of the bounded alternative at each unary site. Opposing choices at different positions are linked by the two real lead paths inside that portion. Summing the bound over all portions loses just \(o(B)\). Every ray therefore has at least \(B/2000\) binary levels eventually. Under fair choices the largest leaf probability is at most \(2^{-B/2000}\), so the tree has at least that reciprocal number of leaves. Each has an ordinary interior private from the others. This proves (2).

Taking \(C_r\) sufficiently large in (1) contradicts (2) if the budget is at most p. At a larger budget use the fixed whole-price run theorem directly. This proves (1).

## 3. Serial and order consequences

At a serial slot, if some raw term has maximum above the fixed threshold in §1, apply that assertion to just that raw. Every other charge can be kept at its true minimum. Its order is at most the slot order and its \(T\) is \(O(T(p))\) by eventual monotonicity. Otherwise at sufficiently large p there are r bounded terms supplying independent unit changes, by [the unit theorem](../astra63/spare_unit.md) and the unit-join count. This proves the serial conclusion.

For the [expensive restorations at fixed return modulus](direct_burden.md#2-a-fixed-modulus-in-a-growing-logical-graph) one has the stronger demands on the independently selected raw terms
\[
                       p\gtrsim_H n/t,\qquad \log_2 v\gtrsim_H n/t .
\]
Indeed with H fixed exclude all offers at most \(c_H n/t\), using the same double-residue test there with \(c_H\) sufficiently small for its entire period. The same \(O_H(|Q|)\) exceptional count works. Select the dominant raw of each remaining arm by the same margin argument. In (1) here \(T(p)=o(n/t)\) by the upper price bound and the small absolute constant in [shared residues §1](shared_residues.md#1-scope), reducing it if needed. All other terms and this raw at minima together cost \(o(n/t)\). If many v had \(\log_2 v\le c_H'n/t\) for sufficiently small fixed \(c_H'\), choose \(r=H\) in (1) and freeze the other terms at minima. The resulting complete residue menu in the **actual arm** at price at most \(c_H n/t\) permits a simple dyadic closure on two different links with one actual label. The same pigeonhole count discards at most \(O_H(|Q|)\) such records. This proves the stronger assertions.

The argument gives a large physical order requirement in one fixed-modulus branch. It neither forces a fixed modulus nor converts a lower bound on physical order into an absolute logical ceiling.
