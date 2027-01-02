# A linear repair budget to put old vertices in one 3-connected torso

2 January 2027 UTC. For [short marked returns](radial_affordable_ears.md) the repair budget before making a torso was \(Z^3\Lambda\). The old vertices alone can be protected at cost \(3Z\Lambda\). The graph used to choose the repairs lives on those old vertices and each selected edge comes from a short path. We do not need distinct interiors for the chosen lifts. The elementary graph input is the [scan-first certificate of Cheriyan, Kao and Thurimella](https://epubs.siam.org/doi/10.1137/0222013). We give the particular proof we use, including arbitrary disconnected residual graphs.

## 1. A cheap certificate

In a finite undirected simple graph F on v vertices mark and scan as follows. Start with no marked sites. Scan a marked unscanned site, or first mark an arbitrary unmarked site when no scan is possible. At a scan mark **all** unmarked neighbors and retain the edges to them. Stop when all vertices have been scanned. This gives a spanning forest with one tree per component, since the marking from one start cannot end before its component is entirely scanned.

Take k successive such forests, each time removing just the retained edges before the next forest. Their union C has at most \(k(v-1)\) edges at \(v\ge1\). After removing **any** set S of fewer than k vertices, C and F have exactly the same connectivity on all remaining sites.
Induct on k, with the empty deletion immediate. At \(k>1\) and nonempty S take its first scanned site x in the first forest T. Every neighbor of x in \(F-E(T)\) had already been marked before that scan. Each is linked to its tree root through earlier scanned sites only, apart from the neighbor itself. Therefore all these neighbors **outside S** are connected in \(T-S\) if any. This holds also if x initiated its component, when no such neighbors exist.

An edge surviving S outside T has its ends joined in the later forests avoiding \(S-\{x\}\), by induction. Take a simple joining path. If it uses x, replace the two incident steps by a path in \(T-S\) between those two neighbors. The resulting walk avoids S and proves connectivity. Edges of T surviving S need no repair. This proves the claim at every k.

## 2. Application to physical supports

Take a 2-connected subgraph H of an ordinary 3-connected graph T, with \(v=|V(H)|\ge4\), and an integer \(\Lambda\ge1\). Build F on the actual H sites by retaining H and adding an edge xy for each pair joined by a simple path in T of length at most \(\Lambda\) with all internal sites outside H. Use open paths and permit a single edge.

If F is 3-connected use §1 with \(k=3\), keep H, and add a realizing path per selected edge outside H. Let J be the union in T. Then
\[
              |E(J)|\le |E(H)|+3(v-1)\Lambda .                  \tag{1}
\]
Any two H vertices remain connected in J after the deletion of any two **other** vertices anywhere. If both losses are on H, lift the surviving certificate path edge by edge. The lifts avoid both losses. Their overlaps do not hurt connectivity. If at most one site of H was lost, H itself suffices.
Otherwise F has a separating pair \(\{a,b\}\) of H sites. **Each** component of \(H-\{a,b\}\) must have a neighbor at both a and b by 2-connectivity. Choose two of these components lying in different components of \(F-\{a,b\}\). At either deleted site take one actual H neighbor in each of the chosen components. They are connected in \(T-\{a,b\}\), but their distance there is **greater than \(\Lambda\)**. Indeed a shorter or equal route, split at all successive H visits, would give a walk in \(F-\{a,b\}\). There is no lower restriction on \(\Lambda\) in terms of the size of H. The graph F was used only for these connection tests.

## 3. Marked returns

Take the data of [the short marked-ear test](radial_affordable_ears.md#1-statement-on-the-unweighted-skeleton) including its marked route premise, \(m\le U/20\), k, \(t,l\), \(Z=2l+20kt+10\), and set instead
\[
                    \Lambda=\lfloor U/(100Z)\rfloor\ge1 .
\]
Run its bin proof with \(12k+1\) ordered ears and the two rail portions at every selected pair of bins. The constructed H has at most Z edges, hence at most Z vertices. If J in (1) exists its cost is at most \(U/100+3U/100<U/20\). The [torso reduction and marked cycle](radial_affordable_ears.md#3-paying-for-the-marked-path-or-producing-the-deletion) apply unchanged. The paths in (1) make the old sites inseparable, then the torso suppressions use only one genuine bypass per eliminated part. In particular they do not treat intersecting paths of the certificate as independent substitutes for edges of a projected cycle. They yield too many marks on a short terminal path.
Thus for N packed marked ears we have
\[
              N\ll (k^3(m/l+k)+Zj)\ln(2m),                     \tag{2}
\]
where j counts a disjoint family of actual H with the displayed two-site failure in T. The capital N in (2) is the packing size only. The numerical one-defect comparison is not used until physical prices and rates are imposed.

At a genuine [rigid occurrence](radial_affordable_rigid.md), retain the same physical rises and price budget R for short transits. For either removed pole in each failure, choose the two H neighbors just proved to be far, and lift their incident edges at true minimum, at cost at most R each. There are two actual neighbors in X of that pole, connected after deleting both poles, at distance
\[
                                    >\Lambda-2R .
\]
Indeed extend a putative shorter connection along the two lifts toward their surviving H neighbors, erase loops and project to T as in [the original lifting argument](radial_affordable_ears.md#5-actual-returns-on-the-exposed-skeleton). The lifted graph no longer needs a debit of \(2Z\) to reach the starts. Distinct H have disjoint supports at the given occurrence because the actual lifted links are disjoint off their poles.

## 4. A lower volume exponent at a dense packing

Apply this at bounded original damage on an [affordable route](radial_affordable_descent.md#2-at-one-current-scale) with
\[
              m\asymp d^{1-\beta},\quad k,R,r=d^{o(1)},\quad
              U=\lfloor d/(4R)\rfloor,\quad t=\lceil d^\beta\rceil
\]
at any fixed \(0<\beta<1/2\) and \(d\ge n^{a'}\) for fixed \(a'>0\). Here r is the protected cycle price scale. If \(N\gtrsim m/t\) on this route, take \(l=\lceil t k^4\ln^3(2m)\rceil\). The first term of (2) is \(o(m/t)\) since \(k^3\ln(2m)=d^{o(1)}\) and \(m/t\gtrsim d^{1-2\beta}\). Thus
\[
             Z=d^{\beta+o(1)},\qquad
             j\ge m d^{-2\beta-o(1)},\qquad
             \Lambda=d^{1-\beta-o(1)} .
\]
This gives a charge for the simultaneous **physical** supports of diameter at most ZR. The [moving deletion test](radial_moving_hubs.md#1-the-count) applies since \(ZR\ln(2n)=o(\Lambda)\). Hence at any of its available \(2<q<1+p\),
\[
                     \boxed{n\ge m\,d^{q-(q+2)\beta-o(1)}.}    \tag{3}
\]
The count (2) also applies for larger Z still satisfying \(100Z\le U\), but the direct moving-deletion transfer here needs the indicated small diameters.

## 5. Consecutive groups in decreasing layers

There is a further strengthening when the packing size N is known. Suppose
\[
       m\le U/20,\qquad m+(2k+1)t\le U,\qquad
                          N\ge 1000 k^3\lceil\log_2(2m)\rceil .
\]
Write \(L=\lceil\log_2(2m)\rceil\). Then one can take
\[
         \boxed{j\gtrsim N/(k^2 L),\qquad
               Z=O(k^2 L(m/N+t))}
\]
in the preceding conclusion, still with \(\Lambda=\lfloor U/(100Z)\rfloor\) if this is positive. There is no need to match bins.

Use the bisection of [the earlier counting proof](radial_affordable_ears.md#4-counting-the-packing). Assign each packed ear at its first separation. One depth carries at least \(N/L\) ears and fewer than k of its cells are used. Inside any cell the increasing left-tip order of the ears cannot have a subsequence of \(2k+1\) increasing right tips. The simple alternating weave going from left to right would give too many marks within U. Partition the ears into at most \(2k\) layers by the maximum length of an increasing subsequence ending at each ear. In each layer the right tips strictly decrease. The tips are all distinct.

Keeping one most numerous layer **in each cell** gives at least \(N/(2kL)\) ears. Divide each selected layer in order into consecutive groups of \(12k+1\), dropping a possible incomplete final group. Fewer than \(13k^2\) ears are lost, leaving a positive fraction of \(N/(kL)\). Each group yields a 2-connected H using its two minimal tip intervals on P and its complete ears. Those two intervals are disjoint from the tip intervals of every other group, even within the same cell, by the decreasing order. Thus the different H are vertex-disjoint.
The sum of all their edge counts is at most \(m+Nt\). Taking the smaller half in size gives the asserted uniform bound for Z. For example take \(Z=\lceil 500 k^2 L(m/N+t)\rceil\). This already pays for the full ladder at every retained group. Its zigzag uses all \(12k+1\) ears, in one simple path, by the strict opposite orders. The remainder of §§2–3 works without a common bin length.

In particular at the scales of §4 if \(N\gtrsim m/t\), (3) improves to
\[
                 n\ge m\,d^{q-(q+1)\beta-o(1)} .
\]
And if \(N=m\,d^{-o(1)}\), then \(j\ge m\,d^{-o(1)}\), \(Z=d^{\beta+o(1)}\), and
\[
                 n\ge m\,d^{q(1-\beta)-o(1)} .                 \tag{4}
\]
The latter is the relevant strength for the [simultaneous residual argument](ear_residual_cover.md).
[Finite tests](ear_residual_check.py) on all 1,251 atlas graphs of orders two to seven include 34,409 comparisons of the surviving connected parts. Synthetic torso tests include shared ordinary vertices of the added lifts. [Receipt](ear_residual_check.txt).
