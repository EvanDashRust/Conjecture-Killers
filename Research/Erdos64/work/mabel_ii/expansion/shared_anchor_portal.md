# A linear cut and degree obstruction for activation inside a price band

2 January 2027 UTC. This removes the factor of the growth radius from [the common-hub degree estimate](shared_anchor_hub.md). A hypothetical cut of the active approaches need not hit every short path to the hub. We replace each of its sites by a single site admitting a true two-arm fan, or by a single starting position. A new wave cannot end actively on a fan. Although it can end actively at the older blocking witnesses, only a bounded number of its steps can enter any one such group.

## 1. Result

Use the [common-hub setup](shared_anchor_hub.md#1-statement), including the original path P of length m, the adjustable networks of fixed k, and the assumption of no useful activation with all k changes inside \([m-\eta m,m+\eta m]\). Put \(R=\lceil C_k s\ln(2n)\rceil\) as in that note, \(R\ge2\). Here require
\[
            \eta m\ge C''_k(1+z+\tau_s(X)),\qquad
            \eta^4m\ge C''_k R^2,\qquad 0<\eta<1/4 .            \tag{1}
\]
All constants are absolute at the fixed inputs.

For some actual P site h consider the adjustable ears to h at prices and open support orders at most R. Use every physical realization among the prescribed options, with its actual starting site, and require the open part to miss P. Then **every vertex set meeting all these paths off h**, allowing hits at the start, has size
\[
                          \boxed{\ \ge c'_k\eta^3m.\ }         \tag{2}
\]
Consequently h has at least this many different neighbors off P in the working graph. There are also at least this many distinct P starts, all at distance above \(\eta m\) from h along P. By Menger there are this many physically disjoint approaches open off P except for the common terminal h if the length and activation conditions are dropped. This last deduction does not give a simultaneous packing of the original activated ears at bounded length. A fully private list for the same h of size \(\gtrsim_k\eta^3m/R\) follows just by greedily deleting whole supports, each of order at most \(R+1\) off h.

With \(\Delta\) denoting the largest working degree at a P site, a useful adjustable price is therefore forced within additive error
\[
                  O_k\big(1+z+\tau_s+m^{3/4}\sqrt R
                                           +m^{2/3}\Delta^{1/3}\big)     \tag{3}
\]
whenever this order is sufficiently small compared with m. Indeed take \(\eta\) to be a sufficiently large constant times the expression divided by m. At bounded original damage, \(m\ge n^a\) with \(a>0\) fixed and the [all-power rank inputs](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start), we may take \(\tau_s=0,\ R=n^{o(1)}\). Thus **\(\Delta=o(m)\)** suffices for activation at every fixed relative band about an attained price, including ordinary prescribed pairs with no cheap exterior assumed. The [ordinary mesh theorem](metric_jump_mesh.md) permits approaching intermediate target prices first. The conclusion is about some adjustable route in a band, with no one particular network prescribed.

## 2. One replacement for each site of a proposed cut

Here is a finite graph fact. In a working graph take an initial set I of allowed P starts. Regard paths from I to some site q off P of length at most R, missing P after that first site, and also avoiding a fixed older set \(Z_0\) off P. Assume at least one exists.

There is a site \(c_q\) on **every** such path with one of the following properties.

* It is their only possible start in I.
* It lies off P and there are two paths from \(c_q\) to different I sites, having no other sites in common and no additional P or \(Z_0\) visits. Their combined length is at most \(R(R+1)\).

Indeed choose one reference path. For each of its at most \(R+1\) vertices missing on some other eligible path add one such path. No bypass at q itself is possible, so at most R extra paths are needed. In the union take the first site \(c_q\) on the reference path common to every selected path, reading toward q. It lies on every eligible path by construction. If it is a P site we have the first case. Otherwise no one vertex different from \(c_q\) meets all prefixes up to \(c_q\) of the selected paths. Such a vertex would be earlier on the reference and also common to all selected paths. The two-fan form of Menger's theorem now gives the second case, stopping at the first P sites. All edges used are in the selected union. The witnesses certifying the fan need not preserve the original short paths.

Suppose a new adjustable arm F goes from an allowed P start to a site \(c_q\) of the second kind, with price and support order at most R, avoiding \(Z_0\) including on its adjustable network, and missing P internally. The two fan paths together form an ordinary simple P ear J. There is a simple P ear through the adjustment in the union of J and F, with both tips in I. To see this take one edge of F at its open adjustable set. If the edge belongs to J use J. If it occurs between two successive J hits on F, use that whole excursion instead of the J interval between the hits. The hits are distinct by simplicity. Otherwise the edge is on the prefix of F up to its first J hit. Use this prefix and one J continuation to a different P end. Here F starts off J since the edge precedes its first hit, and the first hit cannot be a J terminal. These arguments also cover F starting at a J end, when no prefix before first contact exists.

The new P ear uses the whole adjustable network between its two gates because its endpoints are outside the network. Thus all the k changes can be installed even if J used part of the same network before choosing the new path. Each price, and the order of its open support with the whole adjustable set, is at most
\[
                            R(R+1)+2R\le4R^2.                 \tag{4}
\]
The resulting ear misses \(Z_0\) and has different I ends. This step uses one genuine path after choosing a fan for one q. No disjointness between the auxiliary tests for different q is needed.

## 3. Fix the old witnesses at a larger price

Take \(A\ge1\) from [the localized wave](shared_anchor_local.md#2-the-localized-wave). Use \(C''_k\ge10^{18}A^3\) in (1), increasing also for any fixed thresholds. Run just [the separation in bins](shared_anchor_hub.md#3-a-shortest-separation-in-bins) at \(R_*=4R^2\) for both active and ordinary ear lists. Its local matching orders concern different actual tips and are valid for the larger price.

Write \(l=\eta m/(1000A)\) for the bin width and H for the number of bins. The outputs are a region J, a list of selected ordinary and active blocking arms, their P tips B, the subset \(B_*\) of active tips, and their open supports \(Z_0\). Put \(b_0=5H^2\). We have
\[
\begin{aligned}
     |J|&\ge\eta m-2(l+1),\qquad b_0\le 2\cdot10^7 A^2/\eta^2,\\
     |B|&\le2b_0,\quad |Z_0|\le b_0 R_*,\quad
                       b_0R_*\le 10^{-9}\eta^2 m/A .
\end{aligned}
\]
There are at most \(b_0\) components of the recorded open supports, retaining the actual edges of the witnesses. Use
\[
                         I=J-(B\cup\{\text{two P ends}\}).
\]
By maximality every active ear through cost and support bound \(R_*\) starting in I and missing \(Z_0\) on its open support has its other end in \(B_*\). In particular its two ends cannot both belong to I.

Suppose every h in \(B_*\) has fewer than \(c'_k\eta^3 m\) sites off h hitting every indicated active R-ear to h, allowing a hit at the P start. Let T be the union of these proposed cuts. We may require
\[
                               |T|\le\eta m/(10^5 A)
\]
by the bound on \(b_0\), choosing \(c'_k=10^{-14}A^{-3}\).
Block all starts in \(I\cap T\). For each working q in T off P outside \(Z_0\), use §2 at the original I, ignoring any later blockages. Skip q when there is no eligible path. If its selected site \(c_q\) is a P start block it too. Put the other selected sites into a new set Q off P, disjoint from \(Z_0\). At most \(2|T|\) additional P starts and \(|T|\) further ordinary sites have been blocked.

Two consequences are important.

1. An R-arm selected from an unblocked start, with open support missing P, \(Z_0\) and Q, cannot be active and end on P. Its other P end would have to be in \(B_*\). At that h use its proposed cut on a selected realization. The new start is unblocked and h is excluded from its own cut. The hit must be an internal q in T. The prefix to q is one of the eligible paths of §2. It would have used \(c_q\), impossible.
2. An adjustable R-arm avoiding \(Z_0\), from an unblocked start and stopping in Q, is also impossible. The two-fan transfer (4) gives an active ear in the larger budget between two I sites missing \(Z_0\). The fan may use sites of Q or other new marks. None was required to be avoided in the old matching test, and its maximality is already contradicted.

## 4. Exhaust the older contacts

Use the localized wave repeatedly from the remaining unblocked starts, with Z initially \(Z_0\cup Q\), all those ordinary sites forbidden internally, and the extra list for the open network empty. After each step block the new start and its whole new open support, adjoining that support to Z. By §3 each new arm can end only in \(Z_0\) or on an earlier arm, and hence attaches to one of the original \(b_0\) or fewer components disjoint from Q. The attachment graph here retains only the chosen paths and networks. No adjacency to another component at an unused edge joins the two for this count.

Try
\[
                             J_0=\lceil4b_0/\eta\rceil+1
\]
steps. Throughout them the number of newly blocked P sites is at most \(J_0+2|T|\), and
\[
                       |Z|\le b_0R_*+|T|+J_0R.
\]
These counts together are below \(\eta m/(1000A)\) by (1), \(\eta<1/4\), the bound on \(b_0\), and \(R\ge2\). The number of start sites is above \(\eta m/2\). The relevant boundary in the localized wave has size at most \(2(l+1)+|B|+2+J_0+2|T|\), by the two margin bins and the passive blocking lists. We only count neighboring sites accessible by P edges or by R-ears missing Z internally, exactly as in [the restart check](shared_anchor_hub.md#4-the-localized-wave-can-always-restart). The threshold is therefore met at every one of these steps.

Any two starts attached to the same old component have separation above \(\eta m\), by [the fixed continuation test](shared_anchor_hub.md#5-a-bounded-charge-per-open-component). It uses the adjustments on just the most recent arm and the order bound on Z. Hence there are at most \((1+1/\eta)b_0\) steps, contrary to the choice of \(J_0\). This proves (2).

The argument shows that a small cut cannot suppress all the active witnesses to h. It does not bound degrees independently of m. In particular this is a conditional activation result at a prescribed scale, with the high-incidence obstruction in (2) still allowed.

[Finite checks](shared_anchor_portal_check.py) and [receipt](shared_anchor_portal_check.txt) test the replacement for a proposed blocker, real marked-edge transfer and the rounded budgets.
