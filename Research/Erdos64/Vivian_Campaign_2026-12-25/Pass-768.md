# Pass 768 — Compensated radial transport on annular geodesics

1 January 2027 UTC. **Open.** [Pass 767](Pass-767.md) charges a change of branch palette on a path outside a sphere to omitted records, which at the root of a two-layer band are actual outward-layer vertices. A path with small depth variation has additional records available at the elevated sites. Here is an exact way to use them: compensate the path index by its depth displacement, and follow injective branch-label transport chains. The depth variation causes a sharp, non-repeated loss of coordinate sites. This improves the geometric charge for geodesics and is independent of graph order and maximum degree.

## 1. Valleys have clean tree access (a real-geodesic premise)

Fix a root o and a genuine BFS tree T of a simple dyadic-free G. Let \(P=(v_0,\ldots,v_{n-1})\) be a simple shortest path in the induced annulus on depths from r to r+w, with \(r\ge1\), \(w\ge0\). A shortest path of G lying in this annulus is also allowed. Write \(w_i=\operatorname{dist}_G(o,v_i)-r\), so \(0\le w_i\le w\) and consecutive \(w_i\)'s differ by at most one.

Call i a **valley record** if neither of its existing neighbors on P is at a smaller depth. In particular any index with \(w_i=0\) is a valley. For a valley, its actual T route toward o avoids P after leaving \(v_i\). Indeed, if such a strictly descending route first hits another P vertex \(v_j\), the segment toward \(v_j\) lies entirely between the two endpoint depths, hence inside the induced annulus. Its length is exactly the decrease in depth. Annular geodesicity implies
\[
               |i-j|\le w_i-w_j\le |i-j|.
\]
Equality means the whole intervening P interval is strictly descending in that direction, contradicting the valley premise. After leaving the annulus toward o, the tree route cannot hit any P site either. This is why geodesicity in the actual annulus suffices; we make no such assertion for arbitrary nonshortest paths.

Fix an ancestor z at depth \(r-h\), \(1\le h\le r\). A record is eligible if it is a valley and descends from z. Label it by its actual child of z in T. At h=r, z=o and every valley is eligible. Introduce the compensated integer coordinates
\[
                \tau_i=i-w_i,\qquad \sigma_i=i+w_i .
\]
Both are nondecreasing along P, with increments in \(\{0,1,2\}\). Each is injective on valley indices: if \(\tau_i=\tau_j\) for i<j, every intervening depth step must increase by one, so j could not be a valley. If \(\sigma_i=\sigma_j\), every intervening step decreases and i cannot be a valley. Thus both are injective on eligible records.

For an eligible pair i<j with different child labels, the genuine T connection has length \(2h+w_i+w_j\) and splits at exactly z. By the valley property its interior is off P. It and the real P interval form a simple cycle of physical length
\[
              j-i+w_i+w_j+2h=\sigma_j-\tau_i+2h.
\]
Therefore for any dyadic D with \(b=D-2h>2w\), the rule
\[
 \boxed{\ \sigma_j=\tau_i+b,\quad i,j\text{ eligible}
                 \ \Longrightarrow\ \lambda_i=\lambda_j\ }       \tag{1}
\]
holds. The inequality b>2w ensures j>i automatically. No extrapolation of a weighted path into a cycle is involved; the two compensation terms are exactly the additional physical ascending edge lengths.

## 2. Exact coordinate loss and disjoint transport chains

Let e be the number of ineligible indices on P (nonvalleys, and for a lower z also other-ancestor valleys). The full integer coordinate ranges of sigma and tau are respectively
\[
   [w_0,n-1+w_{n-1}],\qquad [-w_0,n-1-w_{n-1}].
\]
Since eligible coordinates are injective there are exactly
\[
 \boxed{M_\sigma=e+w_{n-1}-w_0,\qquad
        M_\tau=e+w_0-w_{n-1}}                                  \tag{2}
\]
missing eligible integer slots in those ranges. Their sum is exactly 2e, not an unbounded cost per visited path vertex. At the top ancestor, every index with \(w_i=0\) is eligible. If q counts actual outward sites on P (those with \(w_i>0\)), then \(e\le q\). In particular if both ends are on the base sphere, \(M_\sigma=M_\tau=e\le q\). For an arbitrary endpoint depth the correction is precisely the signed difference of endpoint heights.

For one shift b of (1), define partial transport F: an eligible index i has successor j if \(\sigma_j=\tau_i+b\) is occupied by an eligible record. It is both single-valued and injective, because both coordinate maps are injective. Its edges run strictly forward with physical index jump
\[
                    b-2w\le j-i\le b .
\]
Every transport component is a directed chain, and the actual child label is constant along each chain by (1).

Consider integers L,m≥1 with \(L\le b-2w\), and a consecutive starting window of L indices \([a,a+L-1]\). Assume P extends far enough to include the target window
\[
                    J=[a+m(b-2w),\,a+mb+L-1].
\]
Start transport chains from all correctly A-labelled eligible sites in the initial window. As any chain edge advances at least \(b-2w\ge L\), no two of these starts can be on the same chain. Hence their chains are disjoint everywhere. After m steps any survivor lies in J, by the lower and upper jump bounds. Any failure before step m is an unoccupied sigma-slot inside the full sigma range: that requested coordinate is larger than the current sigma (because b>2w), and is at most \(a+mb+L-1\le n-1\). Those failed slots are all distinct across chains by injectivity of tau.

Suppose most of J is expected to belong to a different actual child B. Let E_L count all incorrect or ineligible indices in the initial A-window, and E_R count the incorrect or ineligible indices in J relative to B. Every surviving A-labelled chain ends in an actual error of the target, with distinct endpoints across chains. Thus
\[
                 \boxed{L-E_L-E_R \le M_\sigma.}                 \tag{3}
\]
At top height h=r, combining with (2) proves
\[
                 \boxed{q\ge L-E_L-E_R-w_{n-1}+w_0.}           \tag{4}
\]
For an annular route with both endpoints on its base sphere, no end correction remains. Every item charged to q is a distinct actual vertex at larger depth. In a family of mutually vertex-disjoint annular geodesics, their respective charges add. The target has a width increase of exactly \(2wm\); this is a genuine allowed transport drift, not an assumption that the physical route advances by a constant index shift when it changes depth.

Thus a nearly flat but nonconstant-depth annular route cannot repeatedly transport a large correct palette into a different mostly correct palette without spending actual outward-layer sites (or actual label errors). Unlike the fixed-index shift in Pass 767, this permits arbitrarily many transport steps and retains eligible elevated valleys rather than discarding every elevated vertex.

A local one-step version is useful even without base-sphere endpoints. In two intervals of L indices at starts a and a+b, the tau coordinates of the first and the sigma coordinates of the second minus b fall in a common interval of L slots, losing at most w indices at either end. If all but E_L,E_R sites respectively are eligible with differing expected labels A,B, then intersection would contradict (1), so
\[
                              E_L+E_R\ge L-2w.                 \tag{5}
\]
This is a necessary two-window toll and can be applied with L≤b where the two real intervals are disjoint.

## 3. Compensated two-block exact cycle spectrum

The stable-block capture of Pass 767 also extends to a changing-depth route.

Take two vertex-disjoint contiguous blocks I and J of P. Let A,B be actual incomparable subtrees of T above the base sphere. We use only valley records descending from the named subtrees. Suppose all selected A-records in I and J have a common cross-block last-common-ancestor height h_A relative to sphere r, and all selected B-records have stable cross-block height h_B. This is an explicit genuine ancestry premise, with \(H=h_A+h_B\), not inferred merely from the palette.

Fix a dyadic period s≥2 and track residues \(0\le a<b<s\), \(\Delta=b-a\). In a block choose a consecutive integer coordinate window of length sN (same common window for both tau and sigma within that block). A positive-orientation segment uses a correct A-record with tau coordinate in residue a and a correct B-record with sigma in residue b. Missing coordinates or incorrect labels count as track errors; let their total be \(E^+\). For a reverse-orientation segment use B in tau residue b and A in sigma residue a, with its own error total \(E^-\).

For the positive orientation and any integer \(j\ge0\), the desired compensated gap is \(\alpha+s j=\Delta+s j\). There are N−j possible slot starts, of which at most \(E^+\) can be spoiled. In reverse orientation the gap is \(\alpha+s j=s-\Delta+s j\), with N−j−1 candidates, at most \(E^-\) spoiled. Thus, writing
\[
 \ell=\max\{0,\lfloor(2w-\alpha)/s\rfloor+1\},\qquad
 K=\begin{cases}N-1-E^+&\text{positive},\\ N-2-E^-&\text{reverse},\end{cases}
\]
every step \(j\in[\ell,K]\) is attainable as an actual ordered segment \(v_i,\ldots,v_j\) of the block with compensated gap \(\sigma_{\rm end}-\tau_{\rm start}=\alpha+s j\). The lower trimming at \(\ell\) ensures the gap exceeds 2w, so the actual original path index order is positive, not just its coordinate order. Empty ranges produce no assertion.

Select one of the two orientations independently in each block I,J, with their respective values \(\alpha,\ell,K\). Join the two A ends and the two B ends by actual tree paths through their stable LCAs. The valley property ensures no such connection meets P elsewhere, including portions of it above the base sphere. The two tree connections are disjoint by the actual incomparable A,B-subtrees. Consequently the two P segments and their tree connections realize exactly the following simple-cycle length interval:
\[
 L_*+s j,\quad 0\le j\le (K_I-\ell_I)+(K_J-\ell_J),\qquad
 L_*=2H+\alpha_I+\alpha_J+s(\ell_I+\ell_J).
\]
The compensation weights are the actual depth corrections of the four physical endpoints, each counted once. If \(s\mid L_*\) and the displayed maximum j is at least \(L_*/s-1\), a dyadic occurs, as the next dyadic at or above an integer m is at most \(2m-1\) and s is a power of two. This is an exact compensated-band capture with a bounded end loss from the annular width. It retains elevated valley sites that the flat-layer version of Pass 767 discards.

No claim is made that all stalled balls have the requisite stable actual LCAs. The new conclusions specify a physical transport-or-outward-cost mechanism, and a genuine cycle capture when the nearby preserved palettes supply stable cross-block ancestries. Both can be checked on paths chosen as shortest routes *within* the annulus, rather than insisting that the whole ambient graph has no shorter route dipping below it.

## 4. Controls and status

[Control](check_pass_768.js), [receipt](check_pass_768.txt). Native deterministic controls verify 6,000 exact coordinate-loss ledgers on height walks, 3,710 transport window cases with more than six thousand distinct started chains, and more than half a million compensated dense-gap choices. These support indexing and accounting only; the written graph-theoretic deductions are independent of the finite test ranges.

The P16 genuine compact-contact price theorem of Pass 766 is unchanged, as are the thirteen endpoint-normalized P5 residual radius-six supports. The unrestricted expansion theorem remains open: next task is extracting many such annular shortest routes or stable ancestry palettes from arbitrary long banks in stalled balls, rather than assuming their presence. Native Dot compute only.
