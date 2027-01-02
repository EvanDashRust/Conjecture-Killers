# Disjoint charges along many low routes

2 January 2027 UTC. This extends [MovingSlabs](MovingSlabs.md) to a packing of separated sites. The main issue is a common loss site lying in the failed tests for several routes. We use actual separations to charge common boundary sites at most twice in aggregate. No maximum-degree or volume input is needed.

## 1. Claim

Use exactly the data G,s,t,d,k,W,z of MovingSlabs §1. Let
\[
                  10^{18}(k+1)^2\le L\le\min(d,W)/100          \tag{1}
\]
be an integer. Any set of vertices of G at pairwise **G-distance greater than \(100L\)** has size
\[
             \boxed{\quad O\big(1+(1+d/L) z/L\big).\quad}     \tag{2}
\]
The constants are effective. The initial price cap \(d+k\) applies to one witness through each site. The maximum cost of a path in G can be much larger. As in MovingSlabs, the additional ordinary linear count allows a replacement of the left bound in (1) by a sufficiently large constant times \(k+1\), with the other constant fractions adjusted as in §8.

The result will be applied to all the labels of the outside owners at once. The input z counts low sites **in G**, even when their lost edges are all present in the original host.

## 2. A near-shortest reference

Use direction s to t or its reverse. Write \(h(v)=d_G(s,v)\), \(f(v)=d-d_G(v,t)\), so \(f\le h\le f+k\), and use \(A_i=\{h\le i\}, B_j=\{f\ge j\}\). On a fixed simple reference P from s to t of price at most \(d+k\), at index x both functions are in \([x-k,x]\). By MovingSlabs §2, for \(2\le j-i\le6L\) every proper simple crossing of these sides has price at most \(j-i+k\). Indeed \(W\ge100L\) supplies the same midpoint inequality throughout that range.

Write \(P(i,j)\) for the part of P from its **last** visit to \(A_i\) through its **first** visit to \(B_j\). The indices of the two visits lie in \([i,i+k]\) and \([j,j+k]\). We use the notation only when \(j-i>k+1\). A right exit from x starts at an interior site of \(P(i,j)\), ends in \(B_j\) and otherwise uses open-band sites, with no internal visit to **any** P site. Prefixing along the reference part shows that its cost is at most
\[
                                  j-x+2k .
\]
Its total excess over f displacement is at most \(2k\). In particular every point of it has \(h\ge f\ge x-3k\). A left exit from y to \(A_i\) in band \((i,J)\) has cost at most \(y-i+k\) and lies in \(h\le y+k\). Here the reference part from y to \(B_J\) has length at least \(J-y\).

The following slight extension will be useful. Suppose a path starts at \(A_i\), ends at \(P_y\) and between these ends misses \(A_i\) and P. If it misses \(B_J\), \(J-i\le6L,\ y<J\), and y is after the last \(A_i\) visit, the same cost and height bounds apply by the same suffix. An initial site on P in \(A_i\) is allowed.

Let \(b=\lfloor L/10^7\rfloor\). A right exit R from x in \((i,j)\) **protects** every position
\[
                         x+b\le y\le j-b .                     \tag{3}
\]
More precisely every just-described left approach from \(A_i\) to that site, even in a larger band ending at \(J\ge j\) through \(i+6L\), hits one of the first \(2k\) sites of R after its start. Call these its guard sites. The approach misses \(B_j\) because \(h\le y+k<j\). If disjoint, the reversed P section gives a crossing of cost at least \(j-i+2(y-x)-k>j-i+k\). Otherwise its first hit in R order is internal. Reversing the R prefix to x as in MovingSlabs §4 gives a crossing with at most k excess over f displacement, whereas the reversed piece of length n alone contributes at least \(2n-2k\). Thus \(n\le2k\). Its initial side contact cannot interfere with the P portion from x, since x was after the last \(A_i\) visit.

## 3. A failed band on each route

From the proposed packing drop at most two sites with \(h\le5L\) or \(h\ge d-5L\). Each group lies in a ball of radius \(5L+k\) about one pole. Group the others into bins of h width L. For each remaining site v fix one simple terminal route P through v of cost at most \(d+k\). Start with the band of length L having lower index \(i_0=h(v)-\lfloor L/2\rfloor\), and upper \(j_0=i_0+L\).

At any tested band \((i,J)\), \(L/1000\le l=J-i\le L\), take a maximal-size vertex-disjoint family of paths from the interior sites of \(P(i,J)\) to \(A_i\cup B_J\). A failure is a size less than \(l/100\). At failure take a cut S of fewer than \(l/100\) sites meeting every such path, by Menger, counting endpoint capacities. Otherwise trim each member at its first side hit and the last interior rail site before that hit. At most \(2k+2\) members may need removal to avoid the other P sites in the open band. Indeed the additional open P visits are confined to indices between i and \(i+k\) or J and \(J+k\). All remaining paths are actual left and right exits.

At the initial band, if there is no failure, choose the direction with a larger right list, at least \(L/300\) exits. Upon reversal replace \((i_0,j_0)\) by \((d-j_0,d-i_0)\), so the two sides interchange, and use h,f in the new direction. The price index of v on its own reference lies within \(L/2+k+1\) of both initial boundaries. At an initial failure keep the forward direction.

Here are the propagation details for a nonfailed start. From the full band choose one right exit with
\[
                         i+L/1000\le x\le j-L/1000 .
\]
Reset \(i'=x-4k-1\), retaining the upper j. This increases i, leaves length at least \(L/1000\), and the exit misses \(A_{i'}\) by §2. Also x is after the last \(A_{i'}\) visit and before the first \(B_j\) visit. Start a list of right exits at the new fixed left boundary, beginning with this one. Their intervals (3) cover \([i'+2b,j-b]\).

Write i for the current fixed left boundary. Advance from j to \(J=\min(d,i+L,j+b)\). Stop on failure at \((i,J)\). Otherwise at most
\[
                    4b+3k+4+2k\,(2\cdot10^7)
\]
of the disjoint exits can be left exits, by (3) and the number of positions outside the covered interval. Up to \(2b\) positions precede it, and up to \(2b+k+1\) follow at the enlarged upper end. There are at most \(2\cdot10^7\) retained exits in one fixed-left stage, since the advance is b except at the last step. Including the earlier P-visit loss, at least \((J-i)/200\) disjoint right exits remain. These bounds follow from (1), \(b\le L/10^7,\ J-i\ge L/1000\). At \(J=d\) this would contradict the single terminal site. Otherwise one can extend the list by a right exit starting at \(x\le j-4b\), since fewer than \(5b+k+2\) possible starts are later. This preserves the covering through \(J-b\). On reaching full length L reset as above with a middle right exit (also meeting the bound on x), and continue. The upper boundary can only move right, so some band fails.

For later use keep two facts about a failed band of upper index J.

* In a noninitial failure, the intervals (3) of the **last fixed-left stage alone** cover \([i+2b,J-2b]\). Put their guard sites into a set D. This uses at most \(4\cdot10^7 k\le b\) sites. At an initial failure put \(D=\varnothing\).
* Over the **history**, every position from \(j_0\) through \(J-2b\) is protected (if this interval is nonempty). Indeed the initial exit covers through \(j_0-b\). At each full-length reset the already covered positions are still historically protected. Every protecting exit has its own lower index at least \(i_0\) and starts at least b before the position being protected. All exits used in the last list start at most \(J-4b\), including the initial one at a reset.

The history need not be a family of disjoint paths. Only the last list contributes guard sites to the charge.

## 4. A second reference cannot reach the protected part

Subdivide each initial bin by orientation and by bins of length b for the final **upper** index J. Consider one such group of references. Their initial bands are at nearly the same height, and any two failed upper indices differ by at most b. The starting sites are still at pairwise distance greater than \(100L\). Use a prime for another member of the group. In the chosen direction, initial h coordinates vary in a range of length at most \(L+k\), also for the reversed group. Whenever
\[
                      i_0-3L\le x\le j_0+3L,
\]
one has \(d_G(P_x,P')>4L\) (use only existing positions). Otherwise the near-shortest inequalities in §2 put a meeting site on \(P'\) within \(12L\) index steps of its own starting site \(v'\) and \(P_x\) within \(5L\) of v. This contradicts the original separation. Here and below a prime on a P refers to the **other whole route**, not a different tail of P.

In fact throughout the longer range
\[
             i_0-3L\le y\le J-3b \quad\Longrightarrow\quad
                                  d_G(P_y,P')>2k .              \tag{6}
\]
Otherwise use the first such failure y in P order. By the initial clearance \(y>j_0+3L\). Use a historical exit protecting y, with lower index u, upper j and start x as in (3). Append a path of length through \(2k\) to \(P_y\) from a suitable prefix of \(P'\) starting at s. The entire walk has \(h\le y+4k\), since the index on the other reference of a site within \(2k\) of \(P_y\) is at most \(y+3k\). Stop at the first P hit of index at least \(i_0\). Its index w is between y and \(y+5k\): a hit on either the other reference or the added short tail is within \(2k\) of that other reference. Trim the walk after its last \(A_u\) hit, and erase loops. No earlier P hit can remain internally, since all P sites before \(i_0\) belong to \(A_u\).

The resulting left approach misses \(B_j\) since \(j\ge y+b\). In §2's first-hit proof we need just \(w-x> k\) and that the left path misses \(B_j\); these hold as \(x\le y-b,\ w\le y+5k<j\). It must meet the guard of the historical exit. This hit cannot lie on the added short tail, since every guard site lies within \(2k\) of \(P_x\), and the h separation between \(P_x\) and \(P_y\) is at least \(b-k\). Thus \(d_G(P_x,P')\le2k\) with \(i_0\le x<y\), contradicting first failure. This proves (6). In particular the last guard set D misses every other reference in the group.

## 5. No connection missing the paid guards

At the failing band \((i,J)\) designate as central the P positions
\[
                              i+10b\le y\le J-10b .             \tag{7}
\]
Take any other route \(P'\) in this group and any of its positions \(u\le J-5b\). We claim there cannot be a path from \(P'_u\) to a central \(P_y\) satisfying all three conditions:

* its open part misses both rails and the path misses D,
* all sites along it have h between \(J-2L\) and \(J+2b\),
* it misses t.

The height allowance is for paths in the **union** of two failed regions of this group. The start cannot be an end of the other route coinciding with \(P_y\), by (6). A prefix of \(P'\) through u has no P visits in the range \([i_0-3L,J-3b]\) by (6), and cannot meet a later P site by its h bound. This prefix misses D.

Concatenate the prefix with the alleged path. For a noninitial failure take its last \(A_i\) visit and erase loops from there. This gives an approach to the central \(P_y\) internally missing P since the early P sites lie in \(A_i\). Use the larger band of upper index \(J^*=\min(d,J+3b)\). The approach misses that upper side by its h bound or because it misses t. The final reference subarc to \(B_{J^*}\) gives the cost bound of §2. A last-list exit protects y by the final covering in §3. The approach must hit D, impossible.

For an initial failure the same argument uses lower index \(u_0=i_0-2L\), which is positive by the starting clearances. The alleged connection itself stays strictly above this lower side because \(J=i_0+L\). Thus the last lower hit is on \(P'\). Early P sites below \(i_0-3L\) have already been removed. The remaining approach after loop erasure has length at most \(y-u_0+k<4L\) by the same larger-band cap. This violates the initial clearance. In both arguments \(J^*\) minus the chosen lower index is at most \(6L\).

## 6. Keeping all the ordinary stars, once

Within the current group form one set V from **all** reference sites, **all** their cuts S and **all** last-list guard sets D. For each reference take its central positions outside its own S as sources. Each is in the interior of \(P(i,J)\). These source sets are disjoint by (6). Keep all components of \(G-V\) adjacent to one or more of those sources for that reference. Every such component lies in the open band \((i,J)\), since otherwise there would be a path to a side missing S. It cannot be kept for two different references: the path joining their two central sources through it would violate §5. Its endpoints are also separated from the other reference by (6), and it misses the paid guards.

For each reference form a test U with

* its sources and all those kept components, and **every edge incident to any of them**, including the other ends,
* the entire piece \(P(i^-,J^+)\), with \(i^-=\max(0,i-1)\), \(J^+=\min(d,J+1)\).

The incident-edge rule does not add all edges incident to a newly included boundary endpoint. These tests are connected. The induced degree of every source and every kept open site is its full G degree. All sites introduced by the first rule satisfy \(h\ge i,\ f\le J\). Thus only the two specified endpoints can be on the sides of the enlarged band. If a boundary remains at an original pole there is just one actual site there. Every path between those endpoints has length in \([J^+-i^-,J^+-i^-+k]\), by §2. The length bound uses the actual enlarged-band test even when some restored sites are on a rail. No simple path is extended through an already visited one of its own sites.

Here is the count of possible low sites across U. Let \(l=J-i\) locally and let \(H=\sum l\) over the group. Source sites and kept ordinary sites contribute at most z **in total**. All other sites in a test are covered by the following lists.

1. The local S and D, and sites of its own P outside (7) that are in the test. These cost at most \(l/100+b+20b+3k+8\). Indeed all its restored P indices are between i and \(J+k\), apart from at most \(2k+4\) further sites at the two enlarged boundaries. Central sites on P not in S are already sources.
2. A site v of V used at such a boundary but outside **that reference's** P, S and D. It is reached from a source by an edge or by a path with interior in one kept component. Such a site can occur on list 2 of at most one reference. If on two, join the two sources through v by the two paths and erase loops. The interiors miss both P lists and guard sets, since v is on neither local list. The height is between \(J-2L\) and \(J+2b\), by the adjacent upper bins, membership in the two open bands and the one-edge allowances at v. The path cannot meet t, which is on both rails. The starting point on the other rail has index at most \(J-5b\) in view of (7). This contradicts §5.

The **size of the union** in list 2 is also controlled. Besides the cuts and guards from all references, its only possible sites are on another rail \(P'\). If v occurs there at \(u\le J-5b\), the single path to v from its source contradicts §5. The condition on its h values follows from the current band. Also v cannot equal t since v is not on the current P. Thus \(u>J-5b\), and \(u\le J+2k\) by \(f(v)\le J\). Since \(|J'-J|\le b\), these sites are among at most \(8b+4k+4\) indices per providing reference. Multiple membership in collective guard lists can only lower this union count.

Consequently list 2 over the whole group costs at most \(\sum(l/100+b+8b+4k+4)\). The total low count on all the tests is at most
\[
                         z+ H/25,                              \tag{8}
\]
using \(l\ge L/1000\) and (1). This is a payment for distinct boundary sites in each test; a high site carrying many actual incidences is handled by (8). In particular we did not assume that the full low vertices could all be found close to their own reference in G distance.

## 7. Packing conclusion

By [SpreadCount](SpreadCount.md), summing the individual bounds on U gives
\[
                   H\le 128(k+1)^2\,\#\{\text{references}\}
                                    +5(z+H/25).
\]
We may replace z in (8) and this last inequality by the number \(z_*\) of G-low sites in the height interval
\[
                          [J_*-L-b,\ J_*+2b]
\]
with \(J_*\) the first index of the group's final bin. Indeed every source and every kept component lies in its open band, hence all its h values are between i and \(J+k\). The other two lists were charged in full without using z. Under (1) this proves \(H\le7z_*\), hence at most \(7000z_*/L\) references in that group.

For a fixed initial height bin and orientation each low site contributes to at most \(6+\lceil L/b\rceil\) final bins. This is an absolute constant, even if d is very large relative to L. There are at most \(2(2+d/L)\) initial-bin and direction choices. Summing and adding the two initial endpoint exceptions proves (2).

## 8. Constants with the ordinary linear estimate

If using the additional \(m\le C_*(1+k+z)\) estimate from MovingSlabs §7, fix \(C_*\ge1\). One may replace \(1/100\) in the failure test by \(\delta=1/(100 C_*)\), the reset margin \(1/1000\) by \(\delta/10\), and \(b/L\) by \(\delta^2/1000\) with b rounded down. In §3 the successful list retains at least \(\delta l/2\) exits on the chosen side (use \(\delta l/3\) at the initial orientation), since \(5b\) is smaller than \(\delta l/4\) at \(l\ge \delta L/10\). All constants involving \(k+1\) are absorbed by taking \(L/(k+1)\) sufficiently large depending only on \(C_*\). The two lists in §6 then cost at most \(4\delta H\), which is absorbable. No asymptotic statement with a coefficient moving with the test size is used.
