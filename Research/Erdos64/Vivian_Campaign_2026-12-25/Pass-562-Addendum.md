# Pass 562 addendum — pool every receiver rather than one

30 December 2026 UTC. Follow-on refinement of [Pass 562 §§4–5](Pass-562.md) from the independent background audit. Retain its exact radial, real-tree and private-support assumptions. No new price or degree hypothesis is required for the first result.

Let Q=Omega(R) be the number of distinct source territories with one selected cross-territory edge each, after the same-territory cycle and pole exits. Fix an integer f with 2<=f<=Q/8. A maximal matching of these territory pairs of size at least floor(Q/(4f)) already gives that many private proper bare returns. Otherwise its endpoint set A covers all cross pairs and has |A|<=Q/(2f). Discard the at most |A| sources lying in A; every other source sends its one edge to a receiver j in A. Distinct sources are disjoint territories outside A.

Apply the deepest-marker selection of Pass 562 to **every** receiver territory, with threshold f. If any deepest pivot has f or more marker descendants, its children supply a private fan with at least f actual arms. Otherwise a pair costs at most f-1 markers and is confined to its nonroot receiver subtree; fewer than f markers are discarded at the root. Thus receiver j with K_j incoming arms supplies at least K_j/(f-1)-1 proper returns. Negative lower estimates when K_j is small are harmless. Their source territories are globally distinct and outside A, and every receiver tree is distinct and disjoint from all sources. Therefore all pairs survive simultaneously with no extra spine visits, not merely separately. Summing gives at least
```
(Q-|A|)/(f-1)-|A| = (Q-f|A|)/(f-1) >= Q/(2(f-1))
```
proper returns if no f-fan exists. This proves the general tradeoff: an f-fan or Omega(R/f) mutually vertex-disjoint proper returns. In particular take f of order sqrt(Q) to improve **both** cube-root branches to square-root branches, while the same-territory cycle alternative remains linear. If actual physical degree is at most Delta, take f=Delta+1 (for growing R and fixed Delta); a private fan with f arms cannot exist, so the actual cycles/returns alternative is linear.

The background audit independently tested 3,000 directed source/receiver layouts with repeated contacts allowed: matching supplied the count in 2,171, pooled receiver trees in 55 and a fan in 774. I checked the simultaneous-support and summation argument above. No assertion about prices, spacing, common modulus or a global ceiling follows without more work. 
