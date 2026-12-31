# Pass 663 — Stronger concentrated-excess coefficient and private full-star high-hub arms

31 December 2026 UTC. **Conditional sharpening of Mabel's concentrated-excess compactness theorem, with actual high-hub consequences; no unrestricted ceiling.** Reference: [concentrated_excess.md at 2e14142c](https://github.com/EvanDashRust/Conjecture-Killers/blob/2e14142cc869fe4c7444f30b9aac22a727d3bad0/Research/Erdos64/work/astra63/concentrated_excess.md). The original coefficient is 49/100. Mabel's later [bad8989c](https://github.com/EvanDashRust/Conjecture-Killers/commit/bad8989c1ec243eaea070398e84eccade7defce2) corrects the two-class potential comparison: opposite-class residues may differ by pair, and virtual pole weights cancel their potentials. The same-class distance test uses doubled differences. We adopt the corrected formulation, which still proves the same private spacing and internal-four-link inputs used below; no common opposite residue is needed. The argument here reviews all changed local cost tests and replaces the small four-link length list by a finite path bound. It does not reprove the older stationary, free-walk, graph decomposition or compactness inputs. Clarence and Eastern remain 83e9975 and 55ced8d.

## 1. Sharpened statement, and why the coefficient matters

Fix L>=4 and a nonnegative function F(a)=o(a). Let B be a genuine two-connected region on a>=3 actual vertices, b its internal bivalent count. Put

    E_L(B) = sum_{v in B} (d_B(v)−L)_+.

Use any fixed rho with

    3/7 < rho <= 1/2.                                            (1)

Under the same written dependencies as Mabel's concentrated-excess proof, there are finite K_{L,F,rho}, C_{L,F,rho} with its same edge-hitting conclusion, with regions now defined by either b<=2 or

    rho E_L(B) >= b+F(a).                                        (2)

This is genuinely stronger when rho<49/100 (more internal high-degree payment is required of every extracted region). No common K is asserted for varying penalties, L, or rho. In particular rho=7/16 is permissible, forcing E_L(B)>=16(b+F)/7, rather than 100(b+F)/49. The strict endpoint rho=3/7 is **not** claimed.

The new detail is that the four-link network proof never needs the exact list {1,2,4}; it needs a path of some bounded length. Requiring the old list would prohibit rho below 10/21, unnecessarily weakening the payment result. The other finite-side cost exclusions are still valid throughout (1).

## 2. Inputs unchanged in the concentrated-excess proof

We first check what changing rho does **not** affect:

- The all-order low-site bound in §2 of concentrated_excess uses only fixed positive rho, failure of (2), sublinearity of F and absence of a two-defect region. Deleting excess-degree edges costs <=(b+F)/rho, absorbed by constants. The block-tree charge unchanged.
- The pruning to the through core J in §3 uses the finite nonbridge block premise (at least three bivalents) and the positive-part cost psi(j)=max(0,2−ceil(j/2)). This is independent of rho. It is not valid for arbitrary graphs with a hidden square-containing block. We retain that premise.
- The repeated-map 2-connected construction in that section is geometrical. Its high excess is >=p*t−L*h, with at most p*P(U) bivalents. If P(U)<rho*t, a fixed sufficiently large multiplicity p makes (2) hold because F(p|J|+h)=o(p) for a fixed finite J. Thus the new distinct-label inequality P(U)>=rho*t holds for the same fixed-pattern repeated map. For a single actual label, (3) of that section still gives rho(t−L)<P(U)+F^*(|U|). No arbitrary one-label inequality P>=rho*t is inferred.
- A terminal block with all but one bivalents marked has P<=1 for that selection; t>=3 is impossible since 3rho>1 throughout (1). Both helpers cannot have a coincident actual exterior label on any one copy, by the original two-defect argument. The exclusion of a branch at a marked base or two branches at one base uses P<=1 and at least three comparable helper positions, so is unchanged.
- The determining-label, private spacing, free-walk, congruence residues and stationary repetition inputs depend only on actual physical prices and paths, not on the coefficient. All those inputs are retained, including the assumption of a repeated map with at least two actual images when using the helper cost.

It therefore remains to check precisely the finite branch cost

    0 <= E − 2 rho w − rho r + (1+rho)a,                         (3)

where w is branch count, r direct marked bivalents, a smaller private class size, and E permitted uncharged endpoint contribution. This is the same count of selected helper incidences at two per branch, selected direct marks, and the cost of omitted direct marks (one omitted site changes a charge of −rho into +1). We check its uses below rather than claiming a graph-theoretic change to the upstream route arguments.

## 3. Nonbridge parent and short strings: exact coefficient threshold

For a finite parent block E=1 and w>=1. If a=0, (3) permits only w=1,r=0: every other possibility has 2w+r>=3, impossible since rho>1/3. If a=1, (3) implies 2w+r<=5 because 2−5rho<0. These are exactly the two small cases already excluded by the parent proof using clean links and the absence of squares.

Otherwise the unchanged two-new-pole comparison gives p>=4 private sites, common direct count j, and 3(p−2)<=w+j+1. With a<=p/2, (3) gives

    rho(2w+j) <= 1+(1−rho)p/2,
    2w+j >= 3p−6.

At p=4 these contradict whenever rho>3/8, and the difference between the two sides grows with p because (7rho−1)/2>0. So every parent exclusion used in the original proof survives.

For bivalent strings write N for the number of internal bivalent positions, w=N−r, with branch present. The unchanged spacing bounds are

    r<=floor((N+2)/2),   a<=floor(ceil(N/4)/2).

At the threshold rho0=3/7, seven times the upper bound of (3) (E=2) is

    14−6N+3 floor((N+2)/2)+10 floor(ceil(N/4)/2).

For N=4 it is −1. For N=6,...,13 it is respectively

    0, −6, −9, −15, −18, −24, −27, −23.

Increasing N by eight adds −26, so all N>=6 are excluded at rho>rho0 (the coefficient of rho in (3) is strictly negative on these configurations). At N=5 the only remaining possibility is r=3,a=1: r<=2 with a<=1 gives at most zero at rho0, and a=0 also gives a negative bound. The centered modulus-twelve contradiction from rounded_leaf_barrier applies exactly there, independently of the cost coefficient. At N=3 we still need r=2; r<=1 gives a negative bound. Thus the path length at most four and the original adjacent direct/branch pattern remain as before.

For cycles with all but two sites bivalent, E=2,N=m−2,r<=floor(m/2), a<=floor(m/8), special r<=2 at m=6. At rho0 the upper numerator is

    26−6m+3r_max+10 floor(m/8).

For m=6,...,13 its values are

    −4, −7, 0, −6, −9, −15, −18, −24.

Again adding eight decreases it by 26. All m>=6 are excluded strictly for (1), just as in the original proof. The square was forbidden separately and the original triangle/pentagon alternatives remain.

These checks show why the exact endpoint rho=3/7 is not taken: at N=6 and m=8 a local numeric estimate becomes zero. No inference from equality to a contradiction is justified here.

## 4. The four-link estimate: a bounded path instead of a three-value list

In a connected graph of e four-links in the congruence proof, every link gives one branch and two adjacent direct marks; the same private spacing gives a<=floor(e/2). Their endpoint contribution E satisfies the original upper bound E<=N_end<=e+1. Thus the concentrated cost test yields

    4 rho e − (1+rho) floor(e/2) <= E <= N_end <= e+1.          (4)

The left side is at least (7rho−1)e/2, which is **strictly bigger than e** for every rho in (1). E is an integer (sum of positive-part charges over nonisolated endpoints), hence E>=e+1. All upper inequalities are equalities. Consequently the connected link graph is a tree, and every endpoint contributes one to E, hence has degree at most two in this link graph. It is a path. Moreover

    e <= 2/(7rho−3).                                            (5)

For rho=7/16, this bound is 32 (instead of the original exact {1,2,4}). At this rho the exact feasible integer values in (4) alone are 1 through 10, then the even values 12 through 32. Additional geometry may eliminate some; we do not claim realizability.

**Audit of the changed dependency.** In rounded_congruent.md §1, the "first band" argument needs only that the internal four-links form a path. Its end sees both local poles by degree and simplicity. For one link use its two adjacent end sites; otherwise the site next to an end must see at least one pole (internal degree two and full degree at least three). This gives two adjacent path sites seeing one common *actual* pole, since a contracted opposite shore's two joining arms are already used at the ends. The comparison of arms of lengths one through four then contradicts the four-link congruence exactly as in the original proof. No upper bound of four links, or specific list of feasible path lengths, enters it.

In §2 of that congruence proof the final object is a **cycle** made of four-links. This is already excluded by E>N_end for a cycle (N_end=e), regardless of the new bound (5). All virtual-apex tests, ray comparisons and finite two-pole reductions still use genuine paths and the same congruence modulus. In §4, the two-ended finite cap has all internal bands consisting of a path of four-links; (5) bounds each band's size by a rho-dependent finite constant instead of five. Thus an unbounded protected central set still supplies arbitrarily many successive middle bands. For every middle band the internal graph is a tree and four link incidences exit; 3n<=2(n−1)+4 forces n<=2 as before. In fact it is exactly two sites with one four-link. So the later middle-band accounting is unchanged at the structural level.

For completeness the new per-link upper charges in that accounting are:
- four-link: −2rho from the branch, −rho from at least one common direct mark, and at most (1−rho)/2 from the remaining average private direct mark: (1−7rho)/2;
- three-link: at most (1−3rho)/2, which is negative;
- two-link: at most (1−rho)/2 (only this may be positive);
- bare link: zero.

The unchanged adjacent-mark rule bounds the number of potentially positive two-links by half the number of middle bands. Each middle band contributes a four-link regardless. Thus the coefficient per middle band is at most

    (1−7rho)/2 + (1−rho)/4 = (3−15rho)/4 < 0.

For rho=7/16 this is −57/64. The four boundary sites cannot pay for arbitrarily many middle bands. This completes all uses of the changed four-link estimate in the cited finite and congruence reductions. The tree phase argument still has successive bivalent strings of length at most four from §3 above; it did not use the number of links in a rigid band.

The final invariant-exhaustion averaging only needs a fixed positive rho and sublinear F^*, so its bound on branch bases/marks implies the identical zero-intensity contradiction. Thus with the upstream hypotheses preserved the concentrated proof supplies (2) for every (1). We do not independently certify the whole infinite proof here.

## 5. Actual degree-budget consequences at a true small-order minimum

Take rho=7/16 henceforth for clean rational constants. In the second alternative of (2), let X be the paying sites with d_B(v)>L. The genuine ordinary rounded demand obeys

    c(B) = b − sum_v max(0,ceil(d_B(v)/2)−2)
         <= − b/7 − (8/7)F(a) − ((L−4)/2)|X|.                  (6)

Indeed each site in X pays at least (d_B−L)/2+(L−4)/2. This sharpens the original −b/49−(50/49)F(a), retaining an additional explicit per-paying-site term.

If B is strictly below the true one-defect minimum N, every subgraph is 2-degenerate (otherwise it supplies a smaller min-degree-three graph); hence m_B<=2a−3 for a>=2. Since c=2a−m_B−o_B/2, where o_B counts actual internally odd sites, (6) gives

    o_B >= 6 + (2/7)b + (16/7)F(a) + (L−4)|X|.                 (7)

This forces actual odd-degree mass in the same bounded negative region; it does not transfer to a claimed actual order bound. It rules out concentrated negative demand with too few odd sites.

Now suppose B is in an **order-then-size minimal** true one-defect graph H. By the known terminal comparison, all ambient high vertices (degree at least four) are independent, and the possible ambient degree-two defect has only cubic neighbors. Let b_3 count bivalent sites of B whose ambient H degree is three, b_* the remaining bivalent sites of B, b=b_3+b_*. Write C_full for the vertices of B with both ambient and internal degree three; they retain their full original physical stars. Every paid site v in X is ambient high and has only original cubic neighbors. Its B neighbors are therefore either C_full (internally degree three) or one of the b_3 bivalent cubic sites; min degree in B is two. Each b_3 site can pay for at most two such incidences. Consequently the number I of actual edges between X and C_full satisfies

    I >= L|X| + E_L(B) − 2 b_3
      >= L|X| + (2/7)b_3 + (16/7)(b_*+F(a)).                 (8)

Every such edge is original and is retained in B, so no artificial folded stars have appeared.

Remove **all** bivalent sites of B. The aggregate high-degree excess above L at the old payers X in this remaining induced core is still at least

    sum_(v in X) (d_(B−ports)(v)−L)_+
                   >= E_L(B)−2b_3
                   >= (2/7)b_3+(16/7)(b_*+F(a)).              (9)

This does not claim B−ports has minimum degree three; some other full cubic neighbors of ports may have lost a necessary incidence. It shows that the high-excess payment itself cannot disappear merely by deleting the low vertices that it was compensating. Compared to the original coefficient, the guaranteed retained b_3 excess has increased from 2/49 to 2/7.

## 6. Recover genuinely private high-hub arms; handle multiple payers separately

For u in C_full let lambda(u)=|N_B(u) intersection X|, at most three. By square exclusion any two payers share at most one such neighbor, so

    sum_(u in C_full) binom(lambda(u),2) <= binom(|X|,2).

In particular

    |{u in C_full : lambda(u)=1}| >= I − 2 binom(|X|,2).        (10)

Indeed for lambda>=2 the total contribution lambda is at most twice its number of payer pairs. This is useful if the excess is paid at relatively few high sites: most of its full cubic incidences then occur at sites exclusive to one payer within X. They may still meet high sites outside X, and we do not discard those incidences.

Regardless of the number of payers, some actual v in X has at least I/|X| fully cubic neighbors in B. The graph induced by N_H(v) is a matching plus isolated sites, since a path of two edges between three distinct neighbors together with v gives a square. Choose an independent subset U of those full cubic neighbors of cardinality at least half their number. For each u in U keep its genuine full star, naming its two other neighbors a_u,b_u. These are distinct, both edges lie in B (u full), and the triples {u,a_u,b_u} are disjoint for different u: a common off-v neighbor would yield a square with v, and no a_u or b_u is another chosen u because U was independent. At most one of a_u,b_u can be another neighbor of v, since two such incidences form a length-two path in N_H(v). Thus at least one leaves that neighborhood.

We obtain one high receiver with at least

    (1/(2|X|)) [ L|X| + (2/7)b_3 +(16/7)(b_*+F(a)) ]

fully private three-arm stars (one edge to v and two private other incidences) in the actual bounded region, and in particular a bank of as many distinct genuine two-edge exits beyond its neighborhood. These are actual structures available to the existing marked-pair, projection and high-hub routing arguments. Nothing is claimed about a simple closed route using all the stars at once. Their next connections to other payers and the degree deficits outside B remain to be controlled.

Unlike the ordinary rounded deficit, (8)–(10) give a strong supply of **ambient full cubic** sites on the very same paid block. They also identify the obstruction to using the supply: if X grows comparably to the star bank, the exclusive-label lower bound may vanish, and even for one payer the two off-hub tips need not have a compatible connecting path.

## 7. Verification and scope

The finite check independently evaluates the rational inequalities at rho=7/16 through N,m,e<=1000 and the parent parameter bounds in finite ranges, without executing repository programs. The exact residue-eight/linear arguments above cover all higher values; the finite table is a control, not the source of unbounded validity. It records 15,939,498 string choices and 15,828,863 cycle choices, the N=5 and N=3 exceptional counts, all allowed e values through 32, and the two-ended cap sign. The general coefficient argument is written conditional on Mabel's full underlying proof. At rho=3/7 equality may survive and is not claimed. No numerical K, unrestricted order ceiling, actual counterexample or Lean proof is supplied.

The new sharpening concentrates more actual high-degree payment on the same bounded two-connected piece, surviving removal of its defective ports. Next use the many private full cubic stars to bridge to actual small-order cycle closure, or exploit the boundary constraints from many distinct paying sites. A bounded highly negative rounded region is still not itself an actual minimum-degree-three graph.

## 7. Parallel cubic progress: an absolute shell-volume bound independent of cut depth

Credit the background localization finding delivered during this pass. The following direct written application of Mabel's original rounded quota is independent of the coefficient sharpening above. It extends Pass 662 without introducing a new compactness constant at each level.

Let G be connected bridgeless and cubic except for possibly one bivalent root r (if cubic choose any root). Let L be the set of all **inclusion-minimal original physical** connected shores avoiding r with exactly two crossing edges. They are disjoint by the elementary cut argument of Pass 662. Choose one actual internal edge e_A for each such A. Since every site of a shore avoiding r is originally cubic and its boundary is two, a singleton or two-site connected shore is impossible in a simple graph (equivalently, m=(3n-2)/2 exceeds the possible internal edges at those positive n). Thus each A has a real internal edge.

For any vertex set U avoiding r (not necessarily connected), apply the bounded rounded quota in the **actual induced** graph G[U]. Let d_U be the number of sites of U adjacent to its exterior in G, and l_U the number of original minimal shores wholly contained in U. A quota core B in G[U] has internal min degree two and originally cubic sites, so c(B) equals its number of bivalents <=2. For S=V(B),

    b(B)=|delta_G(S)|+2*(number of original internal G edges omitted from B).

S avoids r; since G is connected bridgeless the nonempty cut has size at least two. Equality follows, no internal edge is omitted, and S itself is a connected two-edge shore. It contains an inclusion-minimal original shore A (finite descent). Because B is induced, B contains e_A. Hence choosing the edges e_A for those l_U shores is an actual hitting set for all bounded quota cores of G[U]. Its deficient sites are precisely d_U. The quota gives

    |U| <= C(d_U+l_U).                                          (11)

No comparison to a smaller order minimum is needed. If U contains r, additionally place at most two incident edges at r into the hitting set, leaving at most one incident edge in the remainder (cubic or bivalent r); any remaining two-connected core avoids r. Count d_U as the actual deficient count in that case and add 2 on the right of (11). In particular n<=C(|L|+3).

If S properly nested in T are two original physical 2-cut shores avoiding r, take U=T minus S. The cut of U consists of at most the four incident edges from their two boundaries, and (11) yields

    |T minus S| <= C(4+l_(T minus S)).                          (12)

Thus leaf-free annuli have **absolute physical size <=4C**, independently of the order of the bottom core. Every block of floor(4C)+1 strict inclusions in a chain S_0⊊...⊊S_h must introduce at least one new physically disjoint original minimal shore in its annulus (strict inclusions add at least one vertex apiece). In particular there must be at least floor(h/(floor(4C)+1)) such distinct leaves along the chain, not all hidden in the innermost shore. More generally an outer physical two-cut shore minus k disjoint two-cut holes has size <=C(2(k+1)+l_U). Any quotient cut must first be lifted to its actual physical cut before applying this estimate.

If Q is the union of the original minimal shores and r, applying (11) to distance tails U_i={vertices at distance at least i from Q} gives a stronger variant of Pass 661 exposure: l_(U_i)=0 for i>=1, so |U_(i+1)|<=(1−1/C)|U_i| and every site lies at distance O(C log(2+n)) from Q. The remaining obstacle is to route the newly introduced leaves compatibly in one actual terminal test as the depth grows; (12) does not give a uniform depth ceiling on its own. The background structural controls on 50 synthetic bridgeless cubic graphs checked 137 actual two-cut shores and 94 strict annuli, but these fixtures need not be dyadic-free and do not evaluate C. This proof is the actual set/cut argument, not a conclusion from those samples.
