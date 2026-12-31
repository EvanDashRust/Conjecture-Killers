# Pass 669 — A stretched-exponential order charge for unchanged cut classes

31 December 2026 UTC. **A uniform sublinear bound on the size of every genuine physical series class in a hypothetical minimum.** This complements Mabel's recent penalty for changing cut class. It is a restriction relative to the order of the minimum, not an absolute upper bound on that order. The key inputs are the Pass 668 interval seed and Mabel's new degree/width-independent signed interval and escape estimates at 87d07584. Their written dependencies are not new end-to-end Lean proofs. We give all additional physical series and exceptional-root accounting explicitly.

Mabel initial 38aac6b7 (first_over.md), latest 185a4b6 (fork_exposure.md), after 74a80e9f (signed_marker.md). The newest fork argument forces additional heavy slots at almost every sufficiently deep plain-binary node by simultaneous low-price interval exclusions; it does not yet yield a uniform absolute height bound. Those newest files give further marked logical access using the signed test without a width hypothesis, including a first logical length above a small cutoff; they do not themselves bound an arbitrary specified physical terminal gap. We use the preceding signed_global_tradeoff.md and signed_escape_without_width.md, not the newest marker induction. Clarence and Eastern unchanged at the initial check (83e99751,55ced8de).

## 1. A full physical series class has bridge-free components

Use the true least finite simple dyadic-free one-defect H with order N as in Pass 668, 2-connected and bridgeless, with at most one bivalent vertex q. If none take an arbitrary designated root. For a full equivalence class Q of k>=2 physical edges, the genuine quotient after removing all Q is the cycle of k connected physical components from Pass 668 §1. Its ports are distinct except for the possible singleton q component. A nonroot component is an ordinary two-defect body by the minimum order comparison; the q-containing component has at most one additional bivalent.

Here is an additional useful structural fact that sharpens the connector accounting: **no component of this full class quotient has an internal bridge**. For suppose f were a bridge of a component. Each of the two sides of f contains one class incidence; otherwise f disconnects the full H, which is bridgeless. Every original simple cycle using a class edge traverses the component between the two ports, and so uses f. Conversely a cycle using f cannot be internal to the component (f is a bridge there) and thus must use a class edge. This makes f series-equivalent to Q, impossible since f was not one of the removed class edges. This applies even at high-degree vertices or at the possible defect. In a cubic host the nontrivial components are therefore themselves 2-connected, since two nonbridge blocks sharing a cut vertex need at least four incidences there. In a general host they may have a chain of nonbridge blocks meeting at high-degree joints.

There are no hanging blocks away from the chain between a component's two ports: any such branch is disconnected in the original H after removing its attachment site, contrary to 2-connectivity (all its class exterior incidences are at the two terminal sites). Each nonbridge block with its actual chain ends is an ordinary two-terminal 2-connected physical body of order less than N, except possibly the block containing q internally in the q-containing component. All ordinary block internal degrees are full (their only exits are the chain ends). Their terminals have degree at least two inside the block and both must be bivalent by the smaller one-defect comparison. A q-containing nontrivial component has q internally, since if one q-edge belonged to Q then both would, leaving singleton q. Since no internal bridge exists, q cannot be a shared joint between two nonbridge blocks. There is at most one exceptional block, which is 2-connected with two terminal roots of degree at least two and at most one extra internal bivalent q. It too is strictly smaller than N. These prerequisites are exactly what is needed for applying the two different signed estimates later.

Let m count **all ordinary nonbridge blocks** across the components, and e be 0 or 1 according as an exceptional q-block is absent or present. Write n=m+e. The k ring connector edges are real. Within each component consecutive nonbridge blocks are joined by actual vertex identification, with no additional bridge edges by the full-class argument above. Every component other than possibly singleton q contributes at least one block, so n>=k-1, and m>=k-1 (when q lies in an exceptional block, all k components are nontrivial, hence n>=k). Let

    z=n-k.

We have -1<=z<=n-2<=m-1. The only z=-1 case is possible with a singleton q; otherwise z>=0. For each terminal block take its charged menu X_i=1+L_i, charging one to its actual physical port passage. When there is an exceptional block charge its menu X_e in the same way. As opposed to introducing virtual edges in a graph, these charges simply express the original lengths. The entire actual simple cycle-length set through Q is

    A_Q = (Σ ordinary X_i + X_e if present) - z.                (1)

Here all block passages are independent (successive chain ends are their only common sites, one visits each joint once), and each physical ring connector is used once. In the singleton q component there is just a trivial internal passage. The equality follows also by summing the exact component menus from Pass 668. Since H is dyadic-free, this actual sum minus z contains no dyadic.

Put P=sum over ordinary b_i=max X_i. If c is the circumference of H, (1) gives

    c >= P−z >= P−m+1 >= P/2,

since every b_i>=2 and the exceptional block, when present, can only add a positive term. Hence P<=2c<=2N. This is a real cycle maximum budget, not a bound on physical volume of the constituent blocks. The cases m bounded need no asymptotic estimate; below we take m large.

## 2. Signed interval inputs at their exact scope

The Pass 668 seed and charged proportional margin are used for the ordinary 2-connected blocks:

* Each ordinary X_i has both parities and two prices differing by one or two (true terminal comparisons). The written/computer-assisted multiplicative and third margins yield an absolute delta>0 with
  b_i−2a_i>=delta b_i (a_i=min X_i).
* Mabel's signed_global_tradeoff.md (87d07584) states that for any **ordinary 2-connected** raw of order <N with uncharged terminal menu L, minimum d and maximum p, the best signed excess satisfies
  E(L)>=gamma d−K p / 2^(2 beta sqrt(log_2 p)),
  for some absolute beta,gamma>0,K, with no hypothesis on width, maximum degree or order-to-price ratio. Constants can be enlarged at small p. This ensures a full actual interval in L with that signed excess; it may be far above d. In the charged X=1+L the excess loses one. We need only a weaker consequence
  E(X)>= −K p/2^(2 beta sqrt(log_2 p))−1.                       (2)

In particular (2) is applied only to these actual ordinary 2-connected blocks, not to a three-defect or merely connected series component. This distinction is why §1 unpacks the whole ring into physical nonbridge blocks.

We reserve the exceptional block for the separate signed-escape argument. We do not assume (2) for it. It has the one-spare detour margin b_e−2a_e>=−1 in charged units, by the two-connected spare_detour.md theorem (b>=2d in physical units). This is sufficient if its whole menu can be absorbed by an interval.

## 3. A signed complete interval in an arbitrary independent list of ordinary blocks

This is the main sum lemma. Let m ordinary 2-connected blocks as above have sum of charged maxima P (any independent list, not necessarily a full ring). There are fixed absolute constants A,K_1,c_1>0, with beta as in (2), such that if m>=A sqrt(P) and m sufficiently large, their sum contains a consecutive actual price interval of signed excess at least

    c_1 m − K_1 P / 2^(2 beta sqrt(log_2(m/8))).                 (3)

The same construction, when supplied one optional exceptional 2-connected block, either absorbs it or allows the following explicit extra signed cost: at most one if it has a nonnegative uncharged signed interval, or at most its charged minimum a_e otherwise.

Proof. Write G=ceil(2P/m). At least m/2 ordinary menus have maximum <=G, so their adjacent gaps are <=G. Take q=G+1. Choose A large enough (depending only on delta) that

    m/2 >= 2(1+delta)q/delta.

This is valid for m>=A sqrt(P), since P>=2m and q<=2P/m+2<=3P/m. Call the menus of maximum <=G the good bank; let B_good be the sum of their maxima. Seed with the q cheapest good menus, of total maximum B_seed<=q B_good/(number good). By Pass 668's linear seed (G independent unit/two-step pairs, plus one reserve giving an odd adjacent difference <=G), their sum contains a full consecutive integer interval of width at least G. Its signed surplus is at least -B_seed. Append the remaining good menus, then greedily append any other full ordinary menu with maximal adjacent gap at most current width plus one. If an exceptional menu is present, also append it whenever that gap test passes. Such additions preserve a full interval with extreme endpoints shifted by the true extrema of that menu. Each ordinary addition gains signed excess at least delta b_i; the exceptional full-menu addition loses at most one.

At the first stopping point let B_abs be the sum of ordinary maxima absorbed (including seed and good bank). Then B_abs>=B_good>=m. Also B_seed<=delta B_good/(2(1+delta))<=B_abs/2. As in Pass 668 the resulting signed surplus is at least delta B_abs/2−1 (use the harmless one-unit loss even if no exceptional menu was supplied/absorbed), and its width is at least B_abs/4: all absorbed ordinary nonseed menus contributed spread at least half their price. Consequently every still-unabsorbed ordinary menu has gap > B_abs/4+1. Its uncharged maximum p_i=b_i−1 is at least m/8 for large m. Their number t is at most 4P/m because each maximum is at least B_abs/4. Put S_m=2^(beta sqrt(log_2(m/8))) for m>=8.

Now do **not** require those remaining large-gap menus to fit our interval by raw gap. Instead insert the complete actual interval from each one's separate signed estimate (2). Complete integer intervals add to a complete interval with additive signed surplus; no overlap or spacing assumption is needed for this second stage. The total ordinary loss is at most

    K P/S_m^2 + t <= K P/S_m^2 + 4P/m.

Since S_m^2=m^o(1), the second term is absorbed by the same error for all sufficiently large m. Combining the bank surplus and this estimate proves (3) after adjusting fixed constants (and absorbing the constant one into the error or taking c_1=delta/4). The improved interval is a genuine subset of the sum of actual terminal menus of the constituent blocks. No claim is made about keeping the original minimum path in its interval.

If the exceptional block was greedily absorbed it already paid at most one in the preceding computation. If it was not, and its uncharged menu has signed excess >=0, append that full actual charged interval; its excess is at least -1. Otherwise we may simply fix the shortest passage, whose charged singleton subtracts a_e. All options were drawn from its original menu; we have not suppressed its three-defect condition into an ordinary signed estimate.

This proof uses a bank of moderately priced blocks to construct the first true wide interval, then the large-gap *signed* estimate rather than a hypothetical universal density bound for the rest. In particular it treats high-price sparse menus without assuming that all of their gaps are small.

## 4. A price penalty for the unchanged-class ring

Apply (3) to (1). Subtracting z from both interval endpoints changes signed excess by +z>=-1. The lower endpoint after this shift is at least four for all sufficiently large m: the ordinary charged minima sum to at least 2m, and z<=m-1. The exceptional contribution if present is positive, so cannot lower it. Thus every true interval with upper endpoint at least twice its lower endpoint would contain a dyadic. Recall the whole ring is a physical cycle menu, not an inferred power of a weighted loop.

If m<A sqrt(P) or m is bounded, it is already smaller than the stated asymptotic penalty. Otherwise (3) and (1) imply

    c_1 m <= K_2 P 2^(−2 beta sqrt(log_2(m/8))) + E_cost,         (4)

where E_cost is an absolute constant if no exceptional block exists, if it was greedily absorbed, or if its uncharged signed excess is nonnegative. In the remaining case E_cost<=a_e+O(1). Absorb the constant into c_1 m at large m when appropriate.

For any fixed 0<eta<2 beta the inequality (4) gives

    m << P 2^(−eta sqrt(log_2(2+P))) + a_e^*,                   (5)

where a_e^*=0 in all cases where the exceptional block does not carry the extra cost, and a_e otherwise. To check the inversion, either m is O(a_e^*+1) or we may absorb E_cost and get m<=K_3 P 2^(−2 beta sqrt(log_2(m/8))). If m is no larger than A sqrt(P), it also satisfies the P term in (5) at large P. Otherwise, were m to exceed P 2^(−eta sqrt(log_2 P)) times a fixed positive prefactor along an unbounded sequence, log_2 m>=log_2 P−eta sqrt(log_2 P)+O(1), so sqrt(log_2(m/8))>=sqrt(log_2 P)−O(1). Substitution gives the strictly stronger exponent 2 beta, a contradiction for sufficiently large P. Constants can absorb bounded P and m. This inversion is on actual maximum travel P, not on a logical step count.

For example, if the true minimum is entirely full (no bivalent vertex), every ring is ordinary and (5) gives k<=m+1 << c 2^(−eta sqrt(log_2(2+c))), since P<=2c. The same holds when the class contains the two edges incident with the one bivalent q, when q's component is a singleton and every constituent block ordinary. More generally if the exceptional block is absorbed or has nonnegative signed excess, no extra term is needed. The only remaining local case is a q-block with negative signed excess and charged minimum large enough to pay (4).

## 5. Physical order pays the exceptional minimum: unconditional sublinear class size

Use Mabel's signed_escape_without_width.md at 87d07584. Precisely, for a connected dyadic-free graph of order strictly below N with z_low vertices of degree below three, distinct terminals with minimum d, maximum p, interval width w and signed excess E, put R=1+ceil(log_2(1+w/d)). There are fixed positive eps_0,c_0 such that if

    E<=eps_0 d,    z_low+R<=eps_0 d,

then its physical order is at least c_0^2 d^2/R, via the disjoint long escape paths. No degree bound or hypothesis on width is imposed in this statement. This is a separate written theorem; we apply its order consequence rather than assert any new escape proof.

Suppose the extra a_e term in (5) really prevents the P bound: if m is not already within a sufficiently large constant of the P term, (5) forces a_e>=c_2 m for an absolute c_2>0. In this case the exceptional block was not absorbed and its uncharged signed E_e<0 (otherwise its interval would be charged with at most one loss). In that physical block the two prescribed terminal degrees are at least two and q is the sole possible internal bivalent; thus z_low<=3. Its true terminal minimum d_e=a_e−1>=c_3 m at large m, and its maximum p_e<N. Therefore

    R_e <= 1+ceil(log_2(1+N)).

If m<=A_1 log(2+N) for a sufficiently large constant A_1, it is already within the square-root error below. Otherwise z_low+R_e<=eps_0 d_e. The other signed condition holds automatically because E_e<0. Applying the escape theorem inside that exceptional, proper, actual block gives

    N >= |X_e physical sites| >= c_0^2 d_e^2/R_e
    hence m << sqrt(N log(2+N)).                               (6)

This argument does not pretend that the three-defect block is an ordinary raw; it uses precisely the more general low-site signed-escape theorem, with its hypotheses checked. If q is singleton there is no exceptional block and (6) is unnecessary.

Combining (5)–(6), we obtain for every nontrivial genuine series class, with the actual constituent-block count m,

    k−1 <= m
        << P 2^(−eta sqrt(log_2(2+P))) + sqrt(N log(2+N)),
    P<=2c<=2N.                                                   (7)

For any fixed 0<eta<2 beta, in particular

    k << N 2^(−eta sqrt(log_2(2+N)))                             (8)

for all sufficiently large N, with adjusted implicit constants. The square-root term in (7) is asymptotically smaller. Thus **even with a genuine original defect and unbounded degree, no one physical series class can occupy a positive fraction of a growing minimum's order**. The all-ordinary/no-extra-cost case retains the stronger circumference version (5). The constants in (7)–(8) are the absolute constants of the existing written signed and ordinary margins; they are not evaluated numerically here.

This is a uniform size penalty for the **unchanged cut class** in terms of N itself, without assuming bounded terminal gaps, bounded shell sizes or bounded constituent orders. It substantially advances Pass 668's conditional linear gap bound, but it is still a relative/sparsity restriction, not a constant upper bound on N. A growing H could use several growing classes and large side branches. It is also not a statement about the number of all possible cuts across different classes.

## 6. Local version: a long unchanged stretch pays its true closing travel

The independent list lemma also applies directly to stretches of the exact two-track decomposition in Pass 664/667. Take a consecutive sequence of same-class transitions, between distinct-class shells that have fixed real cap crosses, in an actual nested chain. Each such transition has one or two connected track components carrying actual distinct ports, all other sites full and strictly below N; none contains q because the shell avoids it. Their terminal block chains consist of ordinary proper 2-connected blocks, joined by at most k_i−1 internal bridges/identifications for k_i blocks. Include the true crossing edge at the inner end of each track (a persisting port contributes zero and no body). Thus the sum of through advances along the stretch is

    Σ charged ordinary block menus − z',

where z'>=0 is the sum of the missing unit joins (one charged edge per constituent; each actual internal bridge and final crossing repays one). All these physical block choices remain mutually compatible on the two through tracks. The count m of ordinary blocks is at least the number of strict transitions, since each nonempty shell in the same-class case includes a genuine track component with at least one nonbridge block. Put P equal to their total charged maxima; P<=2 times the maximum actual two-track travel across the stretch, by z'<=m and every b_i>=2.

Let q_close be the combined length of the facing lower and upper caps in the bounding distinct-class shells (or any other genuine independent closure of the two-carried terminal pairs in this particular application). Formula (1) of Pass 665 for facing caps says each simultaneous realization produces a simple cycle, now with through price plus q_close. This closes the two tracks into one cycle irrespective of their pairing. Apply (3); subtracting z' only improves signed surplus, while adding q_close loses q_close. Provided the stretch is long enough for min cycle length>=4, no dyadic implies

    m << q_close + P 2^(−eta sqrt(log_2(2+P)))                   (9)

for any eta<2 beta, using the same square-root case and inversion as (5). This is a local price bound, not an assumption that a short closing path exists. The length q_close may grow substantially; (9) says that any long unchanged stretch with cheap real caps cannot evade by merely adding cheap small-step bodies in series. It also gives a concrete reason the cap price, in addition to the reference-track price, matters in summing over many class runs.

For an entire arbitrary nested hierarchy, relative bounds (8) for each unchanged class and the stretched-exponential changed-class bound of Mabel's nested_cost do not automatically give a good total-depth bound: huge overlapping ring components may pay different class estimates. Equation (9) isolates the actual local travel on an interior unchanged stretch and its two bordering caps, allowing a future global packing argument to charge those physical supports rather than full overlapping rings. The open step is to prove the resulting total physical path/volume cannot continue to grow in an unrestricted minimum.

## 7. Additional context on Mabel's global signed pricing

At 38aac6b7 first_over.md extends signed pricing to the first qualifying **logical length** beyond a low cutoff using two end cuts, not to arbitrary physical gaps. At 74a80e9f signed_marker.md uses this and two private exits for a green terminal route of fewer than U=p/S^(1/2) logical steps under the starting signed-excess bound E_G<=C T, T=p/S², and if logical maximum reaches k=p/S^200, can also demand at least floor(p^(1/100)) steps. Pixel-level or absolute path bounds are not inferred from those logical lengths. These are written developments on the separate global signed/marked front. The present pass requires only the earlier stated signed interval estimate for ordinary 2-connected blocks, the one-spare signed escape order estimate, and the previous exact actual-cut structure.

## 8. Independent finite controls

Self-authored hosted JS constructs 90 bridgeless fixtures, including 30 designated bivalent roots and 32 high-degree hosts (real port identifications). They are not presumed dyadic-free. It enumerates 268 nontrivial actual series classes, 723 components, 30 singleton root components and 693 bridge-free nonsingleton components. It decomposes them into 663 ordinary nonbridge blocks and 55 exceptional root-containing blocks. All 693 individual component menus agree with exact block-chain sum menus, and all 268 full ring cycle menus agree with charged block sums minus z (by explicit enumeration of paths through a representative class edge). There are 13 ring cases with positive identification offset and 30 with offset -1. All 268 maximum travel versus actual cycle inequalities pass. The arithmetic checks separately verify 30 interval seeds, 30 exact synthetic interval inclusions after selective full-menu absorption, fixed interval choices in outliers, and the real connector subtraction (10 with exceptional component); and 2,857 arithmetic cases for the large-remaining-price scale and exceptional logarithmic error. They check structural/range arithmetic, not the applicability of Mabel's signed estimate or escape theorem to the arbitrary fixtures. No repository scripts or user computation were used and no new Lean proof is claimed.
