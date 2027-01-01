# Pass 728 — served receivers cannot freely reconnect

1 January 2027 UTC. **Erdős #64 remains OPEN.** We turn the true four-edge alternate P2/P3 services into a more general outward obligation: eligible receivers cannot freely reconnect to each other or to other isolated-service sites. This is a new physical interface restriction, not just another isolated-site count. The joint certificate produces both an arbitrary-degree bound and a stronger low-excess bound:
$$
\boxed{\begin{split}
 e_H(U)&\ge {235\over179}|U|-79|\partial U|,\\
 e_H(U)&\ge {29\over22}|U|-\tfrac{23}{66}(X-y)-98|\partial U|.
\end{split}}
$$
Thus the unconditional density-boundary coefficient reaches approximately 1.312849, and for an induced maximum-degree-three region the second coefficient is \(29/22\approx1.318182\). The latter quantifies exactly the additional price of internal high degree above three; it does not assume a maximum ambient degree. Neither inequality alone proves growth for arbitrarily dense radial balls.

## 1. Genuine notation and retained hypotheses

Let H be a true order minimum in the full or one-defect class, edge-minimized secondarily. U is any nonempty proper induced actual vertex set, u=|U|, B its external vertex boundary, b=|B|≥1. Retain the notation and actual degree/service constructions of [Pass 727](Pass-727.md): a=t0 isolated T count, y=|Y| high internal-degree order, p=|P| paired-served high order, m=m3 residual P3 site count, \(X=\sum_Y(d_U-2)\), \(s=\sum_P(d_U-3)\), and \(\eta=2e(P_0)\).

Let G0,Z0,I,J denote ordinary good isolated-service recipients, inactive among them, mixed inactive whose active mate has a cubic P-neighbor, and direct-mate triangle subset of I, respectively, with orders g,z,i,j. Define \(N=Y'\setminus G_0,\ W=W_2\cap N,\ R=N\setminus W,\ Y'=Y\setminus P\), where W2 is the eligible residual P2/P3 receiver set, of order \(w_2\), and \(w=|W|\). Thus \(|R|=y-p-g-w\). Let \(k=|\{r\in R:d_P(r)>0\}|\). Write \(c=e(P,Y'), c_R=e(P,R), f_W=e(I,W), f_R=e(I,R)\). Actual degree excesses are \(E_G,E_I,E_J,E_R,E_W\), with
$$
             E_G+E_R+E_W=X-y-s=:E',\quad E_G\ge E_I\ge E_J.
$$
Every edge of H has a cubic-or-lower endpoint in H. Actual ordinary paired starts have length-two and length-three services to B, and every eligible P2/P3 endpoint additionally has a true length-four alternate service (Pass 725 §4). All paths and labels in the argument are actual; no arbitrary quotient paths are admitted. We retain \(e_H(U)=u+(X-D)/2,\ D\le6b\).

One additional count will keep the matching budget precise. Let F be the number of good isolated T sites with both recipients active, let \(I^*\) be **all** mixed inactive recipients irrespective of whether their active mate has a cubic P-neighbor, with order \(i^*\), and let \(s_A\) be the actual excess on the endpoints of the maximal both-active P matching of Pass 727 §2. A mixed high-only site corresponds to one recipient in \(I^*\setminus I\); their number is exactly \(i^*-i\). We use the already proved joint matching count from Pass 727:
$$
\begin{split}
 i^*-g+z+2F&\ge-28b,\\
 s_A-F&\ge-6b,\\
 3s+i-i^*-F-2s_A&\ge-8b.
\end{split}                                                       \tag{1}
$$
The first line simply counts active good endpoints after removing at most one good active recipient per bad isolated T site and the two active recipients per both-active site. No outward service theorem for the enlarged \(I^*\) is needed.

## 2. A true length-eight route for neighboring eligible receivers

For each \(w\in W_2\) choose one actual eligible P endpoint \(a(w)\). These chosen endpoints are distinct, since each eligible endpoint has precisely one high receiver outside its residual P component and its mandatory paired T site.

Take an actual edge \(w w'\) inside W2, with chosen starts a and c. If a,c are not service mates, use the path \(a,w,w',c\) of length three, a's genuine length-three service, and c's own length-two service. This is a real path of total length eight with disjoint paired-T supports.

If a,c are mates, choose d as the actual residual path neighbor of a. It is distinct from c: two adjacent mated starts would make a square with their actual three-edge T-pair connection. The path \(d,a,w,w',c\) is simple and has length four. Use d's and c's own length-two paired services (different own T sites), arriving at a genuine length-eight route. This does not require d to be eligible. It handles both a residual P2 and a P3 whose eligible ends share the same ordinary T pair.

Choose a maximal matching of M actual W2-W2 edges, one such candidate per matched edge. The receivers across candidates are distinct. Each residual P0 component has at most two eligible endpoints, and all starts are chosen at most once. A mate repair uses the residual neighbor inside a start's own component. Thus a candidate's at most two P components cause at most two other candidate conflicts. Each service start can occur at most twice (once as an eligible selected endpoint and once more as a P2 partner, or in a P3 repair). A P3 middle cannot be the repair partner in two different mate repairs using the same two ends: those ends would have to occur in the single matched edge between their corresponding receivers. So each actual paired T component is used by at most four candidates. Two service pairs cause at most six additional conflicts. No Y' receiver is an interior P or T site. The candidate conflict graph has degree at most eight. An independent ninth of the routes projects power eight onto B; hence \(M\le18b\).

Every W2 receiver has a mandatory actual P edge, so its W2 degree is at most two plus its true excess. The maximal matching covers all W2-W2 edges by its 2M endpoints. Subtract the M matched edges counted twice. This proves
$$
                       \boxed{e_H(W_2)\le54b+E_{W_2}.}         \tag{2}
$$
Thus a large bank of eligible receivers cannot simply connect into a second dense receiver network, even when some original degrees are high.

## 3. Other isolated-service receivers are also not free destinations

Consider the actual bipartite edges from W2 to \(G_0\setminus W_2\). At a W2 receiver use its chosen eligible P endpoint's length-four alternate service, with the edge to that endpoint, giving a length-five service from the W2 receiver. At a G0 receiver use its ordinary isolated length-two service. Joining them by the actual edge gives \(5+1+2=8\).

Choose a maximal matching of these receiver edges. All receiver endpoints are distinct, and every G0 anchor has at most two of those recipients. Thus at most one other candidate conflicts at its isolated T anchor. The P0 component of the eligible W2 endpoint contributes at most one other conflict (two eligible ends per component), and the paired T service component contributes at most one (the endpoint-to-alternate-service-start map is injective). The support types are disjoint: the G0 service travels through an isolated T site, and the alternate P service only uses the residual P component and ordinary paired T sites. Conflict degree≤3, so M≤8b for this matching.

Both matched receiver types already have one mandatory edge (W2 into P and G0 to its isolated T). Their total incidence budgets at the matched endpoints are at most \(4M+E_{W_2}+E_{G_0\setminus W_2}\). Subtract M duplicate matched edges, and use
$$
 E_{W_2}+E_{G_0\setminus W_2}=E_W+E_G.
$$
We obtain
$$
                   \boxed{e(W_2,G_0\setminus W_2)\le24b+E_W+E_G.} \tag{3}
$$
In conjunction with (2), this prohibits almost all low-excess contacts of an eligible receiver with either another eligible receiver or an ordinary isolated-service site.

## 4. The actual receiver-edge demand on R

There are three budgets to deduct simultaneously from the true degree sum of W2.

First, from Pass 724 §2's cubic-neighbor collision bank, the P incidence at W2 is at most \(w_2+68b+E_{W_2}+3s\). The last quantity pays high P incidences anywhere. But \(i^*-i\) distinct mixed high-only active recipients each require a high P adjacency, and none of those recipients can lie in W2: by definition every W2 receiver has an eligible cubic P-neighbor. Those genuine high P adjacencies are disjoint from the W2 incidence bill. Hence
$$
                e(P,W_2)\le w_2+68b+E_{W_2}+3s-(i^*-i).        \tag{4}
$$
This is the same shared-budget principle introduced in Pass 727, now across *different* receiver classes.

Second, the actual W2-to-non-Y incidences number at most \(w_2-w+62b\). To see this, count unique ordinary isolated-service contacts at W2∩G0 (exactly w2−w such receivers); the total repeated ordinary small-T incidence cost is at most 24b from Pass 719. A unique ordinary paired small-T service with both T sites ordinary would put its high receiver in P, whereas W2 is disjoint from P. The possible skipped-defect pair costs at most two further incidences. All actual L, long-T and skipped-defect incidences cost at most 35b by the earlier true degree sums. A rounded 62b suffices. This does not count G0 recipients as extra T sites.

Third, use (2) and (3) on the remaining edges within Y'. The true degree sum of W2 is \(3w_2+E_{W_2}\). Subtract (4), its non-Y incidences, twice (2), and (3), all on disjoint classes of actual edges. Every remaining incidence must lead to \(R=Y'\setminus(G_0\cup W_2)\). Therefore
$$
 e(W_2,R)\ge w_2+w-3s+(i^*-i)-262b-2E_{W_2}-E_W-E_G .
$$
Since I has no P adjacency, I and W2 are disjoint. Thus \(E_{W_2}\le E_G+E_W-E_I\). The resulting true lower bound on receiver demand is
$$
           \boxed{e(W_2,R)\ge w_2+w-3s+(i^*-i)
                           -262b-3E_W-3E_G+2E_I.}             \tag{5}
$$

All edges from W2 to R are disjoint from the already counted actual P-to-R and I-to-R edges. The R degree sum therefore gives \(e(W_2,R)+c_R+f_R\le3|R|+E_R\). Inserting (5), with \(|R|=y-p-g-w\), proves the main new joint incidence inequality
$$
\boxed{3y-3p-3g-4w-w_2+3s+i-i^*+3E_G-2E_I+E_R+3E_W-c_R-f_R
                                                           \ge-262b.} \tag{Q}
$$
This simultaneously charges both occupied receivers and the actual high-only side of the paired adjacency budget. It does not presume that W2 receives only one P edge, that its high vertices are absent, or that the extra recipient contacts are privately selectable without matching.

## 5. One additional triangle-specific bound

Pass 727 (6) showed \(e(J,W)\le10b+E_J+2E_W\). Each vertex of \(I\setminus J\) has one mandatory isolated T edge; its actual incidence budget beyond that edge is at most two plus its degree excess. Thus
$$
             e(I\setminus J,W)\le2(i-j)+E_I-E_J .
$$
Adding yields the useful complementary constraint
$$
                         2i-2j+E_I+2E_W-f_W\ge-10b.           \tag{6}
$$
This simply retains the remaining true excess on the nontriangle subset instead of replacing it by the cruder six-per-high-site estimate. The old [Pass 727](Pass-727.md) high-site projection remains valid as a separate bound.

## 6. Exact joint certificates and an excess-sensitive radial regime

Use the following incidence ledger. All rows other than the explicitly new (1), (6), (Q) follow from Passes 725–727, with the actual variables retained: the total excess identity, nested excess inclusions, paired population and good isolated count, inactive lower bound, residual edge count, P cross lower bound, W2 and W3 census, restriction of paired receiver occupancy to \(G_0\cup W\), R's paired degree budget, triangle occupancy from Pass 726 §5 before collapsing the individual excesses, I-to-W routing, the actual R degree, I incidence, and the two joint active-site counts of Pass 727. In particular the triangle occupancy inequality in row 13 is exactly the pre-collapse bound
$$
 j\le |R|-k+137b+2s+2E_G+2E_I+2E_J+2E_R+E_W,
$$
obtained by subtracting the actual P-occupied R sites from the triangle exit capacity. No new assumption on degree or radius enters the ledger.

The certificate table contains two columns of nonnegative integer multipliers. A zero means omit that row. The first is the arbitrary-degree bound; the second is an excess-sensitive bound. We do not introduce \(y-X\ge0\) as an inequality in the second certificate; the resulting actual excess term is retained.

| Left side (at least the right side) | RHS | General | Excess-sensitive |
|---|---:|---:|---:|
| \(X-y-s-E_G-E_R-E_W\) | 0 | 4824 | 279 |
| \(E_G-E_I\) | 0 | 528 | 66 |
| \(E_I-E_J\) | 0 | 72 | 36 |
| \(p+y+a\) | \(u-47b\) | 4032 | 126 |
| \(g-2a\) | \(-29b\) | 1620 | 63 |
| \(z-a+s\) | \(-34b\) | 594 | 0 |
| \(3\eta-4m\) | 0 | 70 | 0 |
| \(c-2p-s+\eta\) | \(-339b\) | 810 | 27 |
| \(3w_2-3\eta+2m+3X-3y\) | \(-375b\) | 340 | 9 |
| \(3w-2m+3X-3y+6E_G\) | \(-351b\) | 200 | 10 |
| \(c_R-c+2g-2z-w_2+2w+E_G+E_R+E_W+3s\) | \(-82b\) | 810 | 27 |
| \(2k+E_R+3s-c_R\) | \(-14b\) | 18 | 9 |
| \(y-p-g-w-k-j+2s+2E_G+2E_I+2E_J+2E_R+E_W\) | \(-137b\) | 36 | 18 |
| \(2E_I+E_W-f_W\) | \(-24b\) | 213 | 15 |
| \(3y-3p-3g-3w+E_R-c_R-f_R\) | 0 | 582 | 0 |
| \(j+2E_G+f_R+f_W-2i\) | \(-91b\) | 792 | 18 |
| \(i-g-a+2z+3s\) | \(-76b\) | 198 | 0 |
| \(2w+E_W-f_W\) | 0 | 201 | 3 |
| \(2i-2j+E_I+2E_W-f_W\) | \(-10b\) | 378 | 0 |
| \(i^*-g+z+2F\) | \(-28b\) | 630 | 54 |
| \(s_A-F\) | \(-6b\) | 840 | 72 |
| \(3s+i-i^*-F-2s_A\) | \(-8b\) | 420 | 36 |
| \(3y-3p-3g-4w-w_2+3s+i-i^*+3E_G-2E_I+E_R+3E_W-c_R-f_R\) | \(-262b\) | 210 | 18 |
| \(z-i\) | 0 | 0 | 9 |
| \(g-z-i\) | 0 | 0 | 9 |

The last two rows are simply the actual inclusions \(I\subseteq Z_0\) and the distinct active mates of I. Adding the general column gives
$$
                   6444X-3132E_R-2178E_W\ge4032u-977646b .
$$
The actual excess terms are nonnegative quantities, so \(X\ge4032u/6444-(977646/6444)b\). The precise degree identity yields
$$
                             e_H(U)\ge {235\over179}u-79b.
$$
For the second column the exact sum (with no fictitious maximum-degree hypothesis) is
$$
               198X+138(X-y)-2m-18w_2-189E_R-162E_W
                                      \ge126u-37539b .
$$
Discard the nonpositive terms to find \(X\ge(7/11)u-(23/33)(X-y)-(37539/198)b\), hence
$$
                         e_H(U)\ge {29\over22}u
                                                -\frac{23}{66}(X-y)-98b .
$$
The second inequality applies to arbitrary U; when H[U] has maximum degree at most three, \(X=y\) exactly. Even without that property, it controls the additional price paid by internal excess degree.

For any actual proper ball, if its internal density is at most the appropriate coefficient minus a fixed positive margin, the relevant inequality gives a fixed relative neighborhood increment. For example, in an induced cubic-or-lower ball of internal density 1.31, the second bound gives \(|N_H[U]|\ge(1+(29/22-1.31)/98)u\). This is still conditional on that density; it does not prove a general all-radius growth theorem.

The new restriction is not just a numerical adjustment: all the eligible P2/P3 receivers have to find new, genuinely unoccupied routes rather than reconnect into each other or into the ordinary isolated-service bank. The occupancy term in (Q) forces these demands to compete with previously identified inactive and paired incidences at the very same receiver sites. A promising next structural target is the isolated P1 mate pairs with a common receiver (a physical pentagon), which have alternate four-edge services and may extend this receiver obstruction to another class.

[Deterministic controls](check_pass_728.js), [receipt](check_pass_728.txt) test the actual mate-repaired eight-edge geometry, the W2-to-isolated-service routes, and both exact integer certificates. These are synthetic structural and coefficient checks, not a census or a machine-checked Lean proof. The given numerical radius floor (at least six), five p5 configurations and unrestricted vertex/circumference ceiling remain open.
