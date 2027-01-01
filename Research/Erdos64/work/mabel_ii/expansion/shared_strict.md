# Spare receivers give a strict margin below one third

1 January 2027 UTC. Use the setting and the four short-path restrictions in [shared pressure](shared_pressure.md). Here we keep additional real vertices behind the same boundary, even at vertices of arbitrarily high degree. The resulting estimates are
\[
 \boxed{\begin{aligned}
   3D(U)&\le \frac{93}{94}u+4383 b+89d,\\
   e(U)&\ge \frac{251}{188}u+\frac12 S(U)-\frac{4383 b+89d}{6}.
 \end{aligned}}                                                 \tag{1}
\]
Thus the fixed expansion threshold on \(e(U)-S(U)/2\) is above \(4u/3\). For example, an ordinary minimum has \(|\partial U|\ge u/412002\) at every nonempty U with \(e(U)\le4u/3\), with no minimum requirement on the internal degrees.

For every set H of high vertices (degree at least four) in an unrestricted minimum of order n with edge count minimized next,
\[
            \sum_{v\in H}\deg_G(v)
                     \le \frac{31}{94}(n-|H|)+1461|H| .           \tag{2}
\]
No threshold or comparison at the one-defect minimum is used. The proof below uses only squares, octagons, sixteen-cycles and the smaller-order equal-power projection. In particular the number of prescribed regions using one high receiver is irrelevant.

## 1. A count of the Q sites

Keep \(J,Y,P,Q,R,Z\) and orders \(p,q,r,z\) of [the cleanup](shared_pressure.md#2-one-deletion-to-make-the-short-path-exclusions-literal), so \(z\le265b+5d\). Every adjacency without another specification is in Y. We first show
\[
                          q\le8(p+r)+44z.                        \tag{3}
\]
Count Q sites with zero, one and at least two Q neighbors by \(q_0,q_1,q_2\). We have \(q_2\le q_0+q_1\). In fact consider Q mates \(g,h\), one neighbor j of g in Q other than h, and one neighbor k of h in Q other than g. They are distinct by square exclusion. Then \(j,g,t_g,h,k\) forces j and k to be mates by rule 4, the own marks of the endpoints being different from the internal mark. In particular if both g and h have Q-degree at least two they must be adjacent, each with just one more Q neighbor. Their two further neighbors j and k cannot be adjacent by square exclusion. The same argument on j and k shows they each have Q-degree one. These low-low pairs cannot pay twice since each of their sites has just one Q neighbor. They are disjoint from the low sites used to pay individually for high sites with low mates. This proves the count.

Each site counted in \(q_0\) has at least two actual incidences to \(P\cup R\cup Z\) since it had initial internal degree at least three and spends just one on its own mark. Project one such two-edge path per site to get \(q_0\le2(p+r+z)\).

At a site \(v\in P\cup R\) at most two neighbors count in \(q_1\). Otherwise among three of them there is one adjacent to neither of the other two. The three sites' respective extra Q neighbors are distinct by square exclusion. A four-edge path from the first such extra neighbor to either of the other two via v forces two different mates for the same site.

Each site a counted in \(q_1\) with no neighbor in \(P\cup R\) has an actual U neighbor in Z. Use that edge followed by the edge to its unique Q neighbor j and j's own two-edge service to B. A maximal family with disjoint interiors has at most \(2z\) members by projection at price four. Put all selected a,j and the mates of the selected j into a set C, of size at most \(6z\). Every other such a outside C has its j in C, since it must meet a selected interior in a Q site or at the identical mark. So \(Z\) to \(j\in C\) through a gives a two-edge projection at these sites. Thus \(q_1\le2(p+r)+6z+2(z+6z)\), proving (3).

## 2. Extra interior vertices at the first three kinds of P sites

Use the payment cases of [shared pressure §4](shared_pressure.md#4-charging-the-paired-sites), in the same order. This time we aim to pay \(4/3\) per P site. In the first three cases below we obtain **two** R sites per tested P site. A failure to obtain the stated incidence is reported as in §5 below.

1. At an endpoint a of a nontrivial P component use its direct R receipt v or its R receipt w via a Q neighbor v as before. In the direct case also take a neighbor t of v other than a. It is an R site with no possible served neighbor except a, by rules 3 and 4 as in the three-site component proof. The same argument works on a two-site component because in both cases a has a P neighbor c different from \(a^*\). In the indirect case all neighbors of w except v are in R. Choose one as t. Its only possible served neighbor is v, by rule 4 starting at a along \(a,v,w,t\); adjacency to a would be a square. In every nontrivial component the two endpoints together pay four units when both succeed, enough also for a possible middle.
2. At an isolated a with common neighbor v of a and \(a^*\), take its direct R receipt w. This w has no other served neighbor except possibly v when \(v\in Q\). If w has fewer than three Y neighbors, allow a report. Otherwise, for \(v\in Q\) choose a further R neighbor t of w. No served site other than a can meet t by rule 3 starting at a and rule 4 starting at v, as \(a^*,v,a\) are different. More explicitly a possible adjacency to \(a^*\) would give \(v,a,w,t,a^*\). For \(v\in R\) choose t among the at least two R neighbors of w so that t misses \(a^*\). This is possible by square exclusion, since w and \(a^*\) have at most one common neighbor. Again its only possible served neighbor is a.
3. At the three-edge passage \(a,g,h,a^*\) of the earlier proof, take the direct w there, with only a and possibly \(h^*\) as served neighbors. Allow a report if its Y degree is less than three. Otherwise take any R neighbor t of w. Only a can be a served neighbor of t by rule 3 on \(a,w,t\) extended one further step, and rule 4 starting at g to exclude \(a^*\).

Call a or the active v of the first indirect case the predecessor. Each extra t here has only its predecessor as a possible served neighbor. Different tests have different predecessors. Two tests cannot use the same extra t. Indeed the two distinct primary receipts together with such a shared t would give a four-edge path between the predecessors, which are P sites or active Q sites. The latter cannot be mates of one another. A predecessor can be adjacent to its own extra t, but no primary receipt of a different test can be taken this way.

## 3. Inactive mates of triangle corners

At a remaining P site in a triangle with two Q sites, use the same two inactive mates h and the same four actual incidences into R as in [the triangle test](shared_pressure.md#4-charging-the-paired-sites). Charge **one third per incidence**, giving \(4/3\). Each R site receives at most two of these charges. Call the resulting reservations at such a site its triangle charge, either \(1/3\) or \(2/3\) when nonzero.

## 4. Other isolated P sites

Use the same two distinct chosen neighbors of each remaining a as in the final case of [the previous charge](shared_pressure.md#4-charging-the-paired-sites). Each gives a request of one of these three kinds.

* A direct receipt n in R. Its only P neighbor is a.
* A receipt n via an active Q neighbor g. Its only Q neighbor is g, so there is no triangle charge on n. It has at most one P neighbor, necessarily a or \(a^*\) by rule 3.
* A receipt n via \(a,g,j,n\), where j is inactive with a served neighbor and hence ineligible for any triangle charge. As before this receipt is private.

Use all available capacity of a receipt, up to one, after its triangle charge. The only possible competition is a direct receipt requested also via an active g. Each such competition is treated below. First observe that whenever both direct receipts of the same site a are requested, at most one can have any triangle charge. Otherwise their two issuing inactive sites h coincide, giving a square, or the path from one h through the two receipts and a to the other h violates rule 4. Indeed their mates are active, not inactive. Thus any a without competition gets at least \(4/3\).

**Competition at the same a.** The two different chosen neighbors are g and n, with \(a,g,n\) a triangle. The only served neighbors of n are g and a. Take a further neighbor t of n or report the loss there. This t is in R and has no served neighbor. Rule 4 on \(a,g,n,t\) extended to a new served site excludes that site, and adjacency to a or g would give a square. Thus n and t together pay two for a.

**Competition between a and \(a^*\).** Name the direct requester a, so the path is \(a,n,g,a^*\). The other choices of the two requesters are necessarily direct R neighbors w of a and v of \(a^*\), by rule 4 on this path extended at either end. In particular g cannot neighbor a since its only P neighbor is \(a^*\). The sites w and v are different since all P neighbors of a receipt requested directly are unique. These two further requests cannot compete with any other. Indeed only the same owner or its mate could compete by rule 3, and their only chosen active neighbor g already requested n.

The site w has no triangle charge. Any Q neighbor of w other than g must equal \(g^*\) by rule 4 on \(g,n,a,w\) extended through that neighbor. Adjacency to g would give a square. The possible \(g^*\) cannot be a triangle's inactive corner because g is active at \(a^*\) only and neither a nor \(a^*\) was treated as a triangle.

Neither can v have a triangle charge. If h is the issuing inactive site of such a charge, follow the six-edge path from \(t_g\) through \(g,n,a,t_a,t_{a^*},a^*\), then \(a^*,v,h\), and then the six-edge path from h through its mark, the two active corners of its own triangle, that triangle's P site and both P marks there. This gives fourteen edges between marks. The paths are disjoint except for the indicated joins because neither a nor \(a^*\) is a triangle issuer and g is their own active contact, distinct from the issuing triangle's active sites. Thus n,w,v together pay three units, more than \(8/3\).

All additional t sites in this section use a two-edge path from their respective predecessor a through n or w. They cannot be shared with one another or with those in §2 by the predecessor argument there. Neither could a t of §2 be used by any primary payment here, since its sole possible served neighbor is its own predecessor from §2. This proves the asserted capacities, including in the presence of high degrees.

## 5. Counting the failures

Start with the [previous list of reports](shared_pressure.md#5-projections-for-all-the-reported-losses). Use one report per failed P site. For a new failed extra-neighbor test at an R receipt w adjacent to predecessor z' (a P or active Q site), use a missing edge from w into Z and then the three-edge passage from w via z' and its own mark to B. This is price four. When a request already failed before testing competition, drop the requests of that failed site before testing the remaining competitions.

For the old reports at most one per mate pair costs \(4z\) retained reports, so at most \(8z\) in all. The new price-four reports are private off Z among themselves. Indeed different reporting sites use different predecessors with different own marks, since a P mark and a Q mark are different, P sites have distinct own marks, and two active Q sites cannot be mates. Each reported w chosen for the extra-site test has only its own P neighbor or only its own active Q neighbor of the tested type. In the same-site competition it has one of each, but the only active g there is chosen by that same site. Hence these reports cost at most \(2z\) additionally.

In fact the same thinning of one per mate pair covers both lists at once. To check intersections of the two lists, a new report using a P predecessor a only touches a and its own mark besides the private R site. If the old list tested that R site as a failed extra receipt it is the very same test, counted only once. A new report via an active Q predecessor v comes only from the indirect case at a nontrivial P component. That v has a as its only P neighbor and no other served neighbor. It cannot occur at a different reporter as a triangle's inactive site or a j, since both are inactive. Nor can its own mark be used at another active site, since its mate is inactive. Thus the only overlap to remove among all reports is within P mate pairs. The same two prices give at most \(8z\) reports before thinning.

Each report can cost at most two units. A nontrivial P component needs at most four, split into two per endpoint. All other isolated sites need only \(4/3\). Consequently
\[
                           4p\le3r+48z.                          \tag{5}
\]

## 6. Total and comparison

We have
\[
 \begin{aligned}
 u&=2p+\tfrac32q+r+z-b\le14p+13r+67z \\
  &\le94(r-p)+1363z ,
 \end{aligned}
\]
by (3) and \(p\le3(r-p)+48z\) from (5). Substituting this in the last display of [the deficit calculation](shared_pressure.md#5-projections-for-all-the-reported-losses) gives
\[
  3D(U)\le u-(r-p)+2(z-b)+6l
          \le \tfrac{93}{94}u+\tfrac{33}{2}z+10b+6d .
\]
Now \(z\le265b+5d\) gives (1), rounding the coefficients up. Apply this at \(U=V(G)-H\) as in [the high-vertex calculation](shared_pressure.md#1-actual-regions) to obtain (2). The denominator 412002 follows from \(94\cdot4383\).

These bounds do not assert that typical regions in a hypothetical minimum have enough boundary contacts to trigger a fixed expansion rate. In particular low-defect induced pieces, including patches almost entirely regular of degree three, remain eligible for further analysis.

[Local controls](shared_check.py) and [receipt](shared_check.txt) check all 54,701 assignments of P/Q mate pairs on the atlas graphs through order six and 240 seeded larger fixtures. For each accepted fixture the single added exterior label and literal mark paths exclude C4, C8 and C16. A second exterior leaf at each missing star position permits genuine reports. The checker assigns the charges, tests disjointness, traces every chosen price-four or price-eight report and checks a negative fixture whose forbidden price-sixteen cycle is unique. The fixtures represent residual data, with no global minimality claim. Run `python -B shared_check.py` here, optionally adding `--stress` for 1,700 larger fixtures.
