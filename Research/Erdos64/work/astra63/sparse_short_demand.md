# Exponential short-cycle demand when the ordinary terminal menu is sparse

30 December 2026 UTC. This result uses a **longest terminal path in the actual graph**. Unrestricted degrees, arbitrarily large interiors and arbitrarily many contacts at one site are allowed. For actual vertex deletions use the [other extraction](automatic_service.md), which pays also for components missing incidences to the deletion.

## 1. Statement

Let G be finite simple dyadic-free of order at most the one-defect minimum N. Let Z be its z vertices below degree three. Take connected distinct terminals and a longest simple path P between them of length m in edges. Set
\[
              k=\#\{\text{different simple terminal lengths}\}-1,\qquad
              d=m-1-4z.
\]
Let \(H=Z\cup V(P)\). Take any \(X\) with \(Z\subseteq X\subseteq H\) and any maximum packing of cycles of length at least \(\ell\ge4\) in \(G-X\). Use the threshold R and the error coefficient \(B=B(\ell)\) in [shared boundary §2](shared_boundary.md#2-one-global-optimum). Take u to be the number of members of this packing of length at most R wholly inside **full** components of \(G-V(P)\) meeting P by an incidence. Full means that no site of the component was in Z. We count each component's contribution with the P sites still deleted. Thus even a packing member meeting P at one site is excluded from u.

For every \(T\ge C_0B\), with absolute constants,
\[
           \boxed{\displaystyle
       d\le C\{k\log_2(2T)+1+B(m+1+u)/T\}.}                    \tag{1}
\]
If \(d>0\), \(k\ge1\) by [ordinary counting](ordinary_log.md). In particular when \(d\ge\delta m\), with \(\delta>0\) fixed, \(m\to\infty\) and \(k=o(m)\), then for each fixed \(\ell\), eventually
\[
                   u\ge (c_\delta m/B)\, 2^{c_\delta m/k}.    \tag{2}
\]
In fact (2) can be required **on different full components**, with at least \(c_\delta m\) of them each containing at least \(c_\delta 2^{c_\delta m/k}/B\) such short members. The estimate holds for each optimum separately. In a growing ordinary body \(z=2\) this uses only its genuine bivalent terminals and the stated order comparison. The size of a substituted exterior comparison never enters.

## 2. Count at small powers, then price all larger components together

Account for P as in [the tree and chord argument](ordinary_log.md#counting-assigned-positions-before-using-any-minimality). Chords cover \(O(k)\) sites. Assign every remaining internal position of degree at least three to one component meeting it. Each nonfull component and each low P site together cost at most \(4z\) plus the large-assignment error. In detail, the components with five or more assignments account for \(O(k)\) sites in total by the disjoint tree estimate. Only components with one to four assignments remain. Let b count the full ones in that list. Thus
\[
                          d\le C_2 k+4b .                     \tag{3}
\]

Choose one real power ear through each of those b full components. The price is at least two and strictly less than its span, by the [full comparison](power_ear_count.md#2-a-physical-application-including-arbitrary-two-contact-sides) and dyadic avoidance. At each fixed power there are \(O(k)\) records. Indeed at that price both left and right distinct tip counts are \(O(k)\) by [the common-price bound](volume_spectrum.md#two-ways-to-pay-for-marked-positions). Parallel pairs give a physical dyadic and every simple dyadic cycle in their projection lifts with the common multiplier. The projection has order below N because at least one open site is outside the tip set. It is therefore 2-degenerate, and has at most twice the distinct tip count in edges. Up through T this accounts for \(O(k\log(2T))\) components.

Let L be **any subfamily** of the remainder. For each of its components use a longest proper passage between any two different feet, of price above T.
These components are still distinct entire components off H, since they contained no vertex of Z. Write \(u_L\) for the short members wholly within them. We have
\[
                  |L|\le C_3\{1+B(m+1+u_L)/T\}.              \tag{4}
\]
We may assume \(d>0\), giving \(|H|\le 2m+1\). Apply the [actual long-return calculation](automatic_service.md#2-remove-the-actual-long-returns) at H, with P as the single real rail and the prescribed subfamily. In detail, [shared boundary](shared_boundary.md#2-one-global-optimum) supplies simultaneous passages priced by intervals with summed errors at most \(B(|H|+|L|+u_L)\). Apart from \(O(B(|H|+|L|+u_L)/T)\) exceptions, each interval has excess at least \(\eta T/2\). Project these latter ones to bins of at most \(\lfloor\eta T/4\rfloor\) consecutive P sites. There is no circuit, even a loop or parallel pair, because the physical turns in the bins would give one simple cycle interval reaching the double of its lower endpoint. Thus there are only \(O(1+m/T)\) nonexceptions, proving (4) after absorption. This argument works with repeated tips because the projection visits a given bin at most once. Only one open route per chosen component is needed. Apply (4) to the whole remainder in (3), proving (1).

## 3. Cost inside the original components

Set \(T=\lfloor 2^{c_0 d/k}\rfloor\) with sufficiently small **absolute** \(c_0>0\). In the regime of (2), T tends to infinity and so exceeds \(C_0 B\) eventually. The small powers and all additive k errors leave at least \(d/8\) full components of the selected remainder. This follows by choosing \(c_0\) so that the term proportional to \(c_0d\) in (3) after the small powers is at most \(d/4\), since every \(O(k)\) term is \(o(d)\).

Apply (4) just to the components containing fewer than \(T/(2C_3 B)\) short members each. Since \(u_L\le |L|T/(2C_3B)\), there are at most \(2C_3(1+B(m+1)/T)=o(m)\) of them. This gives the claimed separate counts and their sum (2). One can choose **any** power ear to select the initial price. In particular choosing the smallest price ensures that every proper power ear of each remaining component costs above T.

There is a useful version with access. Use the same subfamily and its longest proper passages, yet still scale the demand just by T. For an additional cut Q **outside H** split each passage at its cut sites, reserving the fixed edges between consecutive boundary sites. Rejoin after joint pricing, as in [shared boundary §3](shared_boundary.md#3-a-supply-of-short-members-forced-by-a-bank). This adds \(O(B|Q|/T)\) to (4) with \(u_L\) now counting the short packing members wholly inside the actually touched components off \(H\cup Q\). A passage completely consumed by Q contributes only fixed-edge costs, already counted in that error. The bins and physical turns are unchanged. Thus if an interior never reaches a short target in its component off the cut, no packing term is needed there.

In particular let \(a>0\) be a sufficiently small absolute constant. Except on \(O(1+Bm/T)\) more components, each longest proper passage has at least
\[
                               \lfloor a T/(B R)\rfloor
\]
vertex-disjoint approaches from different internal sites of the passage to **different** short members of the one optimum inside its own component. The approaches miss every other selected passage and P. Indeed take the subfamily failing the quota, and in each component separate sources and targets by fewer than the quota many vertices or whole target groups. This is the vertex/group form of max flow, with one final sink arc per target and unit capacities at all sites. It includes zero-length paths at shared sites. Put all removed sites and the entire removed targets in Q, costing at most \(a T|L|/B\) sites. Trim on reaching the first target.
Every surviving fragment is separated from every intact target. The touched-component packing term is zero. Absorb the additional cut cost for small a. The approaches in the other components are simultaneous since those components are disjoint. They can be trimmed at their last source and first target. No bound on the lengths of the approaches has been used.

The demand is exponential in the **inverse density** \(m/k\), not in m. The threshold T cannot exceed m if the large-component conclusion is active. This strengthens the [order bill](ordinary_log.md) to individual short members accessible in individual components. It does not bound their number independently, and it does not resolve the case of a positive linear number of attainable lengths that omit the particular desired prices.
