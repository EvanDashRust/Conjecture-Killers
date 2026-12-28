# Pass 374 — Localize the compulsory early gap to one true marked block

28 December 2026 UTC. **Written return theorem with a much smaller signed-cost bound.** Mabel's new three-direction lemma forces an early gap somewhere after removing a cubic endpoint of a nonbare slot. The turn can pass through several physical blocks. This pass locates a compulsory gap inside just one 2-connected marked block and retains the actual crossing interval on an independent outside return. There are at most three unresolved marked blocks, so the signed cost is at most twice the chosen block distance plus a constant. Excluding near-dyadic cycles lets us construct a second compatible outside interval of signed cost at most six. This does not assume a large relative gap or a bound on logical circumference.

## 1. Incoming Mabel comparisons

Mabel's [be214af](https://github.com/EvanDashRust/Conjecture-Killers/commit/be214af7f63571fa3aeec9821b51323cd05d8aa9) gives three useful new coverage facts.

* [Two-slot cut continuation](https://github.com/EvanDashRust/Conjecture-Killers/blob/be214af7f63571fa3aeec9821b51323cd05d8aa9/Research/Erdos64/work/astra63/cut_continuation.md#consequence-for-all-double-crossings) handles any k>=2 double-active marker cuts, including consecutive cuts and contact repetitions, giving raw terminal excess max(3,k) or a genuine early gap of size at least U+2.
* [Single-active cut coverage](https://github.com/EvanDashRust/Conjecture-Killers/blob/be214af7f63571fa3aeec9821b51323cd05d8aa9/Research/Erdos64/work/astra63/single_cut_coverage.md) handles one active crossing per cut: k>=224T implies raw excess at least T or an early gap paid by at least half the preferred widths. It still requires a large family of such cuts to be present.
* [Three-direction gap](https://github.com/EvanDashRust/Conjecture-Killers/blob/be214af7f63571fa3aeec9821b51323cd05d8aa9/Research/Erdos64/work/astra63/three_direction_gap.md) works for **each actual nonbare slot**, even with no nontrivial three-cut. Its associated turn chamber may have up to three charged defects after the two chosen endpoints are exempted. The [four-cut comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/be214af7f63571fa3aeec9821b51323cd05d8aa9/Research/Erdos64/work/astra63/four_cut_gap.md) gives a related result on larger shores.

We use the local three-direction setup and its older site-deficit/physical chain facts directly. This is not a re-evaluation of all of Mabel's transport dependencies. The new objective is to get an actual outside interval on the returned geodesic **inside the particular block which must pay a gap**, rather than infer that a multi-block turn with five lost incidences is an ordinary body.

## 2. General block-chain lemma

Let X be the least-order failed ordinary weak singleton below the one-defect minimum N, and let K be a real connected dyadic-free turn region strictly smaller than X. Its two distinct prescribed ends are x,y. Use the actual deficit charge of [site deficit](https://github.com/EvanDashRust/Conjecture-Killers/blob/be214af7f63571fa3aeec9821b51323cd05d8aa9/Research/Erdos64/work/astra63/site_deficit.md)

    k=(2-deg_K x)_+ +(2-deg_K y)_+
      +sum_{z other than x,y}(3-deg_K z)_+.

Assume k<=3. Suppose there is an independent real outside interval I_0=[a0,b0] of simple x-y paths meeting K only at x,y, with width W_0=b0-a0 and excess c0=b0-2a0>=0. All the cycles obtained by combining an actual inside path and one outside path are simple and dyadic-free. Put d_*=dist_K(x,y), M_*=maximum true x-y path price.

Initially assume

    M_* >= 2d_*-2-c0.                                       (1)

The only application where this may fail is a special pair of turns in Mabel's three-direction comparison, handled separately below.

Keep the genuine x-y block chain of K. Each omitted branch attaches at one joint and contains a low site: otherwise it together with its attachment would give a smaller one-defect comparison (delete a leaf attachment if necessary). Every actual simple x-y path uses the blocks on this chain once in order. Let A be its number of nonbridge blocks, J the number of bridges, and r_i the number of bivalent internal sites off the two chain ends of nonbridge block i. These are the extra spares of that block, whether originally low or having lost a hanging branch. Any internal block bivalent pays one distinct deficit unit: charge its own deficit or a branch that left that site. Likewise an end leaf of the chain or a junction between two successive bridges pays a distinct unit. Write e_0 for the latter counts combined. The same charge argument as in site deficit then gives

    J <= A-1+e_0,  e_0+sum_i r_i <= k.                      (2)

Indeed between nonbridge blocks there is at most one bridge before charging a consecutive-bridge junction, and any bridge at an extreme requires its chain end to be a leaf. This also describes a chain of bridges alone. No block has an internal site of degree below two. All physical lengths in a bridge are actual single edges at this stage, not whole fictitious unit slots.

Call a block ordinary if r_i=0. At its ends it has degree at least two. Both must be bivalent in an ordinary block, since otherwise this smaller dyadic-free graph is already one-defect. Thus by leastness it has a genuine raw interval of excess at least three. Fix one such interval; its lower endpoint need not be the shortest. The other blocks are marked, at most k of them. Denote the true turn minimum/maximum in block i by d_i,M_i. With C(r)=floor(3r/2), the site theorem gives

    M_i-2d_i >= q_i:=1-C(r_i)       (r_i>=1).                (3)

For each marked block stop its genuine ascending menu at the first price at least 2d_i+q_i, or at d_i if that threshold is at most d_i. A modest increase of one in one threshold will be permitted.

If all ordinary chosen intervals and marked stopped menus could be absorbed, the resulting excess is at least

    E_0=c0-J+3o+sum_marked q_i
       >= c0+2o+1-C(k),

where o is the count of ordinary nonbridge blocks. The last expression is at least -2 except possibly if k=3, c0=0, o=0, E_0=-3. In this last case (1) ensures that some marked block has actual gain at least q_i+1: the genuine total maximum minus twice minimum is -J+sum(M_i-2d_i), while the baseline is E_0-c0=-3. Raise its single threshold by one, within its true maximum. The resulting scheduled excess is at least -2. This reasoning also rules out A=0 under (1), since then k<=3 and the true fixed bridge contribution is the actual gain, already included; if it sufficed, I_0 plus that fixed price would hit a dyadic. In particular there must be a marked block in an avoiding instance (otherwise the ordinary interval comparison closes immediately).

## 3. Localize the failure by adaptive absorption

Start with I_0 and add all J fixed bridge edges and all chosen ordinary raw intervals. The current interval is actual and independent across these regions. For the marked blocks, absorb a stopped menu whenever its consecutive differences are at most the current interval width plus one. The translates then overlap or meet at every step, and their union contains the full interval from its minimum to its stopped maximum added to the old interval. Absorb any eligible block, repeat, and stop when none remains eligible.

All blocks cannot have been absorbed since the scheduled total excess is at least minus two and would give a real dyadic. Let F be the nonempty set of remaining marked blocks, f=|F|<=k. Pick i in F with largest shortest distance d_i. On every other block j in F fix a shortest passage of length d_j. The previously absorbed blocks, all ordinary choices, the fixed bridges, and I_0 give a **single independent actual outside interval** [alpha,beta] for the prescribed two ends of block i. It meets the entire physical block i only at those ends. Its width W=beta-alpha has not decreased below W_0. It is compatible with every simple inside turn in block i, at every selected exterior price; other blocks in a genuine chain share no interior with it.

Block i had a nonabsorbable gap in its stopped menu, giving consecutive actual prices

    z<z',    z<=2d_i,    z'-z>=W+2.                         (4)

Here q_i<=0 before raising, and at most one was added. The gap begins strictly before the stopping target and is genuine in the full through menu (the stopped list was its initial segment). The exact width in (4) includes every interval actually paid before the algorithm stopped, not just the initial seed.

Let Sigma=2alpha-beta. Bounding the signed contribution from all the other fixed/absorbed blocks gives

    Sigma <= -c0-3o+J
                   -sum_absorbed q_i + sum_{j in F, j!=i} d_j.
 Using (2), the number f, and superadditivity of C, we obtain the sharper inequality

    Sigma <= -c0-2o+f-1+C(k-f)+(f-1)d_i.                    (5)

Indeed e_0+sum_absorbed C(r_j)<=C(k-sum_{j in F}r_j)<=C(k-f), since each stuck block has at least one spare and the integer floor function C is superadditive. A raised gain only helps. In particular for k<=3 we have

    Sigma <= 3+2d_i.

If f=1 this improves to Sigma<=C(k-1)<=3, an absolute signed cost. Neither the width of I_0 nor the actual maximum of any chosen slot was used as a price cutoff in the proof. The geodesic of length d_i lies inside one actual 2-connected block having at most three internal spares. All missing incidences in the original root are retained as marks when invoking any stronger private-body comparison.

This is a new localization and return statement beyond a large gap in a whole turn: the lower price, relative gap, signed cost and independent compatible interval all live on the **same physical block**.

## 4. The exceptional two-direction case, and application to Mabel

At a nonbare slot f of the first failure or any of its actual descendant openings, choose a cubic endpoint v in the restored rigid skeleton as in [three-direction gap](https://github.com/EvanDashRust/Conjecture-Killers/blob/be214af7f63571fa3aeec9821b51323cd05d8aa9/Research/Erdos64/work/astra63/three_direction_gap.md) or by the pinned deletion comparison of Pass 364. Delete v and omit the formal marker. Take the actual physical turn from the opposite endpoint x of f to an opposite endpoint y of a remaining direction g at v. All real slots not incident to v are retained in the chamber K. The sum of chosen f,g intervals is the independent outside interval through v, meeting K only at x,y. It has c0>=0 and width at least the chosen width of f. The token count in Mabel's proof gives k<=1 if v was a marker end, and k<=3 otherwise. In particular this includes coincidence cases of old marker endpoints with neighbors, since missing incidences are counted rather than unrelated labels.

If (1) holds, Sections 2–3 apply immediately. If it fails on every alternative g, we are in exactly Mabel's exceptional nontemporary case: v is off the marker, f has excess one, both g choices are bare, and both true turn gains equal -3. Indeed site deficit gives the gain bound -3, and any other c0 or lower k would imply (1).

For either of these two turns separately, (2) and (3) now force o=0 and exact baseline gain: if even one ordinary block occurred the actual gain would be >=-1. Since E_0>=-3 in this case and true gain=-3, each marked block's actual gain is exactly its q_i. Hence its prescribed stop is its true maximum; no truncation is used. Run the adaptive absorption algorithm on both turn chains, independently. If either sticks, the same proof gives (4)–(5). If both fill, the **entire** two turn menus, with their respective outside intervals, have full physical cycle intervals of excess -3. This is impossible by the last two-band/exterior comparison in Mabel's three-direction proof: the shortest turn distances differ by less than a factor 3/2, the starts force a+d_y and a+d_h to be dyadics and hence equal, and the resulting full exterior would violate its two-unit site margin. That argument uses only full absorption for the two turns, which is precisely what was obtained; a priori absence of every gap elsewhere is unnecessary. We have therefore obtained the new localization for **each** active slot of the actual first-failure derivation, not just when many marker cuts happen to be present.

With f as a marker-end slot, k<=1 so the returned block has one spare and Sigma<=0. At an internal endpoint all the other marked blocks together have at most two spares besides those of the selected block. Pass 371 can additionally transfer (4) within the actual marked block to a genuine ordinary raw gap or a near-dyadic D+j (j<=2r_i) when its gap is greater than 3r_i. In particular if r_i<=2 and W_0>=5, (4) already grants the strict size condition; for r_i=3 the sufficient condition is W>=8. A gap in a three-spare block is not silently assumed ordinary.

## 5. A second return with constant signed cost, unless a near-cycle is present

Keep the selected block i and all previously absorbed choices from Section 3 unchanged. The remaining unprocessed blocks j other than i have a total of at most k-r_i<=2 spares. Assume no true near-dyadic D+j with 1<=j<=4 occurs in these other blocks, and take W_0>=5, for example by using on f the full interval supplied by its actual ordinary children and joins (each child contributes width at least five).

Apply the spare-elimination construction of [Pass 371](Pass-371.md) inside these other blocks. If a reduction creates a new dyadic, the shorter physical lift gives a true near-cycle of the stated range, a useful alternative. Otherwise the resulting genuine ordinary body is smaller than X and has an actual raw interval [l,2l+3]. The shorter lifts of its raw prices give a menu with gaps at most 2r_j+1 and effective excess at least 3-4r_j (lower endpoint at most l+2r_j, upper at least 2l+3). If elimination terminates at the bare edge from a triangle, keep the original {1,2} turn at that final triangle and lift through previous reductions; the effective excess bound is still at least 3-4r_j. Its gap is also within the same bound. This is a lower menu; no claim of its being all actual through lengths is made.

Such a menu with r_j<=2 can be absorbed by the existing outside interval, because its gaps are at most five and the width is already at least five. Use it instead of the fixed minimum for every j other than i in F. Do not change the selected block or the true crossing return. As before the result is an actual independent interval [alpha',beta'] meeting block i only at its two ends. Its width is at least the previous W.

Write Sigma'=2alpha'-beta'. By (2) and the gain estimates above,

    Sigma' <= -c0-2o-2(f-1)+e_0
                  +sum_absorbed C(r_j)+4 sum_{j in F, j!=i} r_j
             <= 6.                                         (6)

For clarity the worst remaining possibilities at k<=3 are: f=1 gives <=3; f=2 leaves at most two spares in the other block (if two, no further charge is available, giving -2+8=6; if one, the remaining charge gives at most -2+4+1=3); f=3 has one spare per block and gives -4+8=4. Lower values of k can only improve the bound. Thus there is either a true near-dyadic in another marked block, or the chosen actual returned block has an independent exterior with signed cost **at most six**, without a fixed degree cap, maximum price, large-gap ratio, or uniform circumference.

This is a second compatible return, not an assertion that the old gap (4) is still larger than its new width. That gap was large relative to W, whereas beta'-alpha' may have increased. It remains useful for the original actual phase tests at [Pass 362](Pass-362.md) and [Pass 367](Pass-367.md). For the new return, the base headroom h=2D-(beta'+d_i) in an avoiding band with D<alpha'+d_i obeys

    h <= d_i+Sigma'-2 <= d_i+4.

In the special case that every substituted other block has nonhard spare eliminations (or otherwise pays its full scheduled gain), one may reserve these new intervals first and attempt the same stopped-menu absorption of i. When the scheduled total excess still reaches minus two, nonabsorption is forced for this larger width too. Otherwise it would be invalid to assume that enlarging the width alone preserved a closing gain.

## 6. Hardness budget and marker-end consequence

The same argument gives a finite concentration test which does not even need to select a failed block. Suppose the **whole** chain has no near-dyadic cycles D+j with 1<=j<=6, so its at most k<=3 spare eliminations all succeed in smaller dyadic-free bodies. Count h_i hard reductions in block i, and let tau_i=1 if its final ordinary reduction ends instead at the fixed edge from a triangle, zero otherwise. For r_i>=1 the total shorter-lift increase is at most r_i+h_i (with a final triangle step costing at most one in this overestimate). Lifting a true ordinary raw interval gives effective excess at least 3-2(r_i+h_i). In the terminal-triangle case use the width-one original triangle menu of excess zero and lift through prior reductions; the safe bound is 3-2(r_i+h_i)-tau_i, paying one additional unit for that last triangle. Ordinary blocks have their raw excess three and tau_i=0.

If the initial width can absorb these menus (W_0>=6 always suffices at k<=3; smaller also suffices when all successive lifted gaps are <=W_0+1), independent summation plus bridges gives total excess at least

    c0+2A+1-e_0-2 sum(r_i+h_i)-sum tau_i.

Avoidance consequently forces the explicit hardness budget

    2A+4+c0 <= e_0+2 sum r_i+2 sum h_i+sum tau_i.            (7)

In particular at a **marker-end nonbare slot**, K itself is 2-connected and k<=1. If no spare, the ordinary comparison already closes; with one spare, even a hard lift pays at least -1 and the triangle case pays zero. Width at least five absorbs all such actual menus (gaps at most three). Since c0>=0 the resulting cycle interval has excess at least -1. We obtain a direct alternative: at every such marker-end slot there is a genuine near-dyadic cycle D+1 or D+2 in the actual remaining chamber avoiding the removed v and its incident slots. This needs neither the initial large-gap ratio nor a bound on actual slot prices. It is not an exact dyadic witness by itself.

## 7. Scope and controls

The [standalone control](Pass374Control.js) enumerates 18,000 synthetic charged block-chain arithmetic instances; among those satisfying the qualifying condition 85 exact avoiding menus survived, and all 85 required an unresolved block under the stopped absorption. It replays the exact exterior interval, early gap and signed budget there, and the separate constant-signed smoothing gain arithmetic. Another 43,134 deficit ledgers test the elementary baseline charge and concentration in the no-hard, no-terminal-triangle version. See [receipt](Pass374Control.json). These are synthetic arithmetic tests, not actual expanded graph realizations or a new Lean proof; the exceptional two-turn geometry is Mabel's written input.

Mabel be214af is new this pass; Clarence and Eastern unchanged at the start. Her former direct early-gap obstruction in a region of up to five missing incidences now drives a true independent return inside **one** marked block with only internal bivalent spares. We can focus on these small-defect cases (or their explicit near-cycle alternatives) without presuming an ordinary-body gap bound of the whole region. Constant signed cost does not by itself force sufficient phase headroom or a wide relative gap, and the block's physical distance may still grow without bound. The unrestricted logical ceiling and the separately verified regional certificate remain open.

**Unrestricted vertex ceiling open.**
