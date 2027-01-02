# Pass 895 — Leviathan: tunable side-fusion comparison and nonadditive switched-route gap repair

Pass 894 eliminated an anchored parity-annulus receiver branch, but paid the *sum* of its per-band upper headrooms and assumed a common power at all four labels of every band. The switched exterior witness can instead be repaired from the actual endpoint-fixed sum-menu. Its largest missing interval is controlled by a **single** actual band gap or by a two-band lane-switch span separation after subtracting all other actual widths. Together with a choice of one or two repair vertices per seam, this removes the forced-power and parity assumptions from exterior repair. The local band witnesses must still be excluded, as in Pass 894 or by their exact signatures.

## 1. Two full-degree seam replacements with identical local spectra

Use q≥3 actual ordered matching seams in G, with four distinct old endpoints at each seam (two on each side). After deleting an actual bank batch J, choose independently at each seam one of:
* **Fused:** remove its two original real edges; join all four endpoint incidences to one new degree-four hub. One new vertex, a full crossing uses two edges rather than the original one, gain one.
* **Side-split:** remove both real edges; join the two old endpoints on each side to their own new vertex, then join these two new vertices by an actual edge. Both new sites are cubic. Two new vertices, a full crossing uses three edges, gain two.

All old degrees stay exact, the new vertices are full and at most the original defect remains. No same-side duplicate label is allowed, precisely the real matching-seam guard. Each interface is a singleton hub or a single actual bridge between two side hubs. Every new simple cycle is either within one actual band with its two boundary side hubs, or crosses the full cyclic band list once. A simple cycle cannot cross an interface twice (it would revisit a fused hub or a side-split bridge). The *local* band cycle spectra are identical for all the choices: the new incident edges of each band always go to a common boundary site at each end, and its local cycles never use the side-split bridge. Thus one checks the same two actual local alternatives of Pass 892 (a same-side path of length D−2, or two disjoint cross paths of total length D−4), plus old internal cycles, for all replacements. In the wrap band apply the same real signature, not a presumed parity guard.

With s side-splits, the total new order contribution and crossing price increment are both
$$\rho=q+s,\quad q\le\rho\le2q.$$
Every such integer is attainable by an independent actual choice of interfaces. The new order is N−w_J+ρ, strictly smaller if ρ<w_J. This decouples the number of actual usable seams q from the price compensation ρ; one need not find A_J+K²+1 seams to spend that amount of actual deleted bank price. It also permits a reserve on *both* sides of ρ. No extra defect is needed.

## 2. Exact lane-state route menu, without parity or common powers

Fix a particular full crossing of the modified physical ring and retain its actual wrap-band path and its old boundary-label choices. The original matching seam at each end fixes the required terminal lane state of the interior chain. There are m=q−1 actual intermediate bands between the q real seams. For band i, write
$$P_i(a,b),\quad a,b\in\{0,1\},$$
for the actual simple path menu in this band from the specified incoming lane to the specified outgoing lane, with the actual label names transferred across the real original seam matching. A zero path is allowed only when the two labels coincide physically. Assume all four menus are nonempty. This is an explicit connectivity guard, not a consequence of the seam count. Different bands have disjoint old interiors, so any actual selection of one path per band with compatible lane states lifts to one simple whole interior passage. This is not a statement about two independent paths within one band.

Let the fixed first and last lane states be e,f. For a full state vector x=(e,x_1,...,x_{m-1},f), define its genuine sum-menu
$$T_x=\sum_{i=1}^{m} P_i(x_{i-1},x_i),$$
where the sum is the finite integer Minkowski sum. The actual endpoint-fixed route-menu in the original unswitched bands is exactly
$$T_{ef}=\bigcup_x T_x.$$
Let L_{ef}=min T_ef, U_{ef}=max T_ef. These extrema are exactly computed by ordinary two-state min-plus and max-plus recurrences, separately; we do not assume the same state sequence realizes both.

The switched price p in the modified full crossing is the sum of its chosen intermediate-band paths, with possibly mismatched contact labels at any seam. It lies within
$$L_{\rm sw}=\sum_i\min_{a,b}\min P_i(a,b),\qquad
U_{\rm sw}=\sum_i\max_{a,b}\max P_i(a,b).$$
All link prices are separated from these band-only sums. Reconstructing any original route t∈T_ef while keeping the same actual wrap path changes the total new-vs-old retained cycle price by precisely ρ+p−t. The problem is now to find one such real t whose correction is attained in the deleted batch.

## 3. Nonadditive adjacent-gap bound

For a nonempty finite integer menu A let γ(A) be its largest adjacent gap (zero for a singleton). A fundamental elementary inequality is
$$\gamma(A_1+\cdots+A_k)\le\max_i\gamma(A_i).$$
Indeed if v is an attained sum below the total maximum, take any one representation of v. At least one constituent is not at its maximum, so advancing that constituent to its next attained price yields a larger sum at distance at most the maximum. Thus the next larger total sum is at most that far. The proof uses a concrete actual representation when the menus are physical.

Set h=max_{i,a,b} γ(P_i(a,b)). Every T_x has adjacent gaps at most h, **not the sum** of all individual gaps. To pass to their union, connect the lane-state vectors by the hypercube edges which change a single internal lane. For two adjacent states x,y, define the separation of their actual convex-hull spans
$$d(x,y)=\max(0,\min T_x-\max T_y,\min T_y-\max T_x).$$
Put δ=max of these separations (zero if just one lane vector). Then
$$\boxed{\gamma(T_{ef})\le H_{ef}:=\max(h,\delta).}$$
Proof: if consecutive union prices a<b have gap larger than h, no state-menu can span both sides of that missing interval. Each is entirely ≤a or entirely ≥b. Both types occur. Connectivity of the state hypercube supplies adjacent states of opposite types, whose actual span separation is at least b−a. Thus b−a≤δ. No interval is declared full merely because its hull is long.

The adjacent-state separation has a particularly informative local formula. If the changed lane is the internal seam between bands i and i+1, these are the only two band choices that change. Let V_x,V_y be the two actual two-band sum-menus of those affected bands, and W the common true sum-menu of all remaining band choices. Then
$$d(x,y)=\max(0,\min V_x-\max V_y-\operatorname{width}W,\min V_y-\max V_x-\operatorname{width}W).$$
This is exact because min/max add on independent disjoint bands. In particular if a large gap originates in a lane-state switch, the two changed bands must pay **the entire actual span width of all unchanged bands**, as well as the gap. A sufficient simple guard for δ=0 is
$$\sum_i\max_{a,b}\min P_i(a,b)
\le
\sum_i\min_{a,b}\max P_i(a,b),$$
since then all actual state-span hulls have a common point. More generally no common point is needed: checking only adjacent-state pairs, with the real widths subtracted, suffices. This can be bounded using just the finite two-band minima/maxima and lower bounds on the other widths, rather than enumerating full route spectra. It allows actual detour ratios to diverge, as long as the span-overlap or its actual defect remains controlled.

**Exact localization of a surviving receiver gap.** For an actual consecutive gap a<b in the old endpoint-fixed menu exceeding h, adjacent state vectors must realize opposite sides as above. For a gap ≤h this does not by itself pinpoint its responsible band; if some T_x actually spans that gap then its consecutive gap across a,b is at least b−a and the finite sum lemma supplies one constituent menu with gap at least b−a. Thus any gap is certified either by an actual band menu gap or by an actual two-band switch separation paying all unchanged-widths. These alternatives need no common power, parity hypothesis or prescribed place of the largest gap in a receiver.

## 4. Exact bank interval repair for every switched crossing

Suppose the deleted batch J contains the actual entire charged interval [l,u]. Over the four possible fixed end states define
$$E_L=\max_{e,f}(L_{ef}-L_{\rm sw}),\qquad
E_U=\max_{e,f}(U_{\rm sw}-U_{ef}),\qquad
H=\max_{e,f}H_{ef}.$$
These are nonnegative finite numbers and exact/honest upper bounds; one may use larger values verified by actual extrema and local menus. If
$$\boxed{u-l\ge H-1,\qquad
\max(q,l+E_L)\le\rho\le\min(2q,u-E_U,w_J-1)}$$
for some integer ρ, choose precisely ρ−q split side interfaces. For any actual new full crossing with fixed wrap path and switched sum p, the interval
$$I=[\rho+p-u,\rho+p-l]$$
satisfies I.left≤U_ef and I.right≥L_ef. Its integer length is u−l+1≥H. If it contains either endpoint of T_ef, an actual t is already found. Otherwise it lies between extrema; it cannot fit into any missing gap containing at most H−1 integers. Thus some actual t∈T_ef lies in I. Its particular real lane state and independent actual band paths restore the unswitched original ring with correction ρ+p−t attained by the deleted batch. The reconstructed old simple cycle has exactly the new price, so the new crossing cannot be dyadic.

Together with exact local band safety of §1 this proves a strict smaller admissible dyadic-free graph, contradiction. It generalizes Pass 894's exterior repair: the required bank width pays a single adjacent gap (or the actual two-band lane jump), not a sum of all cross-menu headrooms, and the integer ρ is tunable. Endpoint extrema errors E_L,E_U still matter; they cannot be discarded just because every pair has a dense set of intermediate prices.

With the true bounded ordinary-bank seed, l=A_J+K² and u=B_J−K², and w_J≥B_J, so the strict order guard on ρ follows automatically when ρ≤u. The nontrivial conditions are the actual number q of matching seams, the local signatures, the endpoint state extrema, and a bound on h or adjacent two-band span jumps. In particular the deleted-price center may be achieved with roughly half as many seams by using more side-split interfaces.

## Scope and open target

This closes a broader conditional literal-band branch without a common powered price or bipartite parity assumption on exterior repair, and locates an exterior mesh failure in an actual band or a real two-band lane switch rather than postulating that arbitrarily fragmented terminal prices independently coexist. It does not imply that every actual band is safe locally, that all cross pairs connect, that the endpoint errors or h are absolutely controlled, or that unrestricted remote receivers possess long matching seams. It is compatible with Mabel's new guarded relative-gap estimates, but those by themselves depend on the ambient order and do not give the required absolute bank-width control. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Arithmetic controls](check_pass895.js), [receipt](check_pass895.txt) exhaust finite random four-pair-menu chain examples, exact sums, lane adjacency span separation, gap localization and bank repair windows. [Physical interface controls](check_pass895_geo.js), [receipt](check_pass895_geo.txt) enumerate actual cyclic bands with all fused/side-split choices, verify the identical local cycle spectra and exact full-cycle shift. No synthetic graph or arbitrary numerical menu family is claimed to be a genuine minimum.
