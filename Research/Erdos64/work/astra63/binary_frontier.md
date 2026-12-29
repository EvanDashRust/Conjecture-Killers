# A bounded-ratio obstruction for binary splits, with arbitrarily many powers

29 December 2026 UTC. This extends [binary poles](binary_poles.md) without a two-power assumption. We keep its physical four-piece split. The branches need not have equal costs, and the children and leaves may have arbitrarily large order.

**Theorem.** Fix \(R\ge1\). Let a full pole of the binary-poles model have terminal minimum d and maximum p with \(p\le Rd\). In a full binary tree of the specified splits, let H bound the maximum added length of any one move to a child. If the tree has full depth h then
\[
                         h\le C_R H\log_2(2H).                  \tag{1}
\]
Thus a complete tree of height h at bounded ratio must encounter an added cost \(\Omega_R(h/\log(2h))\). H measures the **whole** added price of the two flanks and the two attachments. A weaker \(O_R(H^2)\) proof below needs no one-spare margin or signed-set estimate.

Here a full pole is connected, finite, simple and dyadic-free with two bivalent terminals and every other vertex of degree at least three, of order strictly below the [one-defect minimum](terminal_comparison.md#exact-reduction). A split partitions its vertices into connected left and right pieces containing the respective terminals and two child full poles. Four actual edges join the pieces, one from each child terminal to its corresponding side, and there are no other edges between pieces. Contacts on one side can coincide with one another or with the terminal there.

## 1. Available moves

Write \(P_v\) for the set of all terminal lengths at node v. On a tree edge e write \(M_e\) for the two joining edges plus one path on each side between its terminal and the corresponding contact, allowing a trivial path. These are sets of integers, and sums of sets mean all sums. We have
\[
            P_v=(M_{vx}+P_x)\cup(M_{vy}+P_y),
               \qquad M_e\subseteq[2,H],
\]
where x and y are the children. Indeed a simple route traverses exactly one child. Every choice at different levels along one descent is independent.

At each split fix a closing cost \(c\in[4,2H]\) so that **all** sums \(P_x+P_y+c\) are physical cycle lengths. Use the four joining edges and fixed shortest paths between the contacts on each side. Their lengths are bounded by going via the two side terminals in the comparison of distances. These two paths may be trivial and are disjoint from one another and the child interiors. We never require the two ordinary parent-to-child movements to use disjoint paths in a shared side.

Call a split plain if its two side pieces are singletons. Then both moves cost exactly two and \(c=4\). At each other split at least one move offers a unit change, as in [the side calculation](binary_poles.md#what-the-small-pieces-allow). Call such a move variable. For use in (1) put \(m_e=\min M_e\), \(w_e=\max M_e-m_e\). We need
\[
  m_e\le15 w_e \quad\text{on variable moves},\qquad
  \sum M_e \text{ loses at most }E(H)=2^{38}H(1+\lceil\log_2(H+1)\rceil)
                                                                  \tag{2}
\]
at each end of its hull in containing a full interval. The sum here is over any chosen list of variable moves along one descent. Empty trimmed intervals are allowed.

For the first bound, on a nonsingleton side, the passage to a distinct contact is between vertices of degree at least two with at most one further bivalent, after stripping at most one end edge. This is exactly the degree calculation of binary poles, applied at the specified contact. A coincidence of terminal and selected contact costs zero. In the stripped connected graph, restrict to the block chain of the two ends. Every hanging part must contain the spare, since restoring the joint and pruning a possible leaf otherwise contradicts the one-defect comparison. Thus at most one internal site of the chain has degree below three, either that spare or a joint of a discarded part.

If there are k nonbridge blocks then there are at most \(k+2\) bridges, since consecutive bridges need an internal low site. At most one nonbridge block needs the [one-spare bound](spare_detour.md) of zero for maximum minus twice minimum. The others give at least three by [the ordinary additive bound](full_third.md). The chain therefore has maximum minus twice minimum at least \(3(k-1)-(k+2)\ge-5\). Restoring one lead gives at least \(-6\). Summing the two sides with the joining edges gives \(w_e-m_e\ge-14\), which implies the first bound in (2).

For the second assertion apply [the explicit sum calculation](route_trim.md#an-explicit-interval-loss) to the translated move menus. Its only numerical inputs on a translated term are positive width at most H, a unit difference and width at most \(2^{20}(1+\lceil\log_2(H+1)\rceil)(|3M_e-M_e|-1)\). For the latter, the [signed count](linear_signed_count.md) applies on each connected side with at most three low sites, at the selected terminal and contact. Add the bounds on the two sides using elementary sumset growth on the signed sets. Each nontrivial term loses at most 16 additively, and \(|3M_e-M_e|-1\ge1\), so the stated constant suffices. Trivial side passages cause no problem. The estimate for a sum follows with the same E.

## 2. A bound on plain subtrees

We first suppose that each node v has a designated dyadic \(D(v)\in P_v\) in a palette of size at most s. We use chosen colors, without restricting what other prices may be available. Later we only need this on an initial portion of the tree.

Set \(B_0=0,\ B_i=4^i(4B_{i-1}+16)\). A full tree made of plain splits cannot have depth \(B_s\). More generally it suffices that only the nodes at **even depths** including both the top and the frontier are colored, with at most s colors on those levels.

Prove this by induction. Zero colors cannot cover the root. For \(i\ge1\) take the terminal level at depth \(B_i\). For every node record the nonempty set of colors at this level below it. Starting at the root descend to any descendant with a strictly smaller set and at least one quarter of the current remaining depth, if possible. There are fewer than i such descents. At the stopping vertex v the remaining depth h is at least \(4B_{i-1}+16\), and every descendant in the first \(3h/4\) levels has the same terminal-level color set S.

Take any even-depth node u in the first \(h/4\) levels below v. Write \(2t\) for its distance down to the terminal level. Follow the chosen \(D(u)\) passage down t steps to w. Its residual price there is \(D(u)-2t\) and it takes one specific branch at w. The opposite child lies at depth at most \(5h/8+1\) below v. If \(D(u)\in S\), there is a terminal-level descendant of that child with this same color. Its passage gives \(D(u)+2t\) in the opposite branch at w. On these plain sides the sum \(2D(u)\) is a genuine dyadic cycle, impossible.

Thus **every** even-depth node in this top portion avoids S. Start at v, dropping one level if necessary to have even initial depth. A full tree of depth \(B_{i-1}\) has at most \(i-1\) colors on its even levels. This contradicts induction. This argument does not require an entire level to share a color in advance.

## 3. Reference heights and adjustable sums

Write \(B=B_s\). In the portion where colors are available, from every vertex with B complete levels remaining one can reach a nonplain split along fewer than B plain moves, then take a variable move. Choose a nearest nonplain split for this purpose. The statement concerns a selectable descent, not every path in the tree.

We now give positive reference lengths to the edges of the tree and specify which variable moves are allowed to vary in the later price correction. The purpose of the following bookkeeping is to compare actual passage length against reference height even if the chosen unit step lies very far above the minimum.

Assign a credit \(b\in[0,H]\) to each vertex, starting at zero. For an edge e from a vertex of credit b, use
\[
   z_e=\begin{cases}
   w_e& \text{if e is variable and }b\ge w_e,\\
   0&\text{otherwise}.
   \end{cases}
\]
Where \(z_e>0\) use the whole menu in corrections, otherwise use the minimum. The reference length and new credit are
\[
          \lambda_e=m_e+\tfrac12 z_e,\qquad b'=\min(H,b+m_e-z_e).
\]
Each reference length lies in \([2,H]\). Write \(D_v^*\) for the reference height from the root. On **any** segment from u to w, summing credit changes gives \(\sum z_e\le H+\sum m_e\). In particular for the actual added distance A of any prescribed passage there,
\[
                        D_w^*-D_u^*\le2A+H .                  \tag{3}
\]

For a descending segment made by the nearest-nonplain rule, with possibly a final partial run of at most B plain steps, put \(Z=\sum z_e\). Then
\[
                  \sum\lambda_e\le (17+2B)Z+H+2B.             \tag{4}
\]
Indeed a variable move not chosen for correction has \(b<w_e\), so \(b+m_e\le H\) and there is no overflow in the formula for \(b'\). A chosen variable move overflows by at most \(m_e\le15z_e\). If a plain move overflows, the credit stays full to the next variable move, which is then chosen. Thus plain overflows charge at most \(2B\) to each chosen variable move and at most \(2B\) at the end. Summing the credit identity gives (4).

Put
\[
             D_0=(20+2B)(2E(H)+20H)+(B+3)H+2B .
\]
For an absolute reference target T reached by all descending rays under consideration, take the frontier of first vertices with \(D_z^*\ge T\). Keep only those z with
\[
             \sum z_e\ge 2E(H)+20H
\]
over edges from the first vertex at height at least \(T-D_0\) through z.

Every vertex x with \(D_x^*\le T-D_0\) has a kept frontier descendant. Descend arbitrarily to the latter cutoff, overshooting by at most H. Now repeatedly find a variable move by the preceding rule until the height reaches \(T-BH\), and finish arbitrarily. At each search there are B complete levels through height T, since no edge exceeds H. The reference length of the selected portion is at least \(D_0-(B+1)H\), so (4) suffices. Furthermore, **for every such x and every kept frontier vertex z below x**, the sum of actual moves from x to z can equal every integer within \(5H\) of \(D_z^*-D_x^*\). The corrected sum has that reference midpoint and half-width at least \(E(H)+10H\). All terms fixed to minima remain unchanged and (2) gives the assertion on the remaining ones.

## 4. Removing colors at a weighted frontier

Use \(F_0=0\) and, with \(B,D_0\) fixed at their values for the original s colors, set
\[
             F_i=8^i(16F_{i-1}+16D_0+64H),\qquad 1\le i\le s .
\]
A whole subtree with all descending paths reaching reference height \(F_i\) above its top and having at most i designated colors through that height, including the crossing vertices, is impossible. The case \(i=0\) is immediate.

Let T be the reference height of its top plus \(F_i\). Use the kept frontier above. Record at each candidate vertex the colors of its kept frontier descendants. Descend whenever possible to a descendant with a strictly smaller set, retaining at least one eighth of the remaining reference distance to T. The lower bound on \(F_i\) ensures at every step that those candidate sets are nonempty. At most \(i-1\) such reductions occur. At the stopping vertex v write \(R'=T-D_v^*\). Every descendant with reference distance at least \(R'/8\) still to go has the same nonempty set S, and \(R'/8\ge D_0\).

Take u at reference distance at most \(R'/4\) below v. Follow its actual price \(P=D(u)\) downward until the first w where
\[
                   D_w^*+A\ge T,
\]
with A the sum of the actual added prices from u to w. The overshoot is at most \(2H\).
 By (3),
\[
                T-D_w^*\ge (T-D_u^*-5H)/3\ge R'/4-2H.
\]
Hence w still splits and both children have at least \(R'/8\) to go.

The prescribed route at w uses a move of some cost a on one child, leaving the child price \(P-A-a\). Let x be the opposite child. If \(P\in S\), choose a kept frontier vertex z below x of price P. Fix the closure cost c at w as in Section 1. We want an actual sum of moves from x to z equal to \(A+a-c\). We have
\[
 (A+a-c)-(D_z^*-D_x^*)=
      (D_w^*+A-T)+a+(D_x^*-D_w^*)-c-(D_z^*-T).
\]
This has absolute value at most \(4H\), since \(a,D_x^*-D_w^*\le H\), \(c\le2H\), and z overshoots T by less than H. The preceding price correction therefore gives exactly this sum. The two child paths close at w to
\[
                      (P-A-a)+(P+A+a-c)+c=2P .
\]
They are disjoint outside the two side connectors, which here are the **fixed paths between contacts** priced in c. The originally selected terminal paths of the side pieces at w are no longer needed.

This contradiction removes all of S from the top quarter below v. Starting at v, the whole tree through reference height \(F_{i-1}\) above v, including first crossing vertices, lies in that quarter by the recurrence. It therefore has at most \(i-1\) colors, proving induction. In applying (4) after changing the target, the original credits and the uniform bound B on plain subtrees remain valid.

## 5. The ratio consequence

Take \(s=1+\lfloor\log_2(4R)\rfloor\). Suppose a tree can split fully for \(h\ge R F_s\) levels. The maximum p is at least \(2h\) and \(d\ge2F_s\). All rays reach reference height \(F_s\). At any node through this height including the crossing vertices, using minima on its ancestor moves gives its terminal minimum at least
\[
                         d-F_s-H\ge d/4>2 .
\]
Its maximum is at most p.

Identify the two poles there. The merger is simple since the distance exceeds two, all degrees are full and the comparison has order below N. A forced dyadic gives a genuine power passage in this node. All such powers lie in \([d/4,p]\), giving at most s choices, so Section 4 excludes the tree. Since \(F_s=O_R(H\log(2H))\), this proves (1).

## 6. Elementary cost variant

The color bound does not require (2) if a weaker dependence on H is acceptable. At every variable move fix a consecutive pair of prices. For the credit update use \(z_e=H\) when \(b=H\) and the move is variable, zero otherwise. Use the midpoint of the pair as reference length when selected, the minimum otherwise. Since the reference excess above the minimum is at most H on a selected move, summing the credits still proves (3).

After one selection, within reference length at most \(2H\) the credit returns to H unless the descent has ended. Indeed, until the credit is full all subsequent moves are fixed to their minima. From full credit a further selection takes at most BH reference length by the same rule. Taking
\[
                           D_0=32(B+3)H^2
\]
therefore supplies at least \(10H\) selected pairs inside the frontier portion, permitting all integer corrections within \(5H\) of the midpoint. The same color proof gives \(h=O_R(H^2)\). This form works even for abstract positive integer move menus in \([2,H]\) if the passage decomposition, physical closure exclusions, plain-split condition and one variable move at each nonplain split are supplied. The order test is only used separately to obtain the dyadic colors and the physical variation hypothesis.

These are depth bounds on **complete** levels. They are independent of the menus of the two large children except for the stated comparisons. They still leave open long branches with unbalanced continuation, or with large side costs before the first full levels are built. They give no bound solely in terms of the terminal ratio on the order or distance of an arbitrary pole.
