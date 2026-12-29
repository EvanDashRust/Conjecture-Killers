# Pass 406 addendum — connector sign, not physical price, controls the bank

29 December 2026 UTC. This strengthens [Pass 406, Sections 2–3](Pass-406.md) to arbitrary chosen physical connector lowers. Keep the same genuinely private connectors with distinct contacts on disjoint common-phase low cycles, all cycle marks <=X. Instead of a bound on each connector's chosen low w, require only that its chosen true interval has signed cost <=P, P>=1. In particular any connector of at most P logical edges using the ordinary chosen weak or bare intervals satisfies this **even when its physical price is enormous**. Let Z=3X+1+P, K>=4, D>16KZ, J_k=floor((kZ-1)/2), as before. The connectors' lower sum W is now unrestricted.

## Sector circuits

In any circuit of k>=4 through distinct selected cycles, the argument comparing long and short arcs with all other arcs long was independent of the upper bound on W: the smaller lower is at least 9D/4, the difference is in [D/2,D+floor((3X-1)/2)], too large for one band yet too small to jump between bands at powers >=2D.

For k=3 there are two cases. If W>=D/2, keep two long arcs and toggle the third; both resulting lower prices exceed 2D (the third short arc is positive). The same difference contradiction applies. If W<D/2, the all-long lower lies between 9D/4 and 3D+3 floor((3X-1)/2)+D/2, hence strictly between 2D+J_3 and 4D. This is forbidden. Thus the simple projection still has no circuits of lengths 3 through K after independently retaining one of five contact sectors per cycle. For q>=2 and K=2 max(2,ceil(log_2(q+1))), random sector selection and the breadth-first argument of Pass 406 still give at most 25(2q-3) distinct cycle pairs. No bound on the true connector lows or on their full maxima enters.

## Parallel multiplicity from the ordered contact metric

Fix one unordered pair of low cycles and partition its connectors by the two sector numbers of their contacts (25 classes). Consider two different connectors i,j in one class. Their short arcs on the two cycles have lower prices a,b<=D/4, and their combined connector low W=w_i+w_j may be arbitrarily large. All four actual cycle choices are still available.

If W>=5D/4, keep the long arc on the first cycle and toggle the second. Both prices exceed 2D, with difference incompatible with a dyadic-free band pair as above. So W<5D/4. With both long arcs the lower L is at least 3D/2 and less than 4D, and must therefore lie in [2D+1,2D+J_2] (a lower below 2D lies strictly above D+J_2). Write L=2D+e with 1<=e<=J_2; since L=2D+j_1+j_2-a-b+W,

    | (a+b) - (w_i+w_j) | = |j_1+j_2-e| <= Z. 

Here j_1,j_2 are the two original cycles' chosen offsets, not the connector indices. In particular this holds for **every pair of connectors in the sector class**. In cumulative contact coordinates (F_i,G_i) it says the L1 distance d(i,j)=|F_i-F_j|+|G_i-G_j| differs from the sum of the two connector lows by at most Z.

There are at most four connectors in this class with w_i>3Z/2. Otherwise sort five such connectors by F; distinct contacts on both cycles give distinct F and G coordinates. The elementary monotone subsequence lemma gives a triple i,j,k monotone in G (increasing or decreasing), for which d(i,k)=d(i,j)+d(j,k). Substituting the three inequalities yields 2w_j<=3Z, a contradiction. Among the remaining connectors with w_i<=3Z/2, every pair has distance at most 4Z, hence their distinct integer F coordinates have diameter at most 4Z and there are at most 4Z+1. Thus each sector class has at most 4Z+5 connectors. Summing the 25 classes and the distinct pair bound, the complete genuine private signed-connector bank satisfies

    #connectors <=625 (2q-3)(4Z+5).

This is independent of connector lower prices, full maximum prices, and ratios. It applies in particular to bounded-logical-length connectors between low cycles of large common phase. The lower phase threshold is in q, X, and the sign cap P only. There is still no claim that all encounters can be realized as disjoint genuine bounded-logical-length connectors, no bound on the common phase, and no unrestricted closure.

The attached independent control checks both low/high W cases including unbounded-size numerical lower prices, derives the pair metric bound from actual four-choice arithmetic, and checks the monotone-triple inequality. It is finite arithmetic, not a new Lean result.
