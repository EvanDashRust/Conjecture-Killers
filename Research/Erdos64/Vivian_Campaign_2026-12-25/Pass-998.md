# Pass 998 — Leviathan: a uniform route-spread budget deweights a rich rigid opening

Independent background audit of Passes 994–995 suggested sharpening the huge-slot restriction by noticing that actual incompatible slot pairs form a matching. This yields a stronger conclusion: in any rigid atom with three or more rich slots, **every** slot is moderate, and on **every** true logical terminal route the total variability of the physical prices is O(L), where L is the single inherited root top-tail loss. It also works with two rich slots in the selected accessible atom of 994. In these cases a large physical detour cannot be hidden inside a single slot; it must occur on a genuinely long logical route.

## 1. Every slot with a compatible rich partner has small spread

Keep the true ordinary derivation, root maximum p, fixed W_0 and top confinement threshold Q=p-L of 994–995. Each true occurrence X has a fixed actual outer extension of cost f_X, with f_X+p_X<=p. A rich slot has an actual full width-W_0 through interval, an unrich slot has maximum <=J (fixed cap of 995). For any slot g write S_g=p_g-d_g.

If a distinct slot e is rich and can be used on a simple marker-free s,t route together with g, take its width-W_0 interval and keep g at its genuine minimum. Hold all other slots of that route at actual maxima. This yields an actual width-W_0 root interval, with upper end at most p-S_g. By the assumed confinement its lower end is greater than p-L, so

    S_g < L-W_0.                                           (1)

The proof does not require that particular route to be maximizing at the root. In a physical ordinary slot, p_g<=4S_g+1 by the local ordinary margin and actual join budget, as in 994; for a bare edge the identity is p_g=1. Thus a slot with a distinct compatible rich partner has maximum below 4(L-W_0)+1.

In a true rigid opening with its marker endpoints of degree three, the three-edge criterion gives an additional combinatorial sharpening. Incompatibility on distinct nonmarker slots is a **matching**, not just a triangle-free relation. If e were incompatible with each of g,h, the two genuine cuts {marker,e,g} and {marker,e,h} would have symmetric difference {g,h}, a nonempty 2-edge cut. This violates the actual 3-edge-connectivity of the completed skeleton. In particular if there are at least three rich slots, every slot has a different compatible rich partner (even if the slot itself is rich). Equation (1) applies to **all** slots.

There is a stronger result in the selected accessible atom X of 994: all pairs of different rich slots are compatible. Indeed every early route at minima has its slot maxima at most the fixed J by 994 §2. If it used a rich slot, varying just that slot over its width-W_0 interval would add at most J to that early route, giving a full interval below Q after the fixed root access cost (A+J<Q). Thus no early route uses a rich slot. If two rich slots were incompatible their three-edge cut with the marker forces every opened terminal route, including the true shortest route, to cross one. Contradiction. Hence already with two rich slots in this selected opening, every slot has a distinct compatible rich partner, using the matching property for any unrich slot. All slots again satisfy (1).

This removes all enormous slots in these cases, not just all but one. The marker degree-three condition is mandatory; no analogous matching assertion is made for arbitrary marked edges of 3-connected graphs with higher endpoint degree.

## 2. Total spread on every actual terminal route

Take a true marker-free logical terminal route Q' in one of these openings, and let k be its number of nonbare slots. Their true menus each contain a unit pair, since at least one ordinary raw child occurs and can be varied with all other terms held fixed. Let S be the sum of their full spreads. If k>=W_0, choose the W_0 smallest spreads, and use just one actual consecutive pair at each of those slots. Fix all remaining nonbare slots at their own actual minima. The true root interval of width W_0 has upper endpoint at most

    p - sum of the unselected spreads.

It must start above p-L, and the unselected spreads are at least (1-W_0/k)S. Hence

    (1-W_0/k)S < L-W_0.                                    (2)

If k>=2W_0 this gives S<2(L-W_0). For k<2W_0 use the separate per-slot bound (1) on all nonbare slots, obtaining S<=2W_0 L. This includes the case k<W_0 with no available full interval from these particular choices. For safety one can bound S by 2W_0(L+J) in all cases. The result is simultaneous for **every** logical terminal route in each such opening, without claiming two different routes coexist.

With ell the number of its real logical links, its true maximum is at most ell+4S by the physical join and ordinary margin inequality. Every actual traversal costs at least ell since each true slot costs at least one edge. Thus

    ell <= true route minimum <= true route maximum
        <= ell + O_{W_0}(L+J).                             (3)

In an occurrence of physical maximum p_X comparable to root p, the logical route of a true maximizing path therefore has length at least p_X-O_{W_0}(L+J), which is p_X-o(p). In the fixed-access selected body of 994, the true shortest actual terminal path projects to a logical route of length at most A=o(p).

The logical geometry is consequently responsible for almost the entire extreme detour in these cases: an enormous logical terminal path coexists with a short logical route, without a hidden dominant physical slot. The proof does not price logical cycles as actual cycles; every spread charge was an independent substitution on one genuine root route.

## 3. The remaining alternatives

In an arbitrary rigid occurrence there are either at most two rich slots (then the fixed marked test of 995 bounds its skeleton by an absolute coefficient for fixed W_0), or the deweighting bound (3) holds. In the selected accessible body the first alternative requires at most one rich slot; otherwise the same deweighting holds. At a fixed bounded skeleton with one or two potentially large rich slots, their serial raw structure is still constrained by the actual interval arithmetic of 993. The new step does not bound long logical paths in the large-skeleton alternative, or make the dormant rich slots in different openings simultaneously visitable.

No new analytic or finite-order premise is introduced beyond 994's marker criterion, ordinary local unit and spread inputs, and 995's fixed marked test for the small-rich-count alternative. BC-WEAK, BC-STRONG and Erdős #64 remain open. [Controls](check_pass998.js) and [receipt](check_pass998.txt) include actual small simple 3-connected skeletons with marker endpoint degree exactly three, compatibility matching and rich-partner selection, and finite route-spread arithmetic. These controls are not true-minimum fixtures.
