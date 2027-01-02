# A single generator threshold and a quarter power of bounded-stretch prices

2 January 2027 UTC. This improves [the centroid estimate and elementary price test](shared_cheap_tree.md) when also using the [two-rail count](../../astra63/power_rail_count.md#1-statement-and-the-only-pair-test). An important point for the rank bound is that the long part of **every** child ear may go unexamined in the next test. We can keep the original generator threshold throughout.

## 1. A bounded expenditure on short records

Use the base B, terminals u,v and list in [the earlier counting note §§2–3](shared_cheap_tree.md#2-all-short-records-at-one-power). Let r be the original geodesic scale, h the fixed maximum ear depth, \(k\ge2\) the upper bound on different actual terminal prices at cost through \(C_h r\) where \(C_h=10^6(h+1)^2\). The initial terminal path has length at most \(201r\). Each of the at most h successive ears in B has price at most \(4r\). Take
\[
                     t=\left\lfloor\frac{r}{10^{20}(h+1)k}\right\rfloor .
\]
We can suppose \(t\ge10\). The short records each have two different B ends and power price at most \(2t\), allowing 1,2. Their open supports are private off B, with different edges outside B and no repeated or pre-existing direct edge. Then
\[
                    \boxed{\#\text{short records}
                           \ll_h k\ln(2r)\ln(2t).}             \tag{1}
\]
The list and the caps are in a dyadic-free host of order at most \(2N\). Any additional restriction to a permitted neighborhood needs only to contain B and the short records.

At a fixed power the records project to a simple dyadic-free graph on the relevant tips, so number at most a constant times the **number of distinct tips** by [hereditary linear sparsity](radial_label_rank.md#1-prescribed-physical-connections-inside-each-component). Thus for any sublist it suffices to count its distinct tips, with a factor \(O(\ln(2t))\) for summing over powers. We can use one record per specified tip among any chosen set of tips of one rail when applying the two-rail argument.

Take \(\alpha=10^{-14}\) from [the unequal-price rail estimate](../../astra63/power_rail_count.md#1-statement-and-the-only-pair-test). We will make price tests using **in total at most \(\lceil 8k/\alpha\rceil\) records**. Regardless of which combinations are taken in those tests, all the extra cost is at most \(2t\lceil8k/\alpha\rceil\le r\), leaving more than enough room for the base. The condition on two different prices in that theorem follows by a real cycle of twice the larger power at a forbidden equality. At equal prices the designated tips on its first rail are distinct.

## 2. Paying for all tips

Assign each record to one actual covering u,v path R through one of its tips, using at most \(h+1\) such paths. Start with the records whose two ends lie on R. Split R into halves of numbers of sites, and repeat within each half down to singletons. At a node interval I use the records first separated by the corresponding cut. All supplied paths in this test run between the two extremes of I. They may be used independently across disjoint I at the same depth, keeping the rest of R fixed.

At one fixed depth let \(m_I\) be the larger of the numbers of distinct tips on either side of a cut. Take \(0\le u_I\le m_I\) chosen tips on that side, and one record per chosen tip. The local rail test gives at least \(\alpha u_I\) different actual prices using these records, by deleting just the cut edge and taking the two actual sides as rails with their prescribed outer ends. Also keep the untouched interval. When \(u_I>0\) this yields excess cardinality at least one, since a single powered ear cannot have price equal to its span, by simplicity or the doubled power. The excess cardinality is therefore at least \(\alpha u_I/2\).

If \(\sum m_I\ge\lceil 4k/\alpha\rceil\), allocate exactly this many chosen tips at that depth. Integer addition of the independent price sets gives excess at least \(2k\) in the original price test, within the stated record budget. This is impossible. Thus the total number of distinct tips at each depth, summed over cuts, is \(O(k)\), giving \(O_h(k\ln(2r))\) in all.

When the second tip is off R use [the elementary path partition](shared_cheap_tree.md#3-the-other-tip-off-the-chosen-covering-path) verbatim. Each resulting class has one rail on R before z and another based at z missing R afterwards, and fixed flanks in R for lifting to u,v. A linear bound on either distinct-tip count now follows directly by taking \(\lceil 4k/\alpha\rceil\) chosen tips if available on that particular rail, using it as the first rail in the estimate. No prescribed tip on the other rail is needed. All queries use only the same records and B, so this proves (1).

## 3. No lower threshold for the later rounds

Apply the same [four-case test](cheap_branches.md#1-the-test-at-an-internal-site) at **\(D=r\) at every round**, retaining the same t. The initial geodesic step is as in [the price count](cheap_geodesics.md#2-starting-the-branching-without-losing-a-power-of-k) with a smaller t, so its discarded neighborhoods are smaller. At every later round examine the first \(t-1\) internal sites of the latest ear just as before. We give the separation checks with this price convention.

* Case 1 creates a child ear of length between t and \(4r\), so the terminal base B after adding it has grown by at most \(4r\). No part of its tail after the first t edges is needed to reach the next test sites. A later ear can see the far end as an old label.
* Cases 2–4 are unchanged. In particular in case 4 the absence of prices in \([t,4r]\) forces the low part's maximum below t by the original middle test. A mixed-incidence use of a generator of cost at most r would create an ear of cost at most \(t-1+r<4r\), hence still below t. Thus a charged missing row vanishes even on the **r-short** span. The component diameter bound \(2t\) and the powered witness cost \(2t\) were both on the low part, independent of r.
* At each node use the same separation \(L=40(h+1)t\) of the selected first neighbors in \(X-V(B)\). Whenever two chosen chains depart from the same earlier node with base \(B_0\), each later tested site on its own chain lies off \(B_0\) within \(5(h+1)t\) of its first selected neighbor in \(X-V(B_0)\). This uses only successive first t steps and the short components just described. Each edge of the local rank graph has an endpoint in this same range, allowing one more step. If the other endpoint is a tested site of the other chain it too lies off \(B_0\), contradicting the separation. The two extra edges at the ends of the tested interval have their near endpoints there as well. These arguments do not use a bound of \(4t\) on any later ear. Every old edge in the unexamined tail stays out of that round's rank graph except for the specified test edges.
* The total departure from the root is at most \(4hr+O_h(t)\) for all price queries, by the number of used ears and the short records. A breadth-first-tree test at distance \(O_h(t)\) from a base stays in this range too. Hence all queries satisfy the root neighborhood premise by taking pairwise disjoint closed \(10(h+1)r\)-neighborhoods. For the version with buffers below we keep the original \(201r\) sections, increasing only the allowed neighborhood radius around the central r steps.

For \(h=8\), use the original window scheme of [the protected test](cheap_geodesics.md#4-windows-with-prescribed-geodesic-exteriors), replacing the \(20r\) radius for allowable new sites by \(40r\). The first case from any central start costs at most \(4r\), and all new sites at all later stages use at most \(4hr+O_h(t)\le40r\) steps from the central interval. A later B may still have the entire long initial section, but the tested sites start only at the central steps and then at the first t steps of the most recent ear. An old label visited by a short record or ear lies within the same bound. In particular the first step off the base of any modified path, and the last step back, have their original positions in the central neighborhood. The geodesic has 100r of unchanged buffer on either side of the central r steps. Altered supports of different sections cannot meet, and exterior sites stay untouched. Every price query uses at most \(201r+4hr+\max(r,1000(h+1)kt)\) edges, inside the original cap.

## 4. Paying the depth

Set \(k=\lfloor r^\theta\rfloor,\ 0<\theta<1/4,\ h=8\), with t above. At level j denote the number of nodes by \(b_j\). Use the [centroid count](shared_cheap_tree.md#1-a-capped-count-for-a-tree) for the first-neighbor balls and (1) for the powered records. Exactly as at (3) of that note, now
\[
       b_j t/k^2\ll_h b_{j+1}+b_j k\ln^2(2r)+b_j+z+\tau_r+1,
                                              \qquad 1\le j<h .
\]
Indeed only the powered record bill and the generator threshold have changed. All marks and rank terms are shared across the level by §3. As \(k^3\ln^2(2r)=o(t)\), put \(a=k^2/t=o(1)\). The unchanged geodesic step and the disjointness of the terminal first \(t-1\) sites at depth h give
\[
                 b_0 r\ll z+\tau_r+1+n a^{h-1}/t .
\]
There is no longer a comparison with \(\tau_t\). In fact
\[
              a^{h-1}/t\ll r^{-(1-\theta)-(h-1)(1-3\theta)}
                                  \ll r^{-5/2}.
\]
This pays every \(q\le7/3\). Thus the conclusion (2) of [the polynomial price theorem](cheap_geodesics.md#1-a-family-of-geodesics) holds at these parameters with the stated neighborhood modifications.

Use this in [the seed argument](cheap_seed.md#2-three-kinds-of-alternatives-on-the-same-window) at \(h=8\). The three lists in one section are still separate alternatives, with the same \(O_h(r)\) bound. The increased fixed cap changes the constant in the endpoint loss and the increased neighborhood lies well within the buffers. Every subsequent estimate there holds for
\[
                  \boxed{0<\theta<1/4,\qquad
       T_\theta(n)=n^{(2-\theta)/(q+2-\theta)}
             \ln^{(2q-1)(2-\theta)/(q+2-\theta)}(2n).}
\]
The [amplification](shared_weighted_spheres.md#8-retaining-more-of-the-strict-slope) uses only a fixed positive seed slope and the inequality \((2-\theta)/(q+2-\theta)>1/(q+1)\), so is available at the same threshold with its extra assumptions. With \(q=2\) one may take **any fixed power above \(7/15\)** by absorbing logarithms.

[Finite controls](shared_cheap_check.py) and [receipt](shared_cheap_check.txt) cover 23,338 simple forest paths, 4,092 diagonal paths, 4,470 reversed equal-span pairs and 59,850 comparisons on the sparse tree example. They are separate from the asymptotic branching proof.
