# Cycle packing pays for the parity loss with one spare

30 December 2026 UTC. This replaces the linear degree factor in [the one-spare count](spare_parity_descent.md) by a **single logarithm** of either a packing ratio or a local degree. It uses the [growth of bare layers](star_layers.md) with each stage charged to a separate interval of root lengths. The packing in this note is of genuine vertex-disjoint cycles.

## 1. Statement

Suppose X is finite, simple, dyadic-free, 2-connected and strictly below the one-defect minimum N. Let s,t be distinct terminals with all other sites of degree at least three except for at most one bivalent. Let p denote the maximum simple s,t length, k the number of such lengths in **one prescribed parity**, q a maximum disjoint cycle packing cardinality, and \(\Delta\) the maximum degree in X. Then
\[
              \boxed{\quad p\le C k\log(2+\min\{\Delta,q/p\}).\quad}       \tag{1}
\]
A terminal chain with at least one nonbridge block under the same damage convention also suffices.

At an order-minimal one-defect graph H of circumference c the number \(k_e\) of **different lengths** of simple cycles of either specified parity through **each edge e** satisfies
\[
                  c\le C' k_e\log(2+\min\{\Delta_H,q_H/c\}).       \tag{2}
\]
In particular a cost \(k_e=o(c)\) would require \(q_H\ge c\exp(\Omega(c/k_e))\), up to an absolute factor. The argument requires no hypothesis on the size of the packing. The proof actually gives the required number of separate ordinary nonbare slots away from the descending path, each of which supplies an open cycle. The estimates have unevaluated absolute constants. They leave the large packing case and the finite first minimum open.

## 2. Two counting devices

**Translations.** Consider any real root path containing a full ordinary nonbare slot f, with arbitrary fixed prices elsewhere. If the outside cost is x and the slot maximum b, use the whole interval \([x,x+b]\) as a counting interval, including x. The root menu gives at least \(c_0 b\) lengths of the prescribed parity there, by [ordinary parity](linear_raw_parity.md). Over *all* such choices the union of intervals has size \(O(k)\) by the disjoint selection proof of [Pass 589](https://github.com/EvanDashRust/Conjecture-Killers/blob/40231f2e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-589.md). Each rejected interval meets a selected one of at least its length, so threefold enlargement suffices. We will use this for the outside costs themselves. They need not be root lengths. The same rule holds with just one ordinary child in place of the slot.

**A layer count from either end.** Work at a rigid node with simple 3-connected skeleton R. Let D be one or two designated skeleton vertices. Keep a spanning physical bare subgraph F of R in which all stars are intact except possibly at a bounded number of sites (including D) and at sets \(L_+,L_-\) outside D. The latter sets may overlap or be empty. The bare subgraph is a true dyadic-free graph of order at most N. Let \(a=|L_+|+|L_-|\). Take a simple logical path \(P=x_0\ldots x_m\) in \(R-D\). For \(L_+\) count all simple path lengths in \(R-D\) from \(x_0\) to any of its members, restricted to \([0,m]\). For \(L_-\) use \(x_m\) instead. Include trivial paths and let h be the sum of the two counts. Then
\[
            m\le C_1(1+h)\log(2+a/(m+1)).                         \tag{3}
\]

Here are the modifications to [the layer proof](star_layers.md#2-proof). At radius r keep a starting index i only if \(i,m-i\ge r\) and both intervals \([i,i+r]\) and \([m-i,m-i+r]\) miss their respective forward and reverse lists. This discards at most \(2r+(r+1)h\) sites. Include P, the bounded exceptions and all off-path layers out to t steps from kept starts in \(R-D\), \(t\le r\), with no further visit to P. An off-path approach from a kept start can be preceded by **either** corresponding prefix of P and still gives length at most m. This explains the truncation to \([0,m]\) and rules out hitting either marked set. It does not require that off-P extensions be possible in every direction.

Mark the bounded exceptions, discarded P indices and the last new layer in each induced F subgraph. All other stars remain full, including every edge to D. With \(w_t\) the accumulated vertex count, [embedded loss](embedded_loss.md) gives
\[
        w_t\le C_2(1+2r+(r+1)h+w_t-w_{t-1}),\qquad
        |R|\le C_2(1+a).
\]
For \(m\ge 32 C_2(1+h)\) use \(r=\lfloor m/(16C_2(1+h))\rfloor\). The fixed cost after multiplication is below \(m/2\), and \(w_t\ge m+1\), so each step increases the count by a fixed factor. Taking logarithms gives (3), including bounded sizes by enlarging the constant. For \(D=\{u\}\) and just one nonempty list, the other endpoint cutoff may still be used.

## 3. Choice of descent

Use the decomposition, actual price movements U and disjoint two-mark estimate of [one spare §§2–4](spare_parity_descent.md#2-decomposition-with-the-extra-site). At most one slot can have a child still containing the spare as a low **internal** site. Call such a child damaged. A slot with a nonbridge child is active. Except for the slot of a damaged child and a possible single constant two-edge slot, each slot is ordinary or bare, allowing an extra unit in a chain if the spare is a joint. A chain with only ordinary children and an extra unit still has the same linear parity bound by the independent block argument. At each step the current path is maximizing and we charge its drop in maximum to a chosen child on it. Fixed earlier maximum movements lift every later terminal passage to the root, translating its price by the total prior drop.

The following choices suffice.

1. At a parallel node use the earlier rule, descending to a maximizing-route child if there is one. If the chosen child is ordinary, terminate after this move. Its own maximum is \(O(k)\) by ordinary parity. A maximum using no child here costs at most two.
2. At a rigid node with some active slot f disjoint from the marker e, one can either take a **disjoint-mark** descent or stop with current maximum \(O(k)\). If a maximizing route uses such a slot, choose it. Otherwise, if f has an incompatible active h, then \(e,f,h\) form a three-edge cut, and every terminal passage uses exactly one of f,h. The two shores have distinct contacts because e and f are disjoint. Thus h is disjoint from e as well, contradicting the absence of this choice. In the compatible case the unit on f bounds the ordinary linkage count by \(2k\), using the fixed previous movements. By [disjoint two tracks with one spare](spare_parity_descent.md#3-two-disjoint-marks-with-a-damaged-remainder) the linkage maximum is \(O(k)\), and the physical circumference after removing f is \(O(k)\). This connected remainder has at most five low sites and retains a maximum terminal route. [Linear omission](linear_omission.md) therefore gives the stopping estimate, since any interval translates to the root and has width at most \(2k\). This stopping proof permits other active slots on the maximum.
3. At every remaining rigid node, **all active slots meet a terminal**. If a maximizing route uses a damaged child choose it, with moving slot \(g=uw\) and terminal marker \(e=uv\). If no such choice is possible, use the stopping rule in §5. If the movement U outside that damaged child has a unit pair, also stop at this node by §5. Otherwise proceed with the chosen descent. In this case g has just this child and at most two ordinary leads. All other active slots must meet u. Indeed any remaining slot not incident with u lies on a v,w path in the 2-connected \(R-u\), so its unit pair would give one in U. The spare lies in g, so \(R-u\) is entirely bare.

At the first two kinds of move descend preferentially to a damaged child in the chosen slot if one occurs, stopping at an ordinary child otherwise. The independent sum of all movements with the final body menu gives genuine root prices. At positive depth the final menu has a unit pair by [one spare unit](spare_unit.md), whether or not there was an early stop. Hence
\[
                         \sum_i(|U_i|-1)\le 2k.
\]
The estimate is vacuous at zero depth. As in one spare §4 the costs of the first two kinds of moves with \(|U_i|\ge2\) are \(O(|U_i|-1)\), by the disjoint-mark estimate and ordinary counts of siblings including bridge allowances. A final move to an ordinary child is also paid at \(O(|U_i|)\). When the spare continues, disjoint marks give at least two totals by one spare §3. A parallel move with a single price and the spare continuing is left for the exact-step argument in §6, as is a shared move of kind 3 with a single price. Thus far the charged moves together cost \(O(k)\).

## 4. Variable movements at an arbitrarily high common endpoint

Use the notation in item 3. Here \(|U_i|\ge2\) and U has no unit pair. In \(R-u\) take a longest v,w path P of length m. The outside movement maximum is \(m+\rho\), with \(0\le\rho\le2\) true leads, as the tracks shared at u use a trivial track there. Apply (3) with D equal to \(\{u\}\), \(L_+\) the other ends of all active slots at u **except g**, and \(L_-\) empty. Mark \(u,v,w\) in addition to \(L_+\) in the bare subgraph, since the marker and the selected g have been omitted. Write \(a_i=|L_+|,\ h_i=h,\ m_i=m\).

Let x be the sum of the earlier maximum movements from the original root. For any counted v-to-\(L_+\) length l, reach its endpoint z by that bare path and return directly to u through the corresponding slot zu. This is a simple current terminal passage since it has avoided u until the end. After lifting to the root its outside cost for the slot zu is exactly \(x+l\). Thus **all** these translated lengths over all such steps belong to the one union of §2 of size \(O(k)\). Moreover
\[
                          x+l\in[x,x+m_i].
\]
Those intervals have disjoint interiors, since the next step starts after the drop of \(m_i+\rho\). Their endpoints have multiplicity at most two as each \(m_i\ge1\). Consequently
\[
                       \sum_i(1+h_i)=O(k).                     \tag{4}
\]
The ones are paid by the variation of U. This is the reason to truncate the lists in (3). Charging each such list separately by the unrestricted k could introduce a second factor of k.


## 5. A final rigid node with all active slots at its ends

Let the terminals be u,v. Fix a maximizing route as in item 3. There is at most one active slot at each of its ends, and none inside. The total true price spent in both incident slots is \(O(k)\).

Indeed a used slot with only ordinary children has this bound by fixing everything else and using ordinary parity, with a bounded additive cost for bridges. If a maximizing route uses a damaged child, the stopping rule here requires that its movement has a unit pair. Hence the entire ordinary count of that child is at most \(2k\) by parity correction. Its maximum is \(O(k)\) by [linear ordinary counting](linear_terminal_unbounded.md), with only its terminals and the spare possibly low. For other terms of its slot use the damaged child's unit pair in turn, or count all ordinary siblings by their independent parity estimates as a chain. In the serial list with r nonbridge children the number of bridges is at most \(r+2\). The prices of ordinary siblings can absorb this term up to an additive constant. The asserted charge follows in every case.

Remove u,v in the skeleton. Between their two neighbors on the fixed route there is now a simple logical path P of length m, possibly zero. Its actual cost differs from m by at most one, since a single internal edge can represent the subdivision at the spare. Use \(D=\{u,v\}\) and take \(L_+\) to consist of the bases of the ordinary active slots to v, \(L_-\) those to u. Omit from both lists the possible slot containing the spare, marking both ends of that slot instead. Omit the marker from F and mark u,v. All remaining missing physical incidences are accounted for by the two lists.

Every forward path counted in (3) can use the fixed first incidence from u (its true price denoted by A), traverse the chosen path in \(R-D\), then use the whole ordinary active slot into v. This passage is simple even if the intermediate path is trivial. The outside cost at the root is \(x+A+l+\epsilon\) with \(x\) the prior drop, l the counted logical length and \(\epsilon\in\{0,1\}\) the possible subdivision cost. For a fixed first incidence at most two different l yield one outside cost. Use the opposite direction for the other list. Thus §2 gives \(h=O(k)\) for this single stopping node. Charge it to (3) as one more index i with \(m_i=m,\ a_i=a\), keeping (4) and allowing \(O(k)\) for all the costs outside P.

## 6. Aggregation and exact moves

Let \(B=\sum_i m_i\) over §§4–5, omitting zero terms. Each contribution to \(a_i\) at a nonterminal step consists of an ordinary nonbare slot lying away from the continuing slot. At the stopping node a base listed twice contributes two different slots. Choose an ordinary block of each such slot. A simple dyadic-free ordinary body on n vertices has \(n\ge5\) (on four vertices the two bivalents and the two full sites force a square, and three sites do not suffice). It has at least \((3n-2)/2\) edges. Dropping its two bivalent ports removes at most four edges, leaving more than \(n-3\) edges on \(n-2\) vertices. Thus there is a cycle missing both ports. It lies strictly inside the slot, even with identifications. These cycles are mutually vertex-disjoint across all stages because all later slots lie inside the current continuing child. In particular \(\sum a_i\le q\) and \(a_i\le2\Delta\). For the latter count just the active incidences in the lists. Each takes a real edge at a physical terminal. An artificial marker is never charged.

For \(B>0\), the function \(f(t)=1/\log(2+t)\) is decreasing and convex on \([0,\infty)\). By (3), (4) and Jensen with weights \(m_i/B\),
\[
      C_3k\ \ge\ \sum_i m_i f(a_i/m_i)\
                  \ge\ B f\left(\sum_i a_i/B\right)
                  \ge\ B f(q/B).
\]
Also \(C_3k\ge B f(2\Delta)\). All true prices so far paid, including those of the stopping body, total \(O(k+B)\). There are only \(O(k)\) paid steps.

For precision about the remaining exact steps, the argument in [one spare §§5–6](spare_parity_descent.md#5-exact-shared-terminal-steps-give-more-than-one-site-per-two-units) now applies with \(E=k+B\). Its hypotheses are unchanged. At an unpaid rigid step the spare continues in g, \(R-u\) is bare and all v,w paths have the same length \(l\ge3\). Each internal bivalent has its real unused decoration to u, and removing the continuing slot makes the order test strict. At an unpaid parallel step the spare also continues and the opposing branch has no internal loss. All offers in that proof extend by earlier maximum movements, even across a paid jump or a step with one lead. They impose no conditions on the contents of the final body. The primary image argument yields at least one site per two uncharged units, with a strict surplus at the shared exact steps and the one-lead parallel steps. If \(E=o(p)\), only \(o(p)\) of those surplus units are possible by the image count in the chosen parity. The remaining parallel steps give the same saturation of the opposite parity on every continuing branch and the same forbidden double count by reflection. Thus \(p=O(k+B)\).

If k is already a fixed positive fraction of p this proves (1). Otherwise \(B\ge c_4p\), so the two estimates for B above imply (1) with absolute constants. The argument permits using the actual summed number of ordinary off-route slots in place of q and the maximum terminal degree in the charged skeletons in place of \(\Delta\).

## 7. Chains and edges of a minimum

For a terminal chain with at least two nonbridge blocks fix a unit pair in one of them. This bounds the entire ordinary count of the complementary sum by \(2k\). The linear ordinary count of each of the other blocks, each with at most one extra bivalent, and integer sumset addition pay their summed maxima, since each block has at least two prices. Exchange the role of the first block with another. The bridges number at most the block count plus two. Thus this case even has \(p=O(k)\). With just one nonbridge block apply (1) and pay at most three bridges, using the parity shifted by those bridges.

Now take \(X=H-e\) between the ends of an actual edge e at order N. This chain admits both parities by [the edge comparison](parity_global.md#both-parities-on-every-edge-at-the-comparison-order). Its maximum satisfies \(p\ge c/2-1\) by two disjoint approaches to a longest cycle, or by using the complementary arc when e lies on it. All proper blocks satisfy the strict order test. If X itself is 2-connected of full order, use [the full-order root convention](spare_parity_descent.md#7-every-edge-at-the-minimum). In particular, no direct terminal edge remains in the simple graph, all raw children are strictly smaller, and we pay any initial parallel movement even at zero drop. Disjoint two-track arguments remove an open vertex of an active slot. The exact rigid support comparison also omits the continuing slot interior. Embedded loss, linear ordinary counting and linear omission allow equality. The two-direction layer argument at a terminal stop uses no low-degree condition on the two ends. All the selected open cycles remain present in H. These checks give (2), with the parity reversed by the one restored edge.

The packing conclusion is a lower bound in a hypothetical sparse-parity regime. Using \(|H|/3\) in place of \(q_H\) weakens it. In particular nothing here allows the packing to be replaced by the circumference without an additional argument. The [finite controls](check_packing_parity.py) and [receipt](check_packing_parity.txt) cover two-direction truncation, prefix translations and the aggregation inequalities. They do not verify the prior asymptotic inputs or constitute a formal proof.
