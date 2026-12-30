# Pass 585 — linear receiver-price thresholds and a collective physical price budget

30 December 2026 UTC. Extends [Pass 584](Pass-584.md) and [Pass 582](Pass-582.md). The previous separator argument used a quadratic upper bound on a non-y prefix and a nested blocker count. We can do substantially better: proper transit maxima give linear disjoint-prefix bounds, and **for a cycle built from two actual receiver slots there is no need to keep their two prefixes disjoint in the first place**. Trimming them to a simple base-to-base connector only helps signed excess. This gives a sharper heavy-slot count and a global one-exception law in the actual rigid receiver-deleted graph. A collective spanning-tree price budget and the marked-region theorem then give concrete conditional upper bounds. No unconditional finite ceiling or new Lean proof.

## 1. Short prescribed-root approaches in an actual cut component

Use the retained non-y physical component D and its actual root set S=K_D from [Pass 584 §3](Pass-584.md#3-bound-every-non-y-prefix-and-the-corresponding-finite-physical-part). Here “open D” includes all true kept physical slot interiors, not any virtual edges. The physical root completion obtained by adding a virtual clique on S, |S|>=2, is 2-connected. Write P_0 for a true upper bound on all proper paths between distinct S roots whose open interiors avoid S; in the common-core application P_0 is the maximum pooled transit price. All paths used in the conclusions below use actual physical edges, not the virtual clique.

For every prescribed p in S and every open vertex v there is a proper p-q path through v for some q in S distinct from p. For clarity, two disjoint approaches from v to the root set exist by vertex Menger in the 2-connected completion; trim at the first root on each, eliminating all virtual clique edges. To ensure one approach ends at the prescribed p, use the elementary unit-vertex-capacity augmenting-path argument. Make roots terminal sinks with one arc each to a common sink, and give v capacity two, other physical sites capacity one. There is a one-unit feasible flow ending at p because the open component is connected and touches p. There is a two-unit feasible flow by the just-established two-fan. Augment the first integral flow to value two. A simple source-to-sink residual augmenting path cannot use the reverse of the already saturated p-to-sink arc, because that reverse arc starts at the sink, where the augmentation stops. Thus the second integral flow still ends one unit at p and one at another root q. Remove flow cycles and concatenate its two actual disjoint paths at v. This is a genuine proper transit through v, of length at most P_0. This prescribed-root argument is worth spelling out: arbitrary two-fans with unspecified roots would not alone establish the desired local prefix.

In particular there is a real p-to-v prefix of length <=P_0, avoiding all other roots. It follows immediately that for any two open bases u,v touching the same root component (or two different components both touching the same root p), their actual distance through the union of the components and p, with y deleted, is at most 2P_0. Concatenate their short prefixes and delete loops; one need not use both prefixes as separate branches of a cycle.

## 2. A linear **disjoint** fan theorem, when separate supports really are required

Although the heavy-slot bound below no longer needs separate prefixes, some comparison tests do. Suppose in the actual non-y network there exist two simple paths from p to different open targets u,v disjoint except at p and avoiding all other roots. Then they can be chosen with **total length at most 2P_0**, retaining the same targets and avoiding the same roots.

Let T be the physical connected graph D+p with the other roots deleted (the truncated interiors of their slots may be retained; they attach only at their own open base, so a simple path with the specified roots and targets cannot use them and return). Use its ordinary block-incidence tree. Every p-to-u path traverses the unique chain of blocks to u, and similarly for v. If the two chains start in different blocks, they are disjoint after p, and the short prefixes from §1 remain in their respective chains; their sum is at most 2P_0.

Otherwise their only possible common block is the first nonbridge block B through p: a second common block would require a shared articulation, contrary to the two disjoint paths. The two exit sites a,b of that block are distinct (an exit may be the target itself). Choose the actual proper p-to-root paths through u and v supplied by §1, which traverse the same chains in T before their final root hit. Let L_u,L_v be the lengths of their tails from a to u and b to v outside B (zero if the target lies within B). Those tails are independent in disjoint block chains and cost at most P_0 individually.

We use two elementary observations.

First, in any 2-connected graph of circumference c_B, and for three distinct sites p,a,b, there exist two disjoint p-to-a,b paths of **total** length at most c_B. Choose a cycle C containing a,b. If p is on it, opposite directions from p achieve both targets independently. Otherwise find a two-fan from p to distinct first contacts on C with total length A+B. Adding the longer C arc between contacts forms a simple cycle, hence A+B plus that longer arc is at most c_B. Match the two contacts to a,b along disjoint C portions as follows. If both targets are on the same closed contact-to-contact arc, assign in the order along that arc; the two portions total at most its length. If the targets are on different open arcs, the two possible disjoint assignments have summed combined length |C|, so choose one of total at most |C|/2. If a contact is a target, take the trivial portion and reach the other target avoiding it. Thus the selected C portions cost at most the longer arc, giving the stated bound c_B. This argument concerns an actual simple fan, not a pair of independently shortest paths that might intersect.

Second, c_B<=2P_0 by the two-root-approach argument of Pass 584: every cycle in T misses all original roots except possibly p and can be opened to a proper root-to-root transit containing a longer arc. There is a useful saving when a target, say u, is outside B. In the chosen proper p-to-root path through u, replace its initial passage through B by an arbitrary p-a simple path in B. The entire suffix is physically outside B after a, because a simple path through T's block tree cannot depart and return. It ends at another root and avoids all other roots, so all these substitutions are valid proper transits. Thus the p-a maximum in B is at most P_0-L_u. Applying the two-prescribed-contact cycle estimate inside B gives c_B<=2(P_0-L_u). The same applies using v if it is outside B. If both are inside, take L_u=L_v=0 and the earlier c_B<=2P_0. In every case
~~~
                     c_B <= 2(P_0-max(L_u,L_v)).
~~~
Take the short disjoint fan inside B and append the two fixed independent tails. Their total price is at most c_B+L_u+L_v<=2P_0. All physical supports retain the correct distinct bases and miss the other roots. This proves the claim. There is no assertion that a shortened pair preserves some previously chosen dyadic witness price.

This improves the prior generic quadratic prefix cap when only a single prefix or a pair of disjoint prefixes is required. The original unconstrained long fold witness may still have a quadratic-length prefix; we preserve that distinction below.

## 3. Direct connector trimming makes the heavy-slot blocker hierarchy unnecessary

Continue in the actual separator setting of Pass 584: a proper rigid body P, receiver y, cut K of size t, remaining open components D after the small common-core discard and true marker-port exclusion. Every D has at least two distinct non-y contacts, and the proper transit maximum bound P_0 applies across the retained components. Keep the true original y slots, whose interiors are private and meet the non-y physical region only at their own bases.

For such a slot e write p_e for its actual maximum and
~~~
                  E_e=max_{[a,b] subset A_e}(b-2a)
~~~
for the signed interval excess over consecutive integer intervals of its actual menu. If two different slots e,f have bases joined by an actual simple connector of length L avoiding y and both open slots, then the independent interval sum closed through y is a simple-cycle interval. Dyadic avoidance therefore gives the strict pair inequality
~~~
                            E_e+E_f < L.                 (1)
~~~
This is the same signed test used in Pass 582 §3. We now use **short rooted prefixes for a connector**, rather than insisting both remain private as long arms through the root.

In particular if their two bases lie in one remaining D, or different retained components sharing some boundary root p, §1 gives a simple connector of length at most 2P_0 in the union of their non-y components plus p. If the two short prefixes previously shared vertices, just trim the walk to a simple path. All of its vertices avoid the open y slots and y; shortening the connector only strengthens the signed contradiction. Thus
~~~
                            E_e+E_f < 2P_0              (2)
~~~
whenever the two slots have a common available boundary root. The disjoint-fan result of §2 is useful for other applications, but is unnecessary for this particular closure. This is strictly sharper than the previous nested-blocker count, not a retraction of its valid weaker bound.

Apply Mabel's written [terminal-omission theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/terminal_omission.md) to the genuine y slot (connected, full interior, positive terminal degrees, strictly below N). If it has no cycle of length >=G in its open interior, G>=4, then
~~~
                       E_e >= c p_e - C G log(2G)        (3)
~~~
for its absolute unevaluated c>0,C>0. Define the **linear** expensive-small-circumference threshold
~~~
                  T = max(2, ceil((P_0+C G log(2G))/c)).
~~~
Two distinct slots of max >=T with no internal cycle >=G cannot have a common available boundary root by (2)–(3). Therefore each retained component contains at most **one** such slot, and the contact sets of all those components are pairwise disjoint. Every such contact set has at least two non-y roots. We improve [Pass 584 (11)](Pass-584.md#5-a-nested-blocker-argument-counts-every-heavy-small-cycle-slot) to
~~~
    # all slots p_e>=T with no internal cycle >=G
                              <= floor(t/2).             (4)
~~~
The bound now has no P_0 factor in the count and only a linear P_0 threshold instead of the previous quadratic prefix threshold. It is not just a count of selected fold witnesses.

Consequently if nu_G is a bound on the number of disjoint cycles of length >=G in the retained receiver-slot interiors, then
~~~
           # all surviving y slots of maximum >=T
                              <= floor(t/2)+nu_G.        (5)
~~~
Every slot not counted by (4) supplies its own actual private internal long cycle. For a two-cut there is at most **one genuine heavy-small-circumference slot in the whole retained union**, regardless of which components contain its bases. This is stronger than having at most one heavy component at each recursive blocker step.

The earlier bound on the number of *fold-witness components* still needs the original witnessed prefix estimate: a selected long power witness can have prefix cost up to L_quad=(tP_0)^2; the short paths of §1 need not preserve that power. In Pass 584 (9) one may now use L=L_quad+T, with this smaller T, retaining the existing count. We do not use the linear prefix for a different dyadic witness without an actual menu correction.

## 4. Global sharp heavy-slot rule in a rigid receiver-deleted block

The strongest form avoids a cut entirely. Use the proper rigid-body geometry of Pass 582 §4, with actual receiver y, genuine outside marker return if required, and actual fully expanded receiver-deleted skeleton B. This is a physical 2-connected subgraph of the original receiver-deleted exterior, containing **all** surviving logical skeleton sites, hence all the genuine y-slot bases under consideration, including any prescribed x,z. A simple path among these sites in B avoids all deleted y slots and y.

Choose distinct actual sites x,z of B. Let P be their maximum actual simple pair path length in B (a true enclosing cap on their whole exterior maximum is also enough). Every cycle of B has length at most 2P, by two disjoint approaches of x,z to the cycle and the longer arc. Every two distinct sites u,v lie on some genuine cycle of B (2-connectivity), so
~~~
                         d_B(u,v) <= P.                 (6)
~~~
Every pair of true original receiver slots therefore obeys
~~~
                              E_e+E_f < P.              (7)
~~~
This is stronger than the root-specific connector estimate when the full actual rigid remainder is available. It uses neither an artificial marker path nor a narrow menu assumption. The same proof applies to any actual 2-connected non-y region containing the given bases; the true minimum degree tests are used only in (3), not in (6)–(7).

Combining (3) and (7) gives the global threshold
~~~
               T_B=max(2,ceil((P/2+C G log(2G))/c)).
~~~
Among the **entire** original receiver-slot bank with bases in B, at most **one** slot can have p_e>=T_B and no internal cycle >=G. In particular
~~~
            # receiver slots of maximum >=T_B <= 1+nu_G, (8)
~~~
where nu_G bounds the actual disjoint internal cycle packing over those slots. No boundary-root exclusions, core discard or branching factor are needed because the actual 2-connected host is already available. If some receiver slots are in a different actual rigid atom or if no actual marker return encloses this block, that scope must be checked before invoking (6).

### One very positive real interval charges every other arm

There is another useful inference, independent of narrow width. If some actual y slot e has E_e>=P+T_1, T_1>0, then every other slot f with base in B has
~~~
                         E_f < -T_1.                    (9)
~~~
Since its singleton minimum has excess -min A_f, this entails min A_f>T_1. For ordinary slots, the half-diameter consequence used in Pass 582, p_f<=2w_f+1, also gives p_f>2T_1-1. Thus an extreme positive slot cannot coexist with cheaply priced weak neighbors.

More strongly use (3) contrapositively on each other slot. Fix a sufficiently small absolute epsilon>0, say epsilon<=min(1/4,1/(2C)), and T_1 sufficiently large that G_1=floor(epsilon T_1/log(2T_1))>=4. If its open interior contained no cycle of length >=G_1, terminal omission would give E_f>=c p_f-C G_1 log(2G_1)>=-T_1/2, contrary to (9). Therefore a bank of k true slots in B, one with E_e>=P+T_1, forces **k-1 mutually vertex-disjoint internal physical cycles**, all missing the terminals, of length at least G_1. All the other slots supply those cycles, regardless of their own numerical maximum. If the extreme positive slot itself has small internal circumference, (3) shows that sufficiently large p_e relative to P+G log G triggers this negative charge.

Moreover if T_1>=1, every other slot is nonbare and contains a genuine proper raw constituent failing the W singleton test: a bare slot has excess -1, and if every raw constituent of a nonbare slot passes W then summing its independent raw excesses >=3 and the at most k+1 unit joins gives positive whole-slot excess (Pass 583 §2). These failed constituents are private across slots. In particular at a least-order W-failed ordinary body, if this receiver-deleted rigid geometry has an actual enclosing marker return, no such extreme positive slot exists. More generally, even without a first-failure premise, any one reference arm of maximum <=B_0 has E>=-B_0 by its singleton minimum. Then every other arm satisfies E<P+B_0 and by (3) every small-circumference one has p<(P+B_0+C G log(2G))/c. At a first W-failed body every other real arm is bare or supplies the W interval, so E>=-1, and as long as y has two real incident slots this gives the uniform cap p<(P+1+C G log(2G))/c for ALL small-circumference receiver slots, with the actual marker-return scope preserved.

This is a conditional conversion of one extreme positive receiver arm into a separate long-cycle packing on every other receiver arm. If the available cycle-packing budget is small, the upper signed excess of every such small-circumference slot is constrained. If it is not small, the argument identifies the genuine remaining physical expense.

## 5. A collective actual price budget from a connecting tree

Return to any set I of at least two distinct actual y-slot bases lying in a connected non-y physical region, or just in the rigid B above. Let T be any finite actual tree in that region spanning the selected bases. It need not be a minimum tree. The actual edge length of T is denoted L(T).

Traverse the doubled tree as a closed walk of length exactly 2L(T). List each selected base once in the order of its first visit, and let each transit to the next listed base (including the last back to the first) be the corresponding portion of the walk. Delete loops from each transit. Each gives an actual simple connector that avoids y and the true private slots (other bases may be visited, which causes no problem because their slots are not used). For I of size two the two connectors may be the same path used in opposite order; the signed inequality is evaluated separately, not claimed simultaneous. Applying (1) cyclically and summing gives
~~~
                         sum_{e in I} E_e < L(T).        (10)
~~~
Neither pairwise disjointness of the connectors nor a minimum spacing convention is needed. This transfers the older two-arm interval test to an actual collective *tree cost*, rather than relying on one longest rail carrying all the bases.

For each e let g_e be the longest internal cycle in that slot (zero if none), and put G_e=max(4,g_e+1). The terminal-omission bound is valid with this actual G_e. Combine it with (10) to obtain
~~~
             c sum_{e in I} p_e
                        < L(T) + C sum_{e in I} G_e log(2G_e).
                                                               (11)
~~~
The cycles that determine the nonzero g_e values are all physically vertex-disjoint across the selected slots. Thus (11) is a collective receiver-price bill to the real non-y connecting tree and a **private physical cycle mass**, not a logical circumference of a slot. For example if all selected slot interiors have no cycle >=G, the right hand side is <=L(T)+C |I|G log(2G). The singleton case is intentionally excluded: one enormous receiver arm cannot be charged to a pair closure with itself.

### Specialize to the narrow rigid-receiver state

In Pass 582 §5, one actual narrow x,z pair of spread W in the restored rigid receiver-deleted graph gives every surviving ordinary slot width <=W, and the ordinary half-diameter law p_e<=2w_e+1. Its **minimum** price is therefore <=W+1 as well. Write n=|V(R)| for the entire rigid skeleton order, including y. The 2-connected logical skeleton R-y remains connected after removing the marker if present. Choose a logical spanning tree using no marker, with exactly n-2 actual ordinary slots, and insert their shortest genuine passages. This is a real non-y physical tree, since its logical edges form a tree and the open physical slots are disjoint. It contains all surviving logical bases and
~~~
                         L(T) <= (n-2)(W+1).            (12)
~~~
No assumption about the actual price of the outside marker is necessary in this construction.

For every selected collection I of at least two y slots having internal circumference <G we thus have
~~~
             sum_{e in I} p_e
                    < [(n-2)(W+1)+C |I|G log(2G)]/c.    (13)
~~~
In particular when W,G are fixed and the number of such y slots is a positive fraction of n, their average maximum **cannot grow unboundedly**. More generally, slots with private long cycles can be included in (11) at their actual signed-cycle cost; if their total cycle mass is bounded, (12) is a corresponding receiver price bound. This addresses the high-degree exceptional receiver by a collective cost rather than merely an individual maximum.

## 6. Fixed-width, fixed-cycle regime: apply the genuine marked-region upper bound

There is a useful order-level corollary using Mabel's [marked-slot-loss theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/marked_slot_loss.md). Its hypotheses include true full physical slots, the logical three-neighbor property off marked sites, and the fixed relative interval condition at every sufficiently expensive retained slot. Its finite bound B(J,delta) is unevaluated; this invocation relies on that written proof and dependencies.

In the narrow rigid-receiver geometry delete just the original y slots whose open interiors contain a cycle >=G. Let k_G be their number, so there are k_G disjoint actual such cycles. Mark the two original ports, y, and the other logical endpoint of each deleted slot. No other real slot is deleted (the original virtual marker is absent as usual). Every unmarked anchor retains its original full physical star. The three-neighbor property holds because R is 3-connected: for a nonempty set of unmarked sites with at least three sites outside it, a neighbor cut of size at most two would separate a nonempty surviving exterior from the set. Every deleted logical edge has both endpoints marked, and the omitted marker endpoints are marked as well, so nothing in this neighbor test was lost at an unmarked site.

All retained non-y slots have actual maximum <=2W+1 by Pass 582. Every remaining y slot has no internal cycle >=G, so (3) supplies a true interval of excess >=c p-C G log(2G). Fix
~~~
        J_* = max(2W+1, ceil(2C G log(2G)/c),1),
        delta=c/2   (decrease c if necessary).
~~~
Every retained slot whose true maximum exceeds J_* thus has a genuine consecutive interval of excess >=delta p. Its original physical interfaces are unchanged. Apply the marked-region implication:
~~~
                   n <= B(J_*,delta) (4+k_G).           (14)
~~~
In particular for fixed W,G, a growing rigid opening with any such narrow pair requires **linearly many private internal long cycles in slots to its single receiver y**. A uniform bound on their actual packing, together with the fixed W and G, would give an absolute logical order bound in this branch. This corollary does not need a bound on the actual receiver degree, the sizes of deleted slots, or a positive interval assumption on them. It does require the fixed-data theorem with fixed W,G; one cannot take a growing W or G and treat B as uniform. Nor does it show that an arbitrary growing counterexample contains a narrow pair in a qualifying rigid opening.

## 7. Controls and frontier

[check_pass_585.js](check_pass_585.js) and [receipt](check_pass_585.txt) contain independent synthetic controls. Of 650 generated rooted graphs, 277 passed the actual virtual-root-completion 2-connectivity test; complete enumeration gave 9,417 proper transits, 5,309 prescribed-root internal-site fans, 5,309 single-prefix checks, 6,035 disjoint fan pairs and 10,728 shared-root distance checks. All obeyed the proposed bounds (largest sampled cheapest disjoint-fan total/P_0 ratio was 1.25). A further 400 simple 2-connected graphs gave 7,605 global pair-distance controls against the chosen actual longest pair price. Of 18,352 signed-tree samples 7,917 obeyed the complete pair inequality; all respected the actual tree cost, including 4,542 positive-subset checks. 7,174 integer interval tests respect the dyadic-hit rule. Synthetic graphs may contain old dyadic cycles; these checks verify geometry and arithmetic, not an exhaustive body census or the terminal-omission and fixed-region theorems themselves.

Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7, Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged at start. The main advance is a linear threshold and a sharply localized one-slot escape on the genuine rigid non-y block, together with the collective tree-price bill and fixed-width physical packing reduction. Next, bound the internal long-cycle bank under a genuine maximizing comparison or show that the surviving broad pair regime must itself generate an impossible physical return. No unrestricted order ceiling, full proof, verified counterexample or new Lean closure.
