# Four disjoint sets of landing sites cannot serve almost every position

2 January 2027 UTC. This combines the weighted pressure of [one designated jump](expander_sparse_fan.md) and [the common interval across prescribed pairs](common_price.md). The combination needs neither a positive fraction of starts at one vertex nor disjointness between the entire families sent to different vertices. The coverage is in **edge length** on the original path. Only two individual approaches are eventually used.

## 1. The data

Take a 2-connected physical host X of order n in the [reserve theorem](expander_reserve.md#1-claim-and-assumptions) with the large real skeleton T of [its §2](expander_reserve.md#2-a-real-skeleton-all-its-shortest-prices-and-three-different-anchors). In particular T is simple and 3-connected with polynomial circumference, with private genuine expansions of all its links including the actual representation of a possible marker in X. Use the guards there, [the weighted sparse donor test](expander_sparse_donor.md#1-statement), [its extension to short tails](expander_sparse_fan.md#2-short-private-tails-with-repeated-entries) and [the common-price test](common_price.md#1-result). We refer to a terminal in a system as its landing site. A common color represented by several vertices is not a landing site.

Give each link its minimum physical price, a positive integer at most \(n^{o(1)}\). Fix one true realization at that price on each link. Use the subpower finite distances in T under subpower vertex deletions at these weights. These are consequences of [short deletion](ap_turn.md) and [diameter](ap_diameter.md) in exactly the projection and lifting context of the reserve theorem. Take a simple path in T with polynomially many links, for example a cycle opened at one link. Use P for its lift with m edges, \(m\ge n^a\) for some fixed \(a>0\), decreasing a once if necessary. Its T sites have coordinates in \([0,m]\) at increments equal to their link weights. The gaps are subpower, and consecutive physical positions on P always count by one.

We will get a contradiction. Only distances **in T** will be used for locating cheap departures. The sparse donor test, the reserve interval and the final cycle are physical statements in X.

## 2. One round against any previous list

Fix any \(Y\subseteq V(T)\) of order \(n^{o(1)}\). We claim there are \(Z\subseteq V(T)-Y\) of order \(n^{o(1)}\) and a system with these properties.

1. Disjoint half-open intervals of integer coordinates \([a_i,b_i)\subseteq[0,m)\) of positive lengths through \(n^{o(1)}\) cover \(m-o(m)\) coordinates. Within each there is a distinct T start \(x_i\) on P.
2. Each start has a genuine simple arm of price through \(n^{o(1)}\) to some site of Z. Each arm avoids Y. The open arms miss P, and the arms are mutually disjoint off their final sites. No landing site is a start. A last site may be elsewhere on P.

The entire system can be selected anew after Y is specified. The arms in different rounds need not be private across rounds.

### Choose short jumps

Take an integer \(d=n^{o(1)}\) bounding the maximum link weight and every finite weighted distance in \(T-Y\), with \(d\ge1\). Divide P into intervals of \(100d\) edges, dropping the last incomplete one and every interval whose closure meets Y. This costs \(o(m)\) length. In each remaining interval of left coordinate a start at the first T site at or after \(a+30d\) and take the first T site at least \(2d\) farther along P. Both lie in this interval. They are connected in \(T-Y\) by the old segment. Take a true weighted shortest path of price through d there. Read its successive visits to the T sites of P.

There is a first portion costing strictly less than its absolute displacement on P, since the total price is through d. Until then the displacement from the initial site is at most d. Thus that portion starts at a T site x in \([a+29d,a+32d]\). Its other end is a different T site on P and all its open sites are off P. In particular even a one-link portion cannot be an old path edge since those links already used minima. Hence its entire physical realization meets P just at the two contacts and has no edge in common with P. Call it the assigned jump. The starts on different intervals are more than \(10d\) apart. The two tips need not be in the same interval. Different jumps can intersect.

### Pay the disjoint connections and cut the others at first hit

Take a maximal list of pairwise vertex-disjoint T paths, each of price through \(2d\), between different chosen starts in \(T-Y\), with all open sites off the T path. These are eligible even if they were not among the assigned jumps. Each is shorter than its span by separation. Their lifts are disjoint including their tips by the private realizations. Give one end of each path its own original interval as weight. By [the weighted return test](expander_sparse_donor.md#6-returning-to-the-same-cycle-or-path), the sum of these weights is \(o(m)\). Otherwise one true landing would have almost m starts in exponent, whereas different paths have different tips. Set aside both ends of each selected path at cost \(o(m)\) length, since weights were equal.

For each remaining assigned jump that meets the **interior** of a selected path in T, stop at its first such hit. Otherwise keep it whole. Open portions before these stops are mutually disjoint. A common internal hit would give a walk between the two remaining starts of price through \(2d\), openly off the T path and missing every selected path. Erase loops and append the connection, contradicting maximality. This argument also proves privacy after lifting, since sharing an internal link vertex requires using that link. Two whole one-link jumps could point at one another. We address this possibility below. Different arms in the stopped group cannot share a physical first or last link with a selected path: the start is not a selected tip and we stopped at the first internal hit, before using any link of a selected path.

In fact no whole jump lands on **any** remaining start. It would itself be a further eligible connection. So reciprocal uses are excluded. Whole jumps can land at an old selected tip, which is no longer a start. We test the whole and stopped lists separately.

### Almost full weight at subpower many true names

For the whole jumps take each actual landing as a root. On the stopped list choose once and for all one of the two old ends of each selected path as root. Use that path from this root up to its last **internal** T vertex as a tail, omitting its opposite P end and the final link. No one-link path needs such a tail. All prefixes ending at entries on these tails are mutually private off the entries as above. Continuing to the root costs at most \(3d\) in total, strictly less than the P span by the start separation and the fact the root was a different original start. A tail visits P only at its root. We only continue to the root for the multiplicity calculation. The arm kept in the eventual system ends at its own entry.

At every fixed \(0<\sigma<a/10\) set aside the roots receiving at least \(m n^{-\sigma}\) starts in their respective list. There are at most \(2 n^\sigma\) such roots. The remaining total weight is \(o(m)\), by the weighted return test and its short-tail extension applied to the remaining sublists. Indeed at any fixed positive remaining fraction those sublists have the stated short price and weight bounds and too small a maximum multiplicity. This is the use of the result on **each positive-weight sublist**. A single root of large multiplicity would not by itself give almost full coverage. The proof uses at most one arm per interval before any sublist restriction.

Let \(\sigma\) tend to zero sufficiently slowly along the sequence. Thus the chosen roots have total cardinality \(n^{o(1)}\), still covering \(m-o(m)\) coordinates. Put in Z the actual landings of the retained whole jumps and the true T entry sites of the retained prefixes. The latter cost at most \(2d+1\) per selected root. The two sets of landings are off Y, and the open arms miss even the other system's landings, since they missed every tail and the whole T path. This proves the claim.

## 3. Use four rounds and one common interval

Start with the empty Y. Repeat §2 four times on the very same P, at each next round taking for Y the union of all previous sets of landings. Write \(Z_1,\ldots,Z_4\) for the resulting disjoint sets. Only a fixed number of subpower choices have been made, and each application allowed arbitrary prior subpower sets. Take an integer \(s=n^{o(1)}\) bounding all the interval lengths and arm prices in all four rounds, with \(s\ge2\). Use
\[
                        h=\lceil 1000s^3\ln(2n)\rceil
\]
in [the common-price theorem](common_price.md), prescribing \(Z=\bigcup Z_i\). We have a graph H of subpower order and an interval \([b,b+h]\), \(b+h\le |H|\), usable between any two different landings except for a set E of at most two excluded sites. At least two rounds, say A and B, are entirely free of E. Their landing sets are disjoint and each lies in H.

Discard each interval of A or B whose arm meets H anywhere **before** its final site. This costs \(O(s|H|)=o(m)\) weight by within-round privacy, including the distinct starts. No sharing of two systems has been assumed. Fix one dyadic Q in
\[
              [\,4(|H|+h+s),\ 8(|H|+h+s)\,],
       \qquad t_0=Q-b-\lfloor h/2\rfloor .
\]
For any integer shift t within \(h/8\) of \(t_0\), all but \(o(m)\) integer coordinates i of \([0,m)\) have i in a remaining interval of A, \(i+t\) in one of B, and the entire segment of P from \(i-s\) to \(i+t+s\) defined and missing H. Indeed the first two misses cost \(o(m)\) uniformly, because translation preserves cardinality and \(t= n^{o(1)}\). The third costs \(O((|H|+1)(t+2s+2))=n^{o(1)}\) positions. We thus have \(\gtrsim mh\) candidate pairs of coordinates.

There is a candidate on which the two indicated arms have disjoint sites. The two ends on P are different by separation, and the final names are different by the choice of rounds. Neither can be reached by the other arm before its own landing, since both arms now avoid H up to their last sites. For fixed i the chosen A arm uses at most s sites before its landing. Each of those sites can hit at most one B arm before that arm's landing. Thus at most \(s^2\) coordinates \(i+t\) can cause a conflict, by the bound on the weight of one B arm. This count over all i is \(o(mh)\). No transversality of two choices on the same arm is needed.

For such a pair let \(\ell\) be the actual edge distance along P between the starts and let \(c_A,c_B\le s\) be their approach prices. We have
\[
              \big|(\ell+c_A+c_B)-t_0\big|\le h/8+4s<h/3 .
\]
Consequently \(Q-\ell-c_A-c_B\) is a member of the common integer interval in H. Use it between the actual landing sites. The original P portion lies off H by construction. The two real arms are disjoint, meet that portion only at its ends and H only at their respective final sites. The H path may pass other names of Z. They have no other use. Thus we get **one simple physical Q-cycle**, a contradiction.

The order of the quantifiers matters. The four rounds are completed first. Their common subpower bound s fixes h. Only then are the common interval and its location b obtained, and only then is the dyadic chosen. The order of H can exceed h by arbitrarily large factors. A separate interval location for each pair would not suffice for the translation step as written.

## 4. Consequence at the physical minima

Assume the full inputs of [the metric transfer](ap_turn.md), [the diameter proof](ap_diameter.md), [the physical-to-logical circumference comparison](shared_linear_cycle.md#2-the-logical-circumference-to-be-paid), [the reserve argument](expander_reserve.md) and the sparse donor theorem with the earlier finite, pricing and analytic tests cited there. Keep the [numerical order qualification](ap_turn.md#1-statement-and-guard). At either a globally least ordinary graph of order n or a least one-defect graph of its own order n, with the edge tie-break where used, on those inputs we have
\[
   \boxed{\quad \operatorname{circ}X=n^{o(1)},\qquad
            \max_{P\text{ simple in }X}|V(P)|=n^{o(1)},\qquad
            1+\operatorname{tw}(X)=n^{o(1)}.\quad}               \tag{2}
\]
Indeed a polynomial circumference would give a polynomial-circumference T by the logical comparison, **only** the estimate \(p\le B n^{o(1)}\) there. In the rooted case its true exterior represents the marker. In the unrooted case take a minimum representation of the designated link, just as in the reserve argument. Neither its internal contact prices nor an entire oversized slot are tested at a false strict order. Now §§1–3 apply in this T and its real host X. In the two-lobe case apply the result separately on the two actual one-defect minima as in [the diameter argument](ap_diameter.md#3-the-two-physical-minima). Neither proof uses a visited vertex as an independent repeated landing on the final cycle.

For the path assertion close any long path by a shortest route of subpower length using that same diameter result. Successive hits in the order of the long path give a portion of length at least its length divided by the length of the shortest route. If this exceeds one it closes with the portion of the short route between those hits to a simple cycle. Hence a polynomial path would give a polynomial cycle. A depth-first tree now gives the width bound by taking bags of ancestors including the current site. All these bounds are statements at each fixed positive exponent. They give no uniform bound on the exponent-dependent order thresholds.

## 5. The expansion gap now vanishes in exponent at the whole-graph scale

Let \(L_X\) be the largest number of vertices in a simple path of X. At **every** induced region U on \(u\ge2\) sites, irrespective of the number of lost stars there,
\[
                             \alpha(U)\le 8L_X/u .                \tag{3}
\]
For connected U take a depth-first spanning tree and remove the ancestor chain ending at its centroid. Each remaining component lies inside a subtree of size at most \(u/2\), by ancestor comparability of edges. If fewer than \(u/4\) sites were removed, take one component between \(u/4\) and \(u/2\), or add smaller ones until first reaching a quarter. The union has exterior only on the removed chain. Otherwise take any \(\lfloor u/2\rfloor\) sites. Their exterior has size at most \(\lceil u/2\rceil\), giving at most \(8L_X/u\). For disconnected U the expansion is zero.

Consequently at every \(u\ge n^\epsilon\) for fixed \(\epsilon>0\) we have \(\alpha(U)\le u^{-1+o(1)}\), uniformly, on the stated inputs. On the whole connected minimum the lower bound \(1/\lfloor n/2\rfloor\) gives \(\alpha(X)=n^{-1+o(1)}\). This does **not** establish a lower bound at an exponent below one half. Failure to find an expanding region of polynomial order is now obligatory on these inputs. The remaining search can still use regions of smaller order, or aim to rule out the short paths themselves by a lower bound on their length or width.

[Controls](four_landings_check.py) and [receipt](four_landings_check.txt) test weighted starts, truncation, price and conflict budgets and the DFS conversion. The implication in (2) has a long list of mathematical dependencies. Finite controls do not constitute a formal verification. In particular it remains possible in the estimates that every longest path has subpower order and that incidences are concentrated around high-degree vertices. The existence of an absolute order ceiling is open.
