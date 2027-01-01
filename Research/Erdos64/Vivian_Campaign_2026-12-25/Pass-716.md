# Pass 716 — a real missing receiver interval, a large exterior cycle, and its remote fraction

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 715](Pass-715.md) identified a true remote receiver block with dominant terminal price opposite a long, nearly fully interpolating geodesic chain. Here we obtain two independent refinements: an actual long **missing interval of consecutive prices in one receiver block** (not just a large maximum), and a real **long cycle in a bounded family of exterior blocks**. For that receiver cycle, a fixed fraction of its physical vertices must lie outside a suitably chosen near-full-radius ball, or else its genuine inside block-chain passages would supply too much independent signed variation. This makes the remote receiver obstruction much more specific. It does not settle the conjecture.

## 1. Licenses and the exceptional block

Use the genuine one-defect order minimum H of order N, including the defect-free enlarged case, and the near-linear-ball hypotheses and parameters of Passes 714–715. In particular
$$
              m=|B_R(v)|\le K R^{1+\epsilon},
                   \qquad 0<\epsilon<\delta/32,
$$
where \(0<\delta\le1/4\) is the chosen all-scale exponent. The genuine multi-block region Q lies on the original radius-R geodesic, inside \(B_j(v),\, j<3R/4\), and has \(d_Q\ge c_K R^{1-\epsilon}\). Its minimum and maximum terminal prices are \(d_Q,p_Q\). By Pass 715 its available consecutive physical interval \([A_Q,B_Q]\) satisfies
$$
  A_Q-d_Q,\ p_Q-B_Q\le C U_Q,\quad
  U_Q\le C m/R^\delta=o(d_Q),\quad
  p_Q-2d_Q\ge c p_Q-O(1).
$$
In particular its interval width \(W_Q=B_Q-A_Q\ge c p_Q\ge c'R^{1-\epsilon}\) for sufficiently large R. Its true exterior K is another block chain with ends s,t; each choice of one path in every nonbridge block of Q and K, plus all actual interposed bridges, produces a simple physical cycle. The two arms share only the two terminal vertices.

Write d_i,p_i for the actual port-path extrema of every nonbridge constituent block in the two-arm ring. An ordinary block has both ports bivalent and full interiors, so its margin and cardinality as in [Mabel's terminal forest §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/terminal_forest_boxes.md#4-intervals-on-the-clean-chains) are
$$
                 p_i-2d_i\ge1+\nu(p_i+1),\qquad
            |\mathcal A_i|-1\ge \beta p_i,\quad
             \gcd(\mathcal A_i-d_i)=1 .                        \tag{1}
$$
At most one nonbridge block is exceptional because the genuine bivalent defect is internal to it. Both its ports still have degree at least two, with only the one possible additional bivalent inside. An ordinary port with degree≥3 would violate the smaller one-defect comparison as before. No ordinary margin is assumed for the exceptional block. Instead use [Mabel's damaged margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/damaged_margin.md), which covers a 2-connected proper graph with one further bivalent. It gives \(p_e\ge (2+\nu_e)d_e-C\), hence
$$
                         p_e-2d_e\ge c_e p_e-C' .              \tag{2}
$$
If the original defect is a real joint between bridges, or there is no defect, there is no exceptional block. Every constituent is proper below N. The number b of fixed bridge edges around both arms is at most the number of nonbridge blocks plus one: no two consecutive bridges meet at an ordinary vertex in H, and there is at most one genuine bivalent joint. Every true articulation port identification is counted with no extra bridge length. This is the exact real price offset, not the number of abstract blocks.

Let \(P_{\min}=b+\sum d_i\) and \(P_{\max}=b+\sum p_i\) be the real total cycle-extrema for this ring. Then (1)–(2) and the bridge bound give
$$
                       P_{\max}-2P_{\min}\ge cP_{\max}-C.      \tag{3}
$$
Indeed the ordinary +1 terms cover all but a bounded number of bridges, and the sum of maxima of nonbridge blocks is within a fixed factor of \(P_{\max}\). This uses the damaged margin only on the one exceptional block, not a fictitious ordinary unit/gcd theorem there. The known remote exterior detour of Q implies \(P_{\max}\ge cR\).

## 2. A large missing interval in an actual receiver block

Let \(\mathcal L\) be the genuine exterior K terminal spectrum. It is the independent sum of its actual nonbridge block menus and fixed bridge count, with real extrema \(L_{\min},L_{\max}\). Since \(Q\)'s whole interval \([A_Q,B_Q]\) is realized and its endpoint losses are \(O(U_Q)=o(R)\), equation (3) implies
$$
        (L_{\max}+B_Q)-2(L_{\min}+A_Q)
                        \ge cP_{\max}-o(R)>0 .
$$
Thus the hull \([L_{\min}+A_Q,L_{\max}+B_Q]\) contains a dyadic D. But no realized x in \(\mathcal L\) can have \(D\in[x+A_Q,x+B_Q]\), because that would make a genuine simple dyadic cycle of H. In particular D is strictly away from the first and last realized intervals.

Make any monotone finite sequence of exterior choices from all their minimum prices to all their maxima, increasing one particular block price at a time to the **next attained price in that block's ordered menu**, leaving every other block choice fixed. Each step is a genuine physical exterior path, not a continuous interpolation. All shifts of \([A_Q,B_Q]\) by the exterior prices avoid D. Therefore at a crossing step the old exterior price x and new price x' satisfy
$$
                           x+B_Q<D<x'+A_Q .
$$
They differ in precisely one true receiver-block menu, with consecutive available prices y<y' there. Keeping the other actual exterior passage choices fixed at total price f gives
$$
                        x=f+y,\quad x'=f+y',\qquad
                    y<D-f-B_Q\le D-f-A_Q<y'.
$$
Thus
$$
                 \boxed{y'-y\ge W_Q+2,\qquad
                   [D-f-B_Q,D-f-A_Q]\cap\mathcal A_i=\varnothing .}    \tag{4}
$$
This is an actual **missing interval of \(W_Q+1\) consecutive integers inside the terminal price hull of one exterior block**. In particular its price gap is \(\Omega(R^{1-\epsilon})\), not merely a large total path-price maximum or an abstract omitted possible sum. The fixed f is physically realized by simultaneous independent choices in the remaining blocks. This supplies the actuality of the omitted band that was still conditional in Pass 715 §4. The assertion does not depend on a gcd hypothesis for the gap-bearing block, so it also applies if that block is the exceptional interior-defect block.

The missing-band block also reaches near the root-radius boundary. Its maximum price is at least \(W_Q+2\ge cR^{1-\epsilon}\). For any fixed \(\theta\) with \(2\epsilon/\delta<\theta<1\), if its entire physical block were within \(B_{R-R^\theta}(v)\), average a true layer in the final \(O(R^\theta)\)-depth window, retaining a comparison ball of order≤m and low count \(O(1+m/R^\theta)\) containing the whole block. Its longest port path lies in a 2-connected physical subgraph of that ball. The all-scale path bound would give \(p_i\le C m/R^{\theta\delta}=o(R^{1-\epsilon})\), contradiction. Hence this gap-bearing block has a genuine remote vertex. It need not coincide with the dominant-price block of Pass 715, and the gap is a gap in terminal lengths, not in root-distance levels.

## 3. A bounded number of large receiver blocks carries a linear-size cycle

Here is a separate stronger structural price test. Choose a fixed small \(\eta>0\) in terms of the ordinary-margin, linear-omission and interpolation constants. Mark every nonbridge block with \(p_i\ge\eta P_{\max}\) and include the exceptional block if it exists, whether or not it passes the threshold. Let \(\mathcal T\) be this selected set, \(\mathcal U\) the remaining ordinary blocks. Then
$$
                |\mathcal T|\le 1/\eta+1 .
$$
For each selected block X use Mabel's [linear omission theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/linear_omission.md#1-statement), with its actual circumference \(c_X\) and at most three low vertices, to choose an attainable interval with excess
$$
                    E_X\ge c_0p_X-C(c_X+1).
$$
This works for the exceptional block as well; no unit step or ordinary margin is used there in this calculation.

Group the remaining ordinary blocks into their one true independent sumset. Their maximum width is \(U_0\le\eta P_{\max}\); their summed excess cardinalities are at least a fixed multiple of their summed widths. The uneven sumset bound gives an actual consecutive interval whose two extrema miss at most \(O(U_0)\) of the total hull. Its signed excess is at least
$$
       |\mathcal U|+\nu\sum_{i\in\mathcal U}p_i-CU_0.
$$
If that interval would be empty, the total hull width is \(O(U_0)\), and hence the total ordinary maximum price is \(O(U_0)\) by (1); after increasing C the singleton minimum has the same displayed lower bound. For an empty remaining set take price zero.

Combine these selected individual intervals, the one remaining ordinary interval, and all actual fixed bridge edges. Every integer in their sum interval is a physical cycle length by the two-arm block geometry. Its signed excess is at least
$$
 \begin{split}
     E_{\rm ring}
       &\ge c_1\sum_{\rm nonbridge}p_i
              -C_1\sum_{X\in\mathcal T}c_X
              -C_1(|\mathcal T|+1)-C_1 U_0 .
 \end{split}
$$
Here the \(+|\mathcal U|\) margin terms cancel that many fixed bridge edges, since \(b\le|\mathcal U|+|\mathcal T|+1\). Also \(\sum p_i\ge (P_{\max}-1)/2\) as b is bounded by the nonbridge count plus one. Make eta small enough to absorb the trim \(C_1U_0\) in a fixed fraction of \(P_{\max}\). The number of selected blocks is now an absolute constant. As \(P_{\max}\ge cR\to\infty\), their fixed cost is negligible.

Dyadic avoidance requires \(E_{\rm ring}<0\). Consequently
$$
                   \boxed{\sum_{X\in\mathcal T}c_X
                                    \ge c_2 P_{\max}.}         \tag{5}
$$
Since \(|\mathcal T|\) is absolutely bounded, at least one selected block has true circumference at least a fixed positive fraction of the entire maximum cycle price \(P_{\max}\). All Q block prices are \(o(R)\), while \(P_{\max}\ge cR\); for large R none is selected. Its defect is also not in Q. Thus **all** selected blocks are genuine exterior blocks. We conclude that K contains an actual simple cycle C, confined to one physical nonbridge block, with
$$
                            |C|=\ell\ge c_3 P_{\max}\ge c_4 R.  \tag{6}
$$
This cycle-carrying receiver block is among the bounded family of dominant-price blocks or the exceptional block. It need not be the same block as the one from (4). The new result is an actual large *circumference* in the remote receiver, rather than just a large terminal maximum. Its cycle cannot be contained in a sufficiently near-full thin ball by the all-scale theorem applied to that actual physical cycle. Neither its terminal minimum nor its local diameter is inferred from the circumference.

## 4. A linear fraction of this actual receiver cycle lies beyond a near-full collar

Select a fixed \(\theta\) with
$$
                    2\epsilon<\theta,\quad
                     \epsilon<\theta\delta,\quad
                         \theta<1-\epsilon ,
$$
which is possible for our small epsilon (e.g. \(\theta=1/2\)). Put \(w=\lfloor R^\theta\rfloor\). Choose an actual low-edge cut depth \(j'\) in \([R-w,R-\lceil w/2\rceil]\) by averaging true edge counts, so
$$
                    h_H(j')\le C m/w.
$$
Its two incident sphere layers are within B_R. By Pass 714's almost-full-radius activation wall \(U>R-O(R^{2\epsilon})\), we have \(j'<U\) for large R, while \(j'>3R/4\), so Q is contained in \(G'=H[B_{j'}(v)]\) and has **no** actual exterior path between its ends inside G'. Its ordinary blocks remain genuine blocks of G' (an inside simple cycle using edges of both Q and its exterior would need such a path, and any internal bridge becoming nonbridge would likewise need it). The exterior cycle C of (6) avoids all open Q vertices and edges by construction.

Mark the actual boundary of \(G'\), the true root v, the original defect if present, and s,t, the two ends of Q. There are \(O(1+m/w)\) such marks. Because H is 2-connected the genuine block/site tree of the connected ball has no unmarked hanging terminal-free branch, exactly as in Pass 714. Split at marks and branching contacts, pay special blocks and one-block chains, and retain the clean multi-block two-ended physical regions. Marking s,t and the absence of an internal exterior return of Q ensure no retained chain crosses between Q's interior block chain and its exterior; a simple visible crossing would either put a larger block across an absent return or traverse a marked boundary. In particular every chain used through its open part by C is outside Q except for possible shared ends. All these regions have private open interiors with full original H stars, order<N, and real exterior returns.

The cycle C is **not wholly contained** in G'. Otherwise its actual cycle path is in one 2-connected subgraph of the ball, and the all-scale bound there gives at most \(Cm/w^\delta=o(R)\) length, contrary to (6).

Divide C's actual edges into the inside ones with both endpoints of depth≤j', and the remainder, of total length \(F_{\rm out}\). Its maximal inside subpaths have endpoints at true boundary vertices (or consist of a single site) and are vertex-disjoint; their number is at most \(h_H(j')\). A nontrivial visit to a special block has endpoint at an articulation, a marked site, or at an inside subpath endpoint. Such visit count is \(O(1+m/w)\) by the block-tree contact bound and the cut count; all paths are from the one simple C, so distinct contacts cannot be used arbitrarily repeatedly. Trim the visits to disjoint paths in the actual nonbridge blocks and pay bridge/end losses separately. The all-scale theorem in G' of order≤m and at most \(1+Cm/w\) low sites gives the total inside special-block length
$$
                       F_{\rm sp}\le C m/w^\delta=o(R).         \tag{9}
$$
Any remaining chain used by C is traversed completely: C has an outside vertex, and a genuine two-ended chain's full original stars permit no open-site exit except at its two ends. Entering/leaving at the same end would repeat a vertex of the simple cycle. Such a chain cannot be visited twice. Thus C's entire inside length is \(F_{\rm sp}+T\), where T is the sum of its actual terminal path lengths through these complete chain regions.

For every chain Q_i used by C, let p_i be its actual terminal maximum, c_i its circumference and E_i its best signed excess. There are \(O(1+m/w)\) used chains, each proper below N and with at most two low sites (original defect marked). Linear omission gives \(E_i\ge c p_i-C(c_i+1)\). As in Pass 714, choose the actual greatest cycles of these chains, trim their ends so the remaining physical paths are disjoint across open chains, and apply all-scale in G'. It yields
$$
             \sum_i(c_i+1)\le C m/w^\delta=o(R).
$$
Therefore \(\sum E_i\ge c \sum p_i-o(R)\ge cT-o(R)\). In this calculation the paths actually chosen by C provide the lower bound T, not a sum of unrelated maximum prices in overlapping regions.

Now keep all other real edges of C fixed, of total price \(F=F_{\rm out}+F_{\rm sp}\), and independently replace each complete chain passage by its chosen best interval. All replacements are available and compatible, because open chain stars are internal and C uses a chain precisely once. The sum of their intervals translated by F consists of actual simple cycle lengths. Its signed excess is \(\sum E_i-F\); it must be negative to avoid a dyadic. Thus
$$
              F_{\rm out}\ge c T-o(R)
                            \ge c(\ell-F_{\rm out})-o(R),
$$
where (9) was absorbed. Since \(\ell\ge c_4R\), this proves
$$
          \boxed{F_{\rm out}\ge c_5\ell,\qquad
                   |V(C)\setminus B_{j'}(v)|\ge c_6\ell
                                                   \ge c_7R.}  \tag{10}
$$
The vertex inequality follows since every edge not wholly inside G' has at least one outside vertex, and each cycle vertex has only two incident cycle edges. The count is the actual vertices of this **one receiver cycle**, not an interval of abstract cycle prices. In particular its remote exposure is a fixed fraction of its physical length, not merely the existence of a distant vertex.

If the inner portion T is itself at least a fixed fraction of R, the used physical chains have total positive signed reserve \(\Omega(R)\) after their small circumference cost; they are genuine new regions in the receiver, not reapplications of the old menu on Q. Their own exterior returns are supported by the remainder of C. This provides another possible regeneration route. If there is little such inside travel, the remote fraction conclusion is already immediate. It does not assert that these new reserves have an exterior avoiding the earlier receiver block, or that their eventual paid halos lie in a consecutively chosen radial shell.

## 5. An actual outer-layer alternative

The selected j' lies within the last w layers of the original ball. Equation (10) gives the true alternative
$$
 \boxed{\displaystyle
   |V(C)\setminus B_R(v)|\ge cR
       \quad\hbox{or}\quad |B_R(v)\setminus B_{R-w}(v)|\ge cR.}   \tag{11}
$$
Indeed the second term must account for the near-collar part of the outside cycle vertices if few are beyond the original ball. In the latter case at least one of those final w ordinary spheres has size≥\(cR/w\ge c'R^{1-\theta}\). Our parameter choice \(1-\theta>\epsilon\) makes this asymptotically larger than the ball's mean layer size \(m/R=O(R^\epsilon)\). Thus the near-linear ball either has a real dense outer-layer contribution or its receiver cycle itself carries at least linear many vertices further out. This is a **growth-versus-remote-exposure** statement, not a universal lower bound for every sphere, and does not force the second case to be impossible. In particular the whole outer tail can be dense even when the entire ball has the prescribed near-linear order. In the first case the present proof gives a linear volume bill outside, not by itself a quadratic or exponential total.

## 6. Verification and status

[Deterministic controls](check_pass_716.js), [receipt](check_pass_716.txt) test missing-power jumps in exact finite independent sumsets, the algebraic large-block circumference absorption, genuine cycle visits to full-star chains in actual induced graphs, and the outside-edge-to-actual-vertex fraction. Generic graphs and menu sets are arithmetic/geometric fixtures; they need not be globally dyadic-free or be realized by a counterexample, and they do not verify the written ordinary/damaged margin and all-scale estimates. No end-to-end Lean proof.

The new obstruction has three concrete parts: a genuine missing interval of size \(\Omega(R^{1-\epsilon})\) in an actual receiver block, a large true receiver cycle (in a bounded selected family), and a fixed remote fraction of that cycle or a dense near-full radial collar. The gap-bearing block and cycle-bearing block need not be identical. For next work, try to synchronize those properties, or use the new complete receiver chain traversals to regenerate reserve in independently separated outer regions. Numerical radius≥6 and five p5 patterns remain open; no unrestricted ceiling or solution is claimed.
