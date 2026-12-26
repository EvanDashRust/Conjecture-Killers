# Pass 240 — Four-hub pseudoforest ceiling drops to 29

**Status: OPEN unrestricted; the four-hub pseudoforest case remains incomplete.** We eliminate every order-31 and every order-30 arithmetic profile left by [Pass 238](Pass-238.md), not merely its first displayed maximizer. We also eliminate all but one scaffold family among the originally admissible profiles at order 29. This is a genuine tightening of that conditional finite ceiling, from 31 to 29. It is not a theorem forcing the general least witness to admit four deleted hubs.

The main new ingredient is a slack charge at ordinary-leaf ends of the marked runs. An independently suggested equality obstruction for the first order-31 profile led to the complete top-profile replay and its extension to positive slack.

## 1. Ordinary-leaf run prefixes must pay for their remainders

Use the actual two-defect finite comparisons, G2/G4, pure options, W runs, and shared-endpoint capacity of Pass 238. In this pass we only examine candidate orders at least 29. We replay its entire exact scaffold/pure/run/branch calculation, retaining every arithmetic record of upper order at least 24, then extract all at least 29. There are 1,889 records at least 24, of which 70 have upper order at least 29 (15 at 31, 12 at 30, 43 at 29). All 70 have I=c_tree=0: no exterior isolates or nontrivial tree components. In particular each ordinary leaf belongs to its own distinct skeleton leaf edge, and its adjacent potential W run stops at the first unmarked degree-two terminal or the branch endpoint. Two such runs cannot coincide; a skeleton edge between two leaves would constitute a tree component.

Call these runs leaf prefixes. A prefix may be empty. Each contains only actual marked sites (W), excluding the ordinary leaf itself. The ordinary leaf's chosen pair of Y contacts is part of the length-two projection G2.

In Pass 238 the branch incidence charge is

    delta >= 2B+L-2c_tree - A0 + s0,

where A0 counts available marked-neighbor incidences after packing triples with reserved ends, and s0 the shared singleton W sites between branch vertices. For a leaf prefix there is at most one branch incidence at its end, and no shared singleton between two branches. The local delta contribution is 2-r where r is its length modulo three. If r=0, this is two but at most one branch incidence is lost. If r=1, we can leave that one leftover at the branch end if present, giving no lost incidence and a contribution one. Both cases have slack at least one; r=2 need not contribute slack. Thus, letting K be the exact upper bound on A0-s0 from Pass 238 and j be the number of leaf prefixes with remainder different from two,

    delta >= 2B+L-2c_tree-K+j.                                  (1)

This does not require counting a second option through a shared vertex as a private opening. It charges the actual slack after the shared-site price. If a record has upper order N computed using delta_min, then a candidate actual order n requires delta=delta_min+N-n (all its other recorded counts fixed). In particular

    j <= delta_min + N-n - (2B+L-2c_tree-K).                     (2)

At all 15 top order-31 records H is empty, I=c_tree=C=0, B=L=m+e, m=q=3, e+b=2 and the branch charge equals delta_min. Hence at actual order 31 every ordinary leaf prefix has length 2 mod 3; at order 30 at most one deviates, and at order 29 at most two.

## 2. Exact private-prefix feasibility check

For each scaffold, use all labeled marked path words of lengths zero through eleven. The word cap and prefix extension are from Passes 234 and 238; independently enumerating these yields 5,565 words including the empty one. For each word enumerate every possible packing of floor(length/3) disjoint consecutive triples and record their **distinct** G4 pair mask. Any full witness contributes one such word and mask for every leaf prefix. We permit any of these packings, including but not restricted to the endpoint-reserved one. This is an upper relaxation, since an actual endpoint-reserved packing is among them.

For a prefix on a chosen ordinary leaf, retain the entire fixed G2 scaffold as actual two-edge paths through the ordinary leaves. Attach the proposed sequence of W sites to that leaf and one contact edge to its selected Y label at each site. Materialize its marked triple edges as part of this physical path, and for every G4 pair **not** in the prefix's packed mask keep a private length-four virtual path. These omitted G4 interiors are disjoint from the materialized prefix and from the ordinary leaves, by the actual W packing. The virtual paths count as weighted hub edges; distinct parallel edge identities are retained. For a pure component (only one is possible in these top profiles), also test each of its full options individually, using its literal path price. Its interior is disjoint from the scaffold and nonpure prefixes.

Reject if a literal simple weighted cycle of power length is present. When combining prefixes from different ordinary leaves, require their packed masks disjoint and keep their materialized graphs disjoint off the shared hubs. The unmaterialized G4 paths remain virtual and private; do not count a materialized triple twice. The remaining slack allowance (2) is spent only on prefixes whose remainder deviates from two. We may ignore every other physical edge and every other loss charge: each surviving local assignment is merely a necessary condition. Conversely rejection by these tests witnesses an actual physical dyadic under the stated profile.

Use exact DFS for simple weighted cycles (lengths 4,8,16; 32 exceeds the previous whole-order ceiling). At two parallel edges we require distinct edge identities. Prefixes are tested both individually and jointly. All checks are finite and the paths' interiors lift without accidental reuse.

## 3. All order-31 and order-30 records excluded

There are five canonical order-31 scaffold pairs (mask indexing 01,02,03,12,13,23):

    (G2,G4) = (7,7), (11,52), (13,13), (13,37), (13,44).

For each, the three possibilities for e+b=2 account for all 15 arithmetic profiles. At slack zero no combination of leaf prefixes survives. In four scaffolds at least one (in fact all) of the three individual leaf prefixes has no admissible word. In the (11,52) scaffold each has five individual choices (length two or five), but **none** of the joint combinations survives. This extends the independently suggested exclusion of the displayed star/star equality to all tied maximizers.

At actual order 30 these five scaffolds have slack allowance one. Again no combination survives. The four further canonical scaffolds with arithmetic upper order exactly 30 are (3,23), (3,53), (12,15), (12,23), each with m=2 and no pure component. Their slack allowance is zero, and their individual ordinary leaf prefix pools are empty. Thus there is no actual witness at either 31 or 30 in this conditional exterior family.

## 4. Only a single scaffold family left at order 29

Applying (2) to all 70 records with upper order at least 29, using the actual conflict-refined branch capacity K, gives 24 distinct local checks after deduplicating identical scaffold, slack and pure options. All but three records are eliminated. The three remaining records correspond to the same scaffold family, formerly of upper order 31:

    G2=11 (triangle on hubs 0,1,2), G4=52 (star at hub 3),
    H empty, m=q=3, I=c_tree=C=0, e+b=2, B=L=m+e.

At order 29 their slack allowance is two. There are 111 locally surviving joint prefix assignments (the same pool for all three e,b choices). Their sorted prefix lengths belong to just five types:

    (0,0,2): 12;  (0,0,5): 3;  (0,1,2): 54;
    (0,1,5): 12;  (1,1,2): 30.

Exactly two prefixes deviate from remainder two. These are local necessary assignments, not examples of J. We have not yet excluded this residual order-29 scaffold or the lower orders. In particular the **four-hub pseudoforest ceiling is now 29**, rather than 31, and all other tied families at order 29 have been removed. This is not a four-hub class closure.

## 5. Reproducibility and scope

The native replay reuses the pinned Pass 238 arithmetic receipts/code to emit all 1,889 upper-order records at least 24 and explicitly lists every top profile, then independently reconstructs the short marked-word list and the weighted local-prefix graph checks. It includes the exact slack-zero, slack-one and order-29 profile tests. The equality and positive-slack transfer are proved above. No claimed full search of the remaining orders, unrestricted proof or Lean certification.

The next local target is the triangle/star residual order-29 scaffold and then orders 24–28. The broader unresolved task remains forcing a bounded pseudoforest/cactus deletion or an actual rank-decreasing transformation in every finite minimum.
