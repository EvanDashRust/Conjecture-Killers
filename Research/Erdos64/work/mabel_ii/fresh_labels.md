# One optional visit per new label

1 January 2027 UTC. This adds a second kind of change to [the cubic-condition construction](third_power.md), using [the two-link choice](two_links.md) and [the mixed-power count](receiver_return.md#4-one-count-for-all-small-powers). We can reject earlier destinations when making a new choice. The alternative when no new visit is possible gives a single graph on which **all** short-path charges apply. In particular we do not need guards occupying the whole of every obstructing power path.

## 1. Stable graph and hypotheses

Use a simple graph X of order n with an induced \(G\subseteq X\) of order \(n-o(n)\), vertex expansion \(\Omega(1/t)\) in G, \(t\ge1\), \(L=\ln(2n)\), and \(t^3 L^3=o(n)\). All references to anchors, paths in G and the return construction are for the **unit** metric. Assume its large 2-connected block is physically bare. A real edge of X can have a private physical replacement meeting other replacements only at its poles. Every simple logical cycle using actual whole passages is a genuine simple cycle. The physical graph is dyadic-free.

Run [the stable construction](third_power.md#2-fixing-the-modulus-with-cumulative-pruning) in G at unit prices. Increase its single-operation budget constant beforehand to pay \(O(t)\) extra short steps of \(O(tL)\) sites each, still within \(O(t^2 L^2)\). Write E for the stopping graph. Its modulus H has an odd factor above one by the [one-link closure](third_power.md#6-prices-and-sizes), since all routes between different central anchors are in the original bare block. In every trial \(H\le C_H t\) is the same. Write \(\phi\) for the common potential on all the anchors used. Each step's last pruned graph K has its own simple 3-connected skeleton T with these anchor potentials. In particular all T through lengths agree per link modulo H and each length is at least \(H/2\). No link has a direct edge.

The following cost cutoff will be used, with sufficiently small absolute \(c_1>0\) for the expansion constants above:
\[
                              A=c_1 n/(Ht).                       \tag{1}
\]
In a trial K a record on a T link consists of a chosen through passage from a pole x, a strictly internal station at position i and a path of actual power price \(a\le A\) from that station to an actual logical label v in \(X-K\), allowing one and two. The latter path stays inside the open link with its interior hanging sets until its last step in the logical graph, and misses the passage after its start. Its logical projection uses whole slots and has \(O(t)\) steps. We require the usual privacy between different links, allowing coincident anchor sites and the same exterior label. Write \(z=\phi(x)+i\bmod H\). Its **signature** is
\[
                              (v,a,z).
\]
Orientation can be chosen individually. An opposite approach uses corrected position \(-z\).

**Conclusion.** There is a trial K and a list Y of fewer than H actual labels outside E such that no two different T links have equal signatures with \(v\notin Y\). This conclusion can use **every available record** satisfying the above conditions in that trial. The graph K has expansion \(\Omega(1/t)\), and the loss from G and the explicit removal bounds in [the return theorem](third_power.md#1-statement) hold for K, namely \(O(t^3L^3)\) total and \(O(t^2L^3)\) explicit, including the final trial. The neighbors in K of all the implicit removals together number \(O(t^2L^3)\).

## 2. Putting a new contact on an optional detour

Suppose two different links have equal signatures. Choose opposite approaches with distinct exit anchors u,w that pass the [two-link test](two_links.md#2-application-to-real-central-links). More explicitly after suppressing the two open parts in K and deleting at most one additional site, some surviving u,w is in the giant. This follows from [the four choices](two_links.md#1-a-finite-four-choice-theorem) since off-giant components have size \(O(t^2)\) and there are \(\Omega(n/t)\) anchors. If the links are incident the two chosen anchors are still distinct. The two station approaches and the two power arms through v form one simple u,w path P with
\[
                       |P|+\phi(u)+\phi(w)=2a\bmod H.             \tag{2}
\]
Here and below \(|P|\) is physical length. The only possible shared pole of the links is not visited internally, since both approaches stop strictly before the far end. The only visits outside K on projection are to the single site v. In fact v is outside E. Otherwise the projected path would be in the induced graph E and would be bare by its two anchor endpoints. Its corrected residue would be zero, impossible by the odd factor of H.

In the graph \(K'\) obtained by the two suppressions choose a short u,w path R. That graph is connected and retains expansion \(\Omega(1/t)\) by [the whole-link estimate](short_rank.md#2-using-the-correct-ordinary-graph), so R has \(O(tL)\) steps. Its interior is disjoint from P. Together they form one simple circuit.

There are three new buffers outside K from [the current trial](third_power.md#5-updating-both-contacts-after-one-real-choice). Use two as sinks and reserve the other for the second held contact. Obtain two disjoint paths from R to these sinks by [the sixteen tails and short flows](third_power.md#4-short-flows-to-the-selected-trees), working in \(K'\) plus the tails and avoiding the two open links also on the tails. The tail exclusions cost \(O(t)\). The rank test holds using just u,w as starts. Take all of R as possible starts in applying [short rank](short_rank.md#1-the-rank-bound) and trim at the last R visits. They are different. The resulting paths meet the circuit only there, since all tail sites are in E and v is outside E, and the interiors of the two suppressed links are avoided. They cost \(O(tL)\) in all.

Between the two attachment points one can now take their R subpath, or the complementary arc through P. Both use the same outer attachments. One further connection is made to the third buffer, exactly as in [the two-contact update](third_power.md#5-updating-both-contacts-after-one-real-choice), forbidding all the material of this new choice inside E. This consumes \(O(tL)\) **logical** sites even if a is very large. All the material in E of both alternatives remains reserved. Only the latter choice visits v. We never use that label on another switch.

### Why the correction is exact

The attachment points on R need not be anchors. In particular we cannot simply subtract twice their separation and set it to zero from a local endpoint rule. Instead complete the construction with any choices at these external detours. The full cycle with no external visits lies in E and uses the initial closing link. With a nonempty selection of visits, cut it at the ends u,w of each used P. Between consecutive such paths all remaining sections are simple E paths between anchors of E, hence physically bare and of the prescribed endpoint residues. Distinct visits have disjoint supports. The connectors include any ordinary arc choices and the original closing link if encountered. Thus by (2) the entire cycle has residue
\[
                         \sum_{\text{used visits}} 2a\pmod H .    \tag{3}
\]
For no visits the same conclusion with zero follows from the closing link and the E path joining its poles. In particular (3) holds in both directions of traversal of every chosen P. This uses one physical cycle, and all intermediate E paths have the required bare interpretation **on that cycle**.

## 3. Growing the set of residues

Fix a dyadic D in \([cn/(4t),cn/(2t)]\) with c small enough for [the two-end extension](third_power.md#6-prices-and-sizes). Take an initial closing link in the output J, reserve one actual passage and attach its ends to two initial buffers while suppressing its open part, as in the cited construction. We can add the new visits before the ordinary switches.

Start with the obtainable residue set \(S=\{0\}\) and \(Y=\varnothing\). In the next trial take I, three new buffers, and K just as for a switch. If no equal signature occurs on distinct links outside Y, we have the claimed trial. Otherwise make the update of §2 with one such label, adjoin the label to Y and replace S by
\[
                                 S\cup(S+2a).
\]
Whenever D is still absent modulo H this strictly enlarges S. Indeed equality would imply translation invariance, and the subgroup generated by \(2a\) contains D, since \(\gcd(2a,H)\) is a power of two at most \(H<D\). Thus before H steps either the desired stopping trial exists or D has appeared.

In the latter case choose just the indicated visits. The choices can be fixed now even though the connecting paths have already been built, since the closed supports and the two contact vertices at each switch were preserved. Carry out the ordinary switches of [the return proof](third_power.md#6-prices-and-sizes), still working at H. The number of additional sites already reserved is \(O(HtL)=O(t^2L)\), within the enlarged stability budget. There is no reservation of physical interiors separately in the logical graph. On each traversed projection the whole slot used is private. The actual price before the long extension, including the initial link and all choices, is at most
\[
                          2HA+O(t^2L^2)<D/2.
\]
Indeed the selected P portions contribute their two offers and \(O(t)\) approaches each. Every other chosen section is bare on completion by the argument for (3). Pay the sum of their logical lengths during the construction. The bound follows by choosing \(c_1\) small and using \(t^3L^3=o(n)\).

Advance both ends until just short of D, join as in the ordinary argument, and correct by the private ordinary switches. The final shortfall is small and divisible by H **by (3)**. Each ordinary change still has its actual price since its cycle lies in the bare block. This produces the forbidden simple dyadic, proving the conclusion.

This argument does not ask the first output J to carry the later offers. All records for one update are found in its own K after earlier reservations. The new labels do not come from a preselected list of mutually reachable positions.

[Finite controls](check_fresh_labels.py) and [receipt](check_fresh_labels.txt) assemble all label subsets on sample networks, including attachment sites internal to the chosen closing paths. They also test the signature count of [the blocked trial](third_escape.md), the weighted preorder trees of [the routing theorem](third_power.md), and fresh copies in [the partition](third_separator.md). The finite support tests do not establish the asymptotic supply.
