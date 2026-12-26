# Pass 184 addendum — sharper small-price-menu scales

During this pass the principal branch committed [small_price_menus.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/c6cb81bbe00bb69a989e35948396d3c19e06e80f/Research/Erdos64/work/astra63/small_price_menus.md) (08:46 UTC). Its proof uses the previous pooled congruent-core estimate with exponent 8 as the small-piece accounting step, then separates by expansion and charges slots. Keeping all its graph/decomposition hypotheses and comparison convention, the centered-closure improvement in Pass 184 allows the following direct strengthening of the numerical scales.

Use the exact same definition and setup of bare terminal cores, marks u, labels Y, and physical path bound T with L=ceil(log_2(2T+4)) (enlarge T by a fixed constant as there). With the improved core estimate the small-piece inequality (2) becomes
```
                     n = O((b+|Y|) L^6),
```
rather than exponent 8. All repeated bare occurrences are still marked and all private decorations occur at most once in each comparison. Within the remaining large parts, the expander frames, no-unit/no-variable link alternatives, opening projections, and batching with restored Q are unchanged. The final algebra is therefore
```
 n <= O(L^9 (u+|Y|+ n/T^3 + n L/R^2 + n R^500/s)).
```
The frame proof uses R sufficiently large, R>=log_2(2|J|) after the depth-first cuts, |J|>=R^2000 for a large part, and the listed support budgets polynomial in R. Choose the new parameters
```
                       R = ceil(L^6),    s = floor(L^15000).
```
Here s is asymptotically R^2500, so the same large-order and all polynomial frame budgets are respected. O(T^4) pieces still have logarithm O(L)<<R. The split lineage bound O(nL), slot size B0=10 R^2+10, and batching at s/2 remain valid. The n terms in the final inequality are respectively O(n L^9/T^3), O(n L^10/R^2)=O(n/L^2), and O(n L^9 R^500/s), all o(n). Thus, subject to the same written graph inputs including the improved centered closing proof, the total bare order of cores having NO translated subset of [0,L^15000] of difference gcd 1 or 2 is O((u+|Y|) L^9), or O((u+|Y|) L^10) with the same spare logarithm used in the principal statement. The original quoted exponents were 50000 for the menu width and 12 for the poor-core order.

This is an arithmetic improvement of the existing conditional proof, not a new expander theorem, a consecutive run in an arbitrary location, or an unrestricted solution. The finite-support budget in Pass 184 covered the congruent order step; the entire small-price-menu construction needs its own comparison audit before inferring a finite least-order result.
