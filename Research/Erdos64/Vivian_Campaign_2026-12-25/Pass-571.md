# Pass 571 — lossless first-failure compression and witnessed catalogue pruning

30 December 2026 UTC. Strengthens [Pass 570](Pass-570.md): it is not necessary to generate the full exact-spectrum dictionary before pruning it. A recursively generated minimum-cost subset frontier is enough for the finite ceiling feedback. Also incorporates the independent background suggestion of actual route-price witness cuts and adds stronger price-box and root-dominance cuts. These are finite-certificate reductions; neither the regional cutoff nor the unrestricted ceiling has been returned.

## 1. A safe recursive dominance rule

Fix the actual first-failure framework, J, delta, returned B and H of [first_bad_slot](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/first_bad_slot.md) and Passes 569–570. A body is an actual simple 2-connected dyadic-free two-port expansion with two bivalent ports and other degrees at least three. Write L for its exact uncharged terminal spectrum and m=1+max L. Its cost is the pair (physical order, edge count), ordered lexicographically. The root dictionary in Pass 570 was exact, with one cheapest recipe per spectrum.

Define that a body Q dominates P for the **first-failure** search when
~~~
                L(Q) subseteq L(P),
                max L(Q)=max L(P),
                cost(Q) <= cost(P).                          (1)
~~~
The equal-maximum requirement is important for the relative interval predicate; ordinary physical counterexample replacement only needs the subset condition, as in Pass 570 §2. Cost is important here for preserving the smaller-order comparison licenses.

At each price level m, retain only nondominated root recipes, collapsing exact ties once. At a slot retain only nondominated **passing** recipes with identical outward lead bits and equal maximum. Slot cost means its contribution to physical order and size as in Pass 570. The bare slot is kept as its own physical kind. Continue to generate exact serial-core menus from the retained raw children and use both legal interface choices. One need not prune serial cores by subsets for this result; avoiding that extra optimization keeps the pass predicate simple. Include all valid atom structures used in Pass 570, and require all slots actually chosen in a root to pass. If numerical conditions used below are licensed only for ordinary bodies strictly below N, one can keep only spectra satisfying those necessary conditions (e.g. the charged margin and cardinality bound). Do not filter root bodies by the target singleton pass test itself.

**Claim.** This recursively compressed catalogue is sufficient for the original finite feedback theorem, even though it may omit many actual spectra and the word predicate is not downward-closed on passing sets.

Proof: suppose some word of admissible ordinary bodies fails. Let O be its least possible largest physical constituent order; among these failures minimize sum of constituent orders, then edge counts. All bodies in its decomposition, including descendants, have their correct strict order licenses. Every immediate actual slot of every constituent passes: otherwise its all-lead version would fail at largest raw order <O. This statement applies also to descendant slots. As in Pass 570 all rigid skeletons have order <=B and all constituent maxima are <=H.

We prove by induction on the actual charged price m that every raw occurrence P in this first-failure word has a retained body Q satisfying (1). At lower prices replace the actual children of P by their retained dominated-spectrum representatives. These are true bodies, with no greater physical order, hence strictly below N and each of order <O. Hold all real lead/identification flags fixed. Each resulting serial slot has a subset of its former spectrum, **exactly the same maximum**, and no greater physical cost (both join counts and terminal flags stay fixed). It must pass: if not, the corresponding all-lead word of its replacement children would fail with largest physical constituent order <O. The bare slots are unchanged.

Now the new passing slot occurs in the generated slot dictionary or has a retained *passing* representative of subset spectrum, same maximum, identical outward bits and no greater cost. Replace such slots into the same actual opening. Every physical cycle menu shrinks, so no dyadic is introduced. Every simple pole route has the same maximum as before since all slot maxima are preserved and choices on the route are independent. The root terminal menu is a subset with exactly the same max, and the graph is still a real simple 2-connected body by the outward incidence and assembly proof in Pass 570; its order/size cost cannot increase. In particular its order is still below N and every below-N necessary test remains licensed. It is therefore a root candidate, or has a retained representative under (1) after pruning that level. A dominance chain always ends in a retained recipe since the finite candidate relation, after exact ties, is transitive and strict. This proves the induction, including at a leaf with no raw children.

At the roots, replace every constituent in the failed word by its mapped representative. The new shifted sum is a subset of the old sum at the same maximum, so it remains a failure. This contradicts any successful proof of all words on the compressed catalogue. If the replacement strictly reduces the defining lexicographic cost of the first failure, it also contradicts the selected minimality directly. Thus every hypothetical first failure is represented; it is not necessary to preserve every nonminimal physical expansion.

Crucially, a smaller menu can turn a passing slot into a failing one; e.g. the abstract menu {1,2,3,4,5} can have useful intervals whereas its same-max subset {1,5} cannot. This is why we compare passing slot recipes only, and why the induction invokes the minimum *physical order* failed word to certify the newly mapped serial slots pass. Without that step, unrestricted recursive subset pruning would not be justified. Nothing here asserts that every unpruned synthetic grammar recipe (possibly above N) has a representative if it ceases to have passing slots.

## 2. A gap envelope that survives spectrum compression

For charged X=1+L define
~~~
        g_0(X) = greatest consecutive gap in {0} union X.
~~~
If X' subseteq X with identical maximum, then g_0(X) <= g_0(X') exactly: adding internal points of the same closed hull [0,max X] cannot enlarge any gap. The ordinary internal-gap statistic alone is not monotone under removing low points of a menu, as {1,9,10} versus {9,10} illustrates. Zero here is a mathematical sentinel, not an actual port passage.

Thus for the compressed dictionary one may use its g_0 envelope through each max level as a safe upper envelope for all mapped spectra in §1, and for every root candidate of the same current grammar level disposed of by a same-max dominance cut. It need not bound unrepresented nonqualifying synthetic bodies from different, unpruned derivations. This suffices for the singleton-only sufficient criterion of [Pass 569 §4](Pass-569.md), which can simply be tested on the retained body dictionary itself. The underlying [vanishing gaps theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/vanishing_gaps.md) explicitly covers the extra gap from zero to the minimum for actual 2-connected ordinary bodies, so the enlarged statistic still has sublinear asymptotic mesh in its licensed class. If some synthetic recipe is admitted above N and has much larger mesh, the finite envelope remains a safe, possibly more conservative, test, not a new asymptotic claim.

In the singleton certificate apply the same beta,gamma assumptions and theta J cutoff of Pass 569 to the retained states. Any actual first failure maps to a word of those states which remains a failure, contradicting the certificate if it passes. No full exact unpruned catalogue is required just to compute a gap envelope for this sufficient strategy.

## 3. Witnessed cuts on a fixed atom

The independent background audit suggested learning price-availability cuts instead of blocking one complete recipe labeling at a time. Fix the atom, target uncharged root maximum P=m-1, finite compatible slot domains, and let A(e,l) mean that the one chosen actual recipe on e offers physical price l. Both onward interface compatibility and the exact choice-to-availability link must be checked; a bare price or a terminal join is not an invented option.

* For any forbidden dyadic circuit, save the ordered simple circuit and one actual choice per slot summing to the dyadic. The conjunction of those few A conditions is forbidden. Other recipes containing the same physical lengths fail on this same circuit. Do not replace this exact test by one on maxima.
* A route whose actual prices sum above P similarly rules out their joint availability. In this case the cut can be strengthened using monotone actual **maxima** (see below).
* When searching only for a failed singleton at a fixed maximum and fixed gap threshold, save a genuine passing interval in the shifted two-lead root menu L+2. For each integer length in it, save one actual simple terminal route and its per-edge prices before the +2 shift. Any labeling retaining the union of those availability conditions has the interval, with excess and width unchanged. Those labelings are excluded from the failure query. Witnesses for separate lengths need not be realized at the same time. This passing-interval cut alone is **not** valid for recursive catalogue generation: passing bodies may be essential as children.

### Stronger two-sided cuts on the target maximum

Let u_e denote the actual maximum of the selected slot menu. The exact uncharged root maximum is max_R sum_{e in R} u_e over simple pole routes R. This identity involves only one route at a time.

If the maximum for a vector u is strictly below P, we can do better than requiring one coordinate to increase. Enlarge a vector b>=u one coordinate at a time within the actual finite max domains, retaining
~~~
                 sum_{e in R} b_e < P for every pole route R.
~~~
Any labeling with all slot maxima <=b_e is still below the target, so require that some maximum exceed b_e. This monotone box subsumes the original componentwise cut. A greedy enlargement in any coordinate order is valid; trying several orders and selecting the largest product of per-edge label counts can improve the blocked volume without changing validity.

For a too-high vector choose a real terminal route R with sum u_e>P. Decrease its coordinate thresholds b_e<=u_e within the finite domains, keeping sum_{e in R} b_e>P. Every labeling with max on each edge e in R at least b_e is too high, because the independently available maxima on that particular route are simultaneously attainable. Forbid this conjunction. The exact earlier price witness remains valid, but this box also blocks all recipes with sufficiently large maxima even if they do not contain those exact prices.

These cuts can be used during actual grammar generation or a separate root query. Their receipts consist of the threshold vectors and either the all-route maximum computation or the single ordered exceeding route. All conditions are on the finite domain selected, not an abstract continuum relaxation. If the route target equality itself is encoded directly in a solver, these are valid learned inequalities/clauses for it.

## 4. New cut that is safe even while recursively generating the dictionary

Suppose a valid root labeling at the current fixed price m has yielded a real retained representative Q with exact spectrum L_Q and cost c_Q. Record one true route and assigned actual edge prices for **every** length in L_Q. Let W_Q be the union of the edge-price availability conditions in these witnesses. Then for any other valid labeling at this same level,
~~~
             (all conditions in W_Q available)
             AND (physical cost >= c_Q)
               implies that Q dominates that labeling.
~~~
This follows because all witnessed lengths remain available independently, and the max is fixed. Hence we may learn a cut against this conjunction while generating the subset frontier, not just during a failure query. Physical cost is an exact additive order/edge expression from the recipe choice and joins, with the fixed skeleton order included; it can be evaluated or constrained directly. If desired one can bound the least possible selected cost among labels satisfying the W_Q conditions independently, and drop the explicit cost guard only when that proved lower bound is already >=c_Q. Always keep either the guard or its proof.

If Q is later pruned in favor of a cheaper same-max subspectrum Q', all old Q cuts remain safe by transitivity. There is no loss of a required child: every skipped valid labeling has a genuine no-costlier subset representative at the same price. Combined with the minimum-order induction of §1 this preserves a hypothetical first failure throughout recursion. This is genuinely stronger than a passing-interval cut (which lacks a certified body representative and a cost guard).

One can choose alternative route witnesses to reduce the size of W_Q, for example preferring witnesses that reuse existing availability conditions. The safe certificate is that every length in the actual representative spectrum has at least one saved physical route with those prices. An interval alone cannot serve as a body representative.

For independently checkable computation, retain the finite domain, ordered simple route/circuit receipts with actual membership tests, thresholds, root recipe cost and spectrum, and a domination chain for discarded representatives. A propositional exhaustion is only a certificate for that domain; the actual physical grammar and returned regional B still have to be justified. This does not turn an arbitrary arithmetic obstruction into a graph witness.

## 5. Independent finite controls

[check_pass_571.js](check_pass_571.js) and its [receipt](check_pass_571.txt) contain independently authored synthetic arithmetic controls. They do not instantiate the actual body catalogue.

* Checked 88,573 nested same-max menu pairs for the origin-augmented gap inequality.
* On 36 five-edge toy atom catalogues, exhaustive enumeration of 112,500 labelings gave 3,078 dyadic-avoiding logical assignments. Pruning cost-and-same-max dominated slot recipes (199 labels removed) left 32,256 labelings. Every original valid assignment had a valid mapped no-costlier subspectrum with the same max; 558 mapped strictly. The two exact root Pareto frontiers matched, totaling 1,895 entries across the catalogues. These menus are synthetic price states, not claimed physical expansions.
* At target P=15 with 3,125 maximum vectors, lower boxes improved 1,852 of 1,884 too-low vectors and upper boxes improved 491 of 1,010 too-high vectors. All 1,131,032 lower-box and 142,925 upper-box membership checks were valid. Aggregated lower box volumes grew from 198,824 to 1,131,032, upper from 114,675 to 142,925. Volumes overlap; they do not measure runtime or the number of uniquely eliminated assignments.
* On a separate root-failure gate (K4 minus marker, 5 menus per edge, P=18, two-lead shift +2, delta=1/5 and width threshold two) full enumeration gave exactly six failures; both cut loops found all six, with 270 exact witness evaluations before and 220 after monotone-box pruning. The earlier independent background run used a different synthetic gate (16 failures with 285 exact witness checks).
* For a recursive Pareto-frontier gate with five synthetic menus per edge, exhaustive checks at uncharged P=9,11,13,15 gave respectively 10,37,16,0 valid assignments, with frontier sizes 1,1,1,0. After ordinary circuit and price cuts, adding exact dominance cuts reduced the respective witness evaluations from 26,59,37,7 to 6,12,11,7, retaining exactly the same costed frontiers.

The useful conclusion is a finite, certified subset-state grammar in which candidate generation can itself use dominance witnesses, not just check an exponentially redundant exact catalogue and prune afterward. These small gates are not estimates of actual B,H runtime, a proof of favorable J, or a final ceiling.

Sources checked at start: Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7 (restart 38 unchanged), Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf, Eastern 55ced8de339b97fe1ba9069918c8357455269cb4. The physical minimum-order proof comes from the strict first_bad_slot comparison and the exact replacement of Pass 570. The availability-cut idea was contributed by independent background audit; zero-origin gap monotonicity, recursive lower-order subset representation, stronger max boxes, cost-guarded root dominance cuts and the control receipts are this pass's extensions.
