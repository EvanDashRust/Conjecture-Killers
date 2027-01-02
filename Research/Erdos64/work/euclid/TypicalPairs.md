# Almost every pair has an interval longer than two squared binary logarithms

2 January 2027 UTC. Conditional price theorem on the **same graphs** as the leading-constant result. The argument localizes the binary pressure at arbitrary targets before choosing any pair of targets. The arms can be used at **either** entry. This makes it possible to join them after the two regions are chosen.

## 1. A bound on vertices with no such arm

Take a finite simple dyadic-free X of order \(n\le 2N\), any nonempty set S of s sites covering the low sites, and an upper bound \(L\ge3\) on all simple path lengths in \(X-S\). Assume the full uniform hypotheses of [TwoBranchLength](TwoBranchLength.md), including those of OrdinaryVolume. Fix \(0<\alpha<1\) and take an integer D with \(\alpha L\le D\le L\), increasing L to infinity. Here D is a width and need not be a power.

There exist a fixed \(\nu=\nu_\alpha>0\) and a function \(\rho(L)\to0\), uniform on the stated inputs, with the following conclusion. With at most
\[
                         \boxed{\quad s\,2^{(1-\nu)\sqrt D}\quad}      \tag{1}
\]
exceptions, each \(x\in X-S\) has one strict ordinary body \(U_x\subseteq X-S\), containing x, retaining every open X incidence and of terminal maximum through \(\rho(L)L\). For **each** of its two ports a there is an integer interval
\[
              [b_a,b_a+D]\subseteq\mathcal L_{U_x}(a,x),
                        \qquad b_a\le \rho(L)L,                 \tag{2}
\]
with all its paths supported on a common set of at most \(10L\) sites for that port. The two ports have separate choices. In fact the same starting cost is possible by trimming both intervals, with a change of \(\rho\) tending to zero. Sites satisfying (2) are internal to the body, since the through maximum is smaller than D for large L.

For a chosen root in each component of \(X-S\), all but the number in (1), up to the cost of including the roots in S, can thus be reached over an interval of width D. The start cost of the access to \(U_x\) must be added. We give this variant precisely in §5. The main use of (1) is the simultaneous assertion at both ports.

## 2. Select targets by their actual sites

For any set \(T\subseteq X-S\), write
\[
          F_T=\max\big(\{2\}\cup\{|V(Y)\cap T|:Y
                     \text{ eligible for OrdinaryVolume}\}\big).
\]
The proof of [OrdinaryVolume §§4–5](OrdinaryVolume.md#4-physical-volume-at-one-strict-light-side) gives
\[
                       |T|\le sF_T\exp(o(\sqrt L)).             \tag{3}
\]
Indeed keep **all** its logical counts and charges for sites at the cuts. Only when paying an actual unmarked block order on a two-contact chain, count its T sites instead of all its sites. Its two ports may be counted repeatedly, at most twice per term, paid by the same bound. The attachment-site charge before the zero stops is unchanged. No target needs its own edge to S.

The proof has two stages. The construction in §§3–4 applies to every eligible Y wholly off S, without specifying the failed targets. It gives one function \(\rho(L)\downarrow0\) depending only on \(\alpha\) and the written inputs. Use that function now to define the failure set T.

Put \(H=\sqrt D\). Suppose along some sequence there are \(s\,2^{H-o(H)}\) or more failures T for that function. By (3) some eligible body has at least \(2^{H-o(H)}\) of the failures. As in TwoBranchLength §2, the number of children plus exposed logical sites is \(2^{o(H)}\), and every first-generation raw child avoids both old terminals. Thus there is a strict ordinary Y wholly off S with \(2^{H-o(H)}\) sites of T. No particular entrance to Y is fixed at this stage.

Assign each such target to an occurrence of the ordinary derivation of Y whose own skeleton contains it. This is possible by descending past private slots when necessary. A joint of a serial chain belongs to the end block of at least one adjacent nonbridge term unless it is already an anchor. There are no consecutive bridges with an unmarked bivalent between them. Include the two ports among the sites of each occurrence. There are at most \(2^{o(H)}\) assignments to one occurrence, so at least \(2^{H-o(H)}\) distinct records must be used.

## 3. The useful steps of an arbitrary record

Apply the price-band code of [TwoBranchLength §3](TwoBranchLength.md#3-binary-choices-of-nearly-the-same-price), still with exit instructions fixed before reading the binary string. We have only the upper bound L, with **either** input terminal, in place of \(H^2\) in that note's (3). This suffices for the \(o(H)\) index cost and \(o(H)\) nonplain paid count, taking \(\epsilon\downarrow0\) sufficiently slowly, because \(L\le H^2/\alpha\). In particular the sum of the parent maxima at paid steps is at most \((1+\epsilon)L\).

Take an integer \(K=K(L)\to\infty\) sufficiently slowly and retain just the plain paid moves whose parent maxima \(p_i\) are in
\[
                           [H/K,KH].
\]
There are \(o(H)\) further bits omitted, by \(O(H/K+1)\) possible smaller parent prices and \(O_\alpha(H/K)\) paid steps above that range. Thus if the number of retained moves is k, the entire binary string has length \(k+o(H)\). The p's are in descending order. They satisfy
\[
                            p_i\ge 2(k-i+1).                   \tag{4}
\]
Here jumps, additional paid steps, band changes and passage through a serial slot are allowed between the retained moves.

Consider any record with \(k\ge H/2\). Take the body U just before its first retained move, with terminal maximum through \(KH=o(L)\). For either entrance a of U, descend along the record to its assigned occurrence as follows.

* At each retained step, a genuine parallel alternative, traverse the unused alternative from the current port to the other port and follow the lead of the chosen child on that side. In the unused alternative fix every other raw at its minimum but leave the specified competing raw free. Write \(P_i\) for its maximum. It satisfies \(p_i/(1+\epsilon)\le P_i\le p_i\). The cost of its entire fixed flank, including any other terms, is through \(p_i-P_i\). The lead into the chosen child costs one. The opposing branch need not itself be plain.
* At all other steps follow a fixed prefix of a genuine passage through the selected child up to its first pole. The costs of those prefixes sum to at most \(KH\) by the price drops on this suffix. At the assigned occurrence follow a prefix of a through traversal to the target x, costing at most \(KH\). Such a traversal exists by 2-connectivity, also for terminal targets.

The paths are simple by the private leads and first-entry induction of ForkVolume §3. No site of a child beyond its entrance has been used earlier. If the final prefix is trivial, take the incoming path ending there. The sum of all fixed costs is at most \(2KH+k+\epsilon(1+\epsilon)L=o(L)\). Each remaining choice takes place inside a different ordinary raw body. Their open supports and terminals are disjoint across the different installed alternatives. They are visited in a fixed order.

## 4. The full width except for a sublinear loss

Take \(w=K^3\), requiring also \(w\ge 8C_\alpha\) for \(C_\alpha=10/\alpha\). We can choose K slowly enough that \(K^4=o(H)\) and every strict ordinary raw of maximum \(p\ge H/(2K)\) supplies \(w+1\) consecutive prices of cost at most \(p/K\). For each fixed K this is the cheap-run input already used in NoSharedTree §1, applied this time to a genuine raw body. Its use at fixed K still allows an eventual threshold depending on K. The minimum as a fraction of the maximum is also uniformly little-oh on the indicated range.

At least half the retained positions have parent maxima at most \(C_\alpha H\), by the sum bound and \(k\ge H/2\). Among those positions reserve \(m=\lceil C_\alpha H/w\rceil=o(H)\) for the indicated runs. Store one path per price in each of these runs. Store just a minimum and a maximum path for each remaining competitor. The initial interval of summed run prices has width at least \(C_\alpha H\), so adding both extremes at every other position in that half extends it without a gap. The positions of this half outside the reserve are \(\Omega(H)\) in number. Their parent prices are distinct and positive, so their competing maxima total \(\Omega(H^2)\), and their minima total \(o(H^2)\) by the sum and minimum bounds. Thus the interval is now wider than \(KH\) and the two extremes at every remaining position, including the expensive ones, extend the interval without a gap as well.

The reserve costs only \(m C_\alpha H=o(L)\) in summed maxima. Since \(\sum(p_i-P_i)\le\epsilon\sum p_i\), at either entrance a the path lengths to x include an interval with bottom \(o(L)\) and top at least
\[
                              \sum_{i=1}^k p_i-o(L).             \tag{5}
\]
For storage the reserved positions cost at most \(m(w+1)C_\alpha H/K=o(L)\) edges even on counting each path separately. Every other position stores at most two transits of total length at most \(2P_i\). The fixed parts have length \(o(L)\). Counting all those edge lengths plus the initial point bounds the number of sites in their connected union by \(10L\) for large L.

All the little-oh bounds used in the successful construction are uniform over records, assigned sites and the two directions. In particular choose one \(\rho(L)\downarrow0\) majorizing the bounds on the terminal maximum of U and both interval bottoms divided by L, with slack, before selecting T. For records with \(\sum p_i>D+o(L)\), taking an error allowance at least the total error on both ends in (5), both intervals contain the same width D starting at the larger bottom. Thus at every failed target with \(k\ge H/2\) necessarily
\[
                             \sum p_i\le H^2+o(H^2).            \tag{6}
\]

## 5. Counting the failures

Equations (4) and (6) give \(k\le H+o(H)\), also immediate for the shorter records. There are \(2^{H-o(H)}\) different records by §2. Fix the exit instructions, stop depth and bit length of a most frequent class. As in TwoBranchLength §§4–5 we obtain \(2^{H-o(H)}\) strings of length \(H+o(H)\), with \(k=H+o(H)\) on each. Apply the argument there to **these retained plain steps**. For \(i\ge H/4\) their parent prices are \(2(k-i+1)+o(H)\) by the nonnegative nonincreasing discrepancy in (4) and (6). Every skipped step uses a positive reference and is charged by telescoping that same discrepancy. The selected ancestor before retained step \(\lfloor19H/20\rfloor\) still has maximum \(H/10+o(H)\). Its eight-price run and linear price count force one root-coordinate price on \(\Omega(H)\) paid choices of the string. These are genuine parallel choices among the two in-band children, so the identical fair-bit stopping bound applies even though the skipped movements and reference choices may differ between records. The root-coordinate range has size at most \(L=O_\alpha(H^2)\). This contradicts the number of strings.

The construction of \(\rho\) preceded the argument on the hypothetical sequence of large failure sets. Excluding such sequences gives (1) for some fixed \(\nu>0\), decreasing it below \(1/2\) if necessary.

**Rooted form.** Choose one root in each component of \(X-S\). Add these roots to S. The enlarged cut costs \(O(s)\) by the linear component bound, and L remains a valid cap. Take the good bodies for that cut. In the original component a path from the root to one of these bodies stopped at its first hit enters it at a port, by the full open stars. Append (2). Thus all but \(O(s)2^{(1-\nu)\sqrt D}\) sites have an interval of width D to their original root. The starting price includes this first access. Compare [Mabel root_targets](https://github.com/EvanDashRust/Conjecture-Killers/blob/06b8b41ad981aba3e796f38aa5f754c6bfc968a2/Research/Erdos64/work/mabel_ii/expansion/root_targets.md) for an independent count of targets with a small maximum, allowing D to be much smaller relative to L.

## 6. Almost every pair in one graph

Let X now be connected, have at most \(n^{o(1)}\) low vertices, and have **global** longest simple path length \(L\le C\log_2^2 n\) at fixed C. Keep all assumptions of §1. There are constants \(\sigma,\kappa>0\) such that for all but at most \(n^{2-\sigma}\) unordered pairs x,y the actual price set contains an interval of width at least
\[
                             (2+\kappa)\log_2^2 n .             \tag{7}
\]
Its bottom is at most \(\operatorname{diam}(X)+o(L)\). A graph of at most \(22L+2\) sites supports all the specified choices for the pair. When the diameter is \(o(L)\) the intervals for all these pairs contain a **single common interval** of the indicated width with bottom \(o(L)\), decreasing \(\kappa\) if necessary.

Indeed fix \(\alpha<1/(2+C)\) and take the corresponding \(\nu\) from §1. Choose \(\xi>0\) small enough that \((1-\nu)\sqrt{1+\xi}<1-\nu/2\), also taking \(\xi<1/2\). Put \(D=\lceil(1+\xi)\log_2^2 n\rceil\). We have \(\alpha L\le D\le L\) eventually by TwoBranchLength with the low sites as cut, padding once. Fix \(0<\gamma<\nu/8\).

There is a cut S containing all low sites of size \(n^{\gamma+o(1)}\) or smaller, after which each component has size at most \(n^{1-\gamma}\). In a component requiring a cut, take a depth-first tree and a centroid. Delete the tree path from the root to that centroid, of order at most \(L+1\). The surviving components have at most half the previous order, since every nontree edge joins ancestor and descendant, and all the off-path subtrees are parts of the components at the centroid deletion. In each of \(O(\log n)\) rounds we pay for at most \(n^\gamma\) components. This proves the assertion.

By (1) at most \(n^{1-\nu/4}\) sites fail, for large n. Discard all pairs meeting the cut or those failures, and all pairs in the same remaining component. This costs at most \(n^{2-\sigma}\) for a sufficiently small \(\sigma>0\). For any surviving pair take a shortest path in **X** from \(U_x\) to \(U_y\). It meets those disjoint bodies only at its ends, which are ports by full incidence retention. Their interiors are in different components of \(X-S\). Use (2) at these specific ports and the fixed shortest connector. Every combination is a simple x,y path. The interval has width \(2D\) at a starting price at most \(\operatorname{diam}(X)+2\rho(L)L\). The storage bound follows by taking the two supports and this path. In the small-diameter case use the largest of the bottoms and the smallest of the tops. This loses only \(o(\log^2 n)\) width, proving the last assertion.

If one uses the **order-at-most-N** version of the arbitrary-terminal detour bound, including its separate finite qualifications at equality, every 2-connected X of that order with a bounded number of lows has diameter \(o(L)\). Take a farthest pair and use \(d\le\eta p+C_\eta(1+z)\), with \(p\le L\), then send the fixed tolerance to zero. This last use is optional. The interval-width statement (7) does not require a comparison at equality N.

## 7. The obstruction persists

At each paid crossing we actually use a single sibling passage, with a real lead into the continuing child. A path assembled from these choices can pass through both poles of a subsequent separator. Having many prices between x and y in no way supplies a second x,y path disjoint from them. In the small-diameter case every extra short x,y path must meet the displayed support internally or share an edge, by the dyadic test against its common interval. The argument improves a necessary condition for the squared-logarithm regime. It does not contradict the larger subpower regime.
