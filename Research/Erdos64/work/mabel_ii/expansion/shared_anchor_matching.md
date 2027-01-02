# Long returns carrying adjustments are separated off the original path

2 January 2027 UTC. In the [anchored wave](shared_anchor_wave.md) a large list of short adjustable ears can have all destinations in one small bin. For a matching of actual tips we prove a further restriction on the **entire** short approaches from those ears. Their open supports are far apart in the graph off the path. Third destinations concentrate at a bounded number of physical sites. The separation still holds when a direct route through an arbitrary unused part of X, rather than a previously selected ear, is considered.

## 1. Finite data

Take a simple m-edge path P, with the [same marker or two-terminal convention](shared_anchor_wave.md#1-statement), and fix \(0<\eta<1/4\). Suppose no allowed path carries the k independent unit choices of that note wholly within
\[
                            [m-\eta m,m+\eta m].
\]
Only this exclusion is needed for §§2–4. Let W be the graph on the working sites off P. All edges under consideration from W to P must be in the working graph. In the two-contact application W contains only ordinary sites of the actual opening, excluding its exterior.

Set \(d=\eta m/100\) and partition P in order into disjoint bins of coordinate diameter at most d, using \(O(1/\eta)\) bins for large m. Use one earlier bin A and one later bin B. Suppose a list of adjustable simple P ears \(E_i\) with all chosen prices at most d has different tips \(a_i\in A,\ b_i\in B\), with all tips distinct across the list. Each ear has a distinguished network with just two true outside contacts as in the anchored wave. The ear uses that network between its contacts, all its replacements are inside the same network, and its open support \(S_i\) consists of its open part and the open sites of that entire network. Assume these \(S_i\) are pairwise disjoint and contained in W. When using the [anchored family](shared_anchor_wave.md#4-preserve-privacy-and-stop-at-previously-used-sites) take a matching among its tip pairs. From a general such matching one can select at least a constant fraction depending only on \(\eta\) using one bin pair.

Order the ears by increasing \(a_i\). Then the \(b_i\) decrease strictly. Indeed an increasing pair can be used to reverse the portion between the inner tips. The two small gaps dropped and the two added prices each total at most \(2d\). Keep the k variations on the first ear and one fixed choice on the other. This gives the prohibited interval of genuine lengths on the same pair of terminals.

## 2. No short connection between two open supports

For different indices,
\[
                          \boxed{d_W(S_i,S_j)>20d.}             \tag{1}
\]
Otherwise take a shortest connector, open off both supports. Neither end can be in the open part of its distinguished network, since all exits from there are the two contacts. Any such contact outside P belongs to the support already, and P is absent from W. Thus at either end we have reached the given passage at a point **outside or on a gate** of its adjustable part.

With this connector we can join \(a_i\) to \(a_j\) by the respective ear prefixes. We can also join \(b_i\) to \(b_j\) by their suffixes, as a separate choice. At least one of these two operations uses the entire adjustable part of ear i, even if the connector hits exactly one of its contacts. Choose that operation. Each of its prices is at most \(22d\). It is a genuine ear with distinct ends on P at distance at most d, including throughout the variations, because the connecting path misses the open supports and P and the two ear parts are private. Replacing the interval gives a forbidden adjustable path. This proves (1). It is important that both pairs of tips are different actual sites. If one pair is equal, the useful joining path could instead be a closed return.

Say that a position c of P is reached from i if it is \(a_i,b_i\) or admits a link of cost at most d to \(S_i\), meeting P only at c and with open part in W. Trim it at the first hit on \(S_i\). Again this hit is outside or on a gate of the adjustable part. For two different indices any such links miss the opposite supports off P and have no common open site, by (1). This includes different links meeting a common destination on P.

## 3. Tight ranges inside the original bins

Inside A the sites reached from i lie between the preceding and following \(a\)-tips in the list, using the ends of A for absent neighbors. Likewise in B they lie between the two neighboring \(b\)-tips with the order reversed.

Indeed a site \(c\in A\) other than \(a_i\) can use its trimmed link with either part of the ith ear. If the part toward \(a_i\) retains the adjustment, this already gives a forbidden local substitution. Hence the part toward \(b_i\) retains the adjustment. Joining c to \(b_i\) this way costs at most \(2d\) with all choices. It cannot interleave strictly with any other original ear in the list with the two home bins as tip groups. The reversal of §1 with total new cost at most \(3d\) would give the contradiction. Thus it must respect the decreasing order relative to every \(b_j\), allowing equal first tips. Reflection gives the B statement.

In particular over all i the summed coordinate lengths of the resulting bounding intervals in A and B together are at most \(4d\). The two adjacent gaps at each internal tip are charged just once to each of their two ends. This counts possible extra true positions, without paying for a separate copy of a short link at every occurrence.

## 4. Actual third destinations

Fix any one bin C different from A and B. The bipartite relation of indices i and sites c in C reached from i has matching number at most three.

For if four distinct indices and four different matched c sites were available, order the four by their A tips. Use two of the original A-to-B ears, and for each other index an A-to-C link made of its corresponding ear prefix and the trimmed third link. The latter two need no adjustment. These four paths are private off P by (1). Use the following split.

* If C is after B or before A, use the first two A tips on the original ears.
* If C is between A and B, use the last two A tips on the original ears.

The four tip groups in order are now linked from group one to group three and from group two to group four. Each group consists of two actual sites in one bin. At least one of the two matchings is reversed, by the order of the two original A-to-B ears. With the eight tips numbered consecutively, the respective P traversals are as follows. Each starts after the old first tail and ends before the old last tail.

| First matching | Second matching | Traversal |
|---|---|---|
| \((1,6),(2,5)\) | \((3,8),(4,7)\) | \(1,6,7,4,5,2,3,8\) |
| \((1,6),(2,5)\) | \((3,7),(4,8)\) | \(1,6,7,3,2,5,4,8\) |
| \((1,5),(2,6)\) | \((3,8),(4,7)\) | \(1,5,4,7,6,2,3,8\) |

These are single simple paths retaining the disjoint P intervals between tips 2 and 3, 4 and 5, and 6 and 7. The omitted gaps total at most \(4d\), and the four added prices at most \(6d\). Each traversal includes both original adjustable ears, so keeping the k changes on one is enough for the contradiction.

For each third bin take an inclusion-maximal matching. Deleting at most three indices and recording at most three actual P positions covers its entire relation. Thus over all third bins, after omitting \(O_\eta(1)\) indices, there is one set H of \(O_\eta(1)\) actual sites on P such that all third destinations are in H. The witnesses reaching such an H site need not be simultaneous.

## 5. Transfer to whole components

In a 2-connected host X subject to [the guarded disjoint-path input](radial_uniform_all.md#1-statement-and-order-convention) with \(p=1/(1-\delta)\), at most
\[
                       O_\eta\big(1+z+n/m^p\big)               \tag{2}
\]
indices have a vertex of their W component at W distance at least \(\lfloor d/2\rfloor\) from \(S_i\). Indeed take such a shortest initial portion at each index. These paths are pairwise disjoint by (1). If their number q exceeds \(1+z\), the path bound at \(n\le2N\) gives \(q m\ll_\eta n^{1-\delta}q^\delta\), which proves (2). For bounded m increase the coefficient. This is the only use of an ambient order bound here.

Apart from (2) and the bounded exception list of §4 each support belongs to a separate whole W component. Its **entire actual boundary** on P lies in H and its two short ranges of §3, because any contact has an approach of cost at most \(\lfloor d/2\rfloor+1\) through the component. For the full two-contact test all other exterior incidences are excluded by hypothesis, including those to the rest of X beyond the terminal pair.

For example let z be bounded, \(m\ge n^c\) with \(c>1/(1+p)\), and suppose the anchored family supplies a matching of size \(m^{1-o(1)}\). A fixed bin pair supplies that many still. Then the exceptions in (2) are negligible and the average total length of the two bounding intervals is \(m^{o(1)}\). Thus for every fixed \(\epsilon>0\), all but a vanishing fraction have at most \(O_\eta(1)+m^\epsilon\) possible different contacts. In particular large lists of third destinations cannot simply be assigned freely to every one of those components. The small list H can still be repeated arbitrarily. The argument does not assert a large matching from the number of distinct starts alone.

[Checks](shared_anchor_matching_check.py) and [receipt](shared_anchor_matching_check.txt) test private connector choices, the ordering of third contacts, the three lift rows and the interval charges.
