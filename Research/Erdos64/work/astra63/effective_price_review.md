# Review of [effective log price](effective_log_price.md)

I found no substantive failure in (1)–(3) under the stated least-failure and raw relative-gap assumptions. This review checks the transfers from the cited results, without independently reproving the underlying detour or interpolation theorems. The bound is conditional on b and R. It gives no independent bound on either parameter.

## Logical graph and weighted trim

The actual decomposition in [general pole geometry](general_pole_geometry.md) gives distinct anchors, private open slots and full incidences in each private interior. Any logical subgraph of minimum degree at least three could be restored in full to a physical subgraph of minimum degree at least three below N. Thus 2-degeneracy applies to the opening without its marker, giving the required edge bound. A least (W) failure excludes parallel nodes throughout, and the real slot sums inherit R-bounded gaps by increasing a single nonmaximal coordinate as in [bounded gap singleton](bounded_gap_singleton.md).

The three marks for the neighbor test should include the two marker ends and, if necessary, an extra distinct padding site. Every unmarked set leaves at least three sites in the original skeleton. Its outside neighbors there all survive, since a site losing any incidence is marked. This remains true at the distance cut even if some initial marks were dropped. A shortest route to the link endpoints for a surviving site remains inside the retained levels.

At the weighted cut, reapply [whole circuit width](whole_circuit_width.md) to the retained graph, as allowed in the draft. Subdividing each light edge at its lower price cannot create a circuit with partial use of a subdivided edge because its internal vertices have degree two and no other incidences. The shortest-turn sum on each simple quotient circuit is at most \(h=bD^i\). The minimum link width exceeds \(100h\). If \(p\) are the assigned power coefficients, then on every simple circuit C with nonempty link set A, even with repeated visits,
\[
        r(A)=p(A)-\ell(A)\le D_C-\ell(A)<d(C\setminus A).
\]
The lower inequality on a circuit without links is automatic. On a simple projected circuit the maximizing upper turns in different components are independent, with total B at most \(2h\). Its translated link interval overlaps that of the shortest lift, since the difference in light costs is below the link width. The common dyadic band gives \(2\ell(A)+|A|+B<2p(A)\). Integrality of \(p(A)\) on this circuit gives exactly \(2r(A)\ge B+|A|+1\), including loops and digons. These are the two hypotheses of [weighted turn charge](weighted_turn_charge.md), on the logical graph. No degree assertion applies to the subdivisions.

There is an optional stronger check on inherited prices. All assigned sums on simple projected circuits are multiples of one common power \(P_*>100h\), by their lower bound from link widths. Every nonempty even link set A has \(p(A)>\ell(A)\) and \(p(A)\) a multiple of \(P_*\) by circuit decomposition. On any original simple lift with links, \(D_C\) is also a multiple of \(P_*\) and the actual low light sum is at most h. Thus \(0\le D_C-p(A)<h\) forces equality, even for repeated visits. The fresh application after trimming already suffices.

For the level count, each of the \(2d\) dyadic groups after the first term in the harmonic sum contributes at least one half. This gives the strict inequality needed for selecting t. The [harmonic neighborhood](harmonic_neighborhood.md) bound on the rounded coefficient of b is
\[
                  2100(4T/J+1/d)=2625/d=(21/80)/u .
\]
Deleting the sparse band does not remove anything above \(D^{J+1}\).

## Full restoration below a cut

The sorted-width comparison uses the original opening. A nonbare light slot f can be tested on its own circuit with the largest link because the opening is 2-connected. Its first excessive gap would yield, after adding the reserve, an interval with contribution \(x-2d_f>w_m/(2R)>b\). This is impossible even allowing a loss of one on every remaining edge. Hence the actual maximum satisfies \(p_f\le b+2w_f\). Bare edges cost one. A simple circuit with a link in the partial physical expansion uses at most b complete light slots, because a private slot can be entered and left only at its two distinct contacts, and a simple cycle cannot repeat an anchor. Thus the light sum is at most \(2S_i\) on all such lifts, not just shortest ones.

The partial expansion is simple and 2-connected by the bypass and block-chain argument in [connected exterior](connected_exterior.md). That structural argument does not require the light graph alone to be connected. All nonmarker degrees are full, and all light components are actual dyadic-free subgraphs of the body below N. With all skeleton sites as anchors each separating anchor cut, after the formal marker is restored, has at least three crossing edges by the underlying rigid skeleton and edge-disjoint slot realizations. These are precisely the [component offsets](component_offsets.md) hypotheses. The same interval overlap applies to the actual longest lift. For one link the lower comparison is strict on a shortest return, giving \(2d>2r\ge b_{\rm return}+2\), contrary to site deficit. No estimate here needs the numerical margin.

## Height, antichain and logarithm

The widest slot interval covers the **width** of the separately constructed low interval in [exceptional price bound](exceptional_price_bound.md), even if their starting prices differ. A child baseline is positive since a two-lead low is at least three. Thus every immediate baseline slot cost is at most W, and every simple route or circuit has baseline cost at most \(bW\), so \(T_0=b^2W\) is safe. For the clock, the disjoint-edge theorem needs square and octagon exclusion only after both marked edges are deleted. All incompatible nonbare slots then become bridges. If the two marked edges meet, their common site is a marker end of degree three, and deleting it leaves at most one extra bivalent off the two prescribed sites, so [fixed two spare step](fixed_two_spare_step.md) suffices. The alternatives in each advance and the two caps are separate uses. The height and antichain estimates apply to the actual maximizing tree, with the lower baseline used solely to bound the number and minimum costs of terms.

For \(s_0=4R\) and \(A_0\ge1\), bounding each integer log ceiling by its integer argument gives \(K_0\le128s_0^2 A_0\). Hence the final sum is at most \(2048s_0^2 A_0^3\), and \(2048\cdot129^3=4396419072<2^{40}\). The small root and off-tree occurrences are covered by the same bound. In the logarithm after removing \(9rb/u\) the constant and \(\log_2 b\) coefficients are at most
\[
       41+2r+9(J+3)r+9\cdot6300Tr,\qquad 18+9(J+3)
\]
respectively. Both are at most \(\Lambda\). For an explicit target \(1/q\) choose \(u=18rq\), evaluate \(\Lambda\) at that u, and take \(b\ge\max(64,(2q\Lambda)^2)\). Then \(1+\log_2 b\le\sqrt b\), yielding \(\log_2(2+P)/b\le1/q\).

## Replay

Run `python -B check_effective_log.py` and compare `check_effective_log.txt`. The checks exercise shifted intervals on both sides of the upper band limit, the strict single-link case, the symbolic width and harmonic coefficients, the cap overshoots and parity, and the antichain bound. They do not instantiate the giant bound W or enumerate skeletons.
