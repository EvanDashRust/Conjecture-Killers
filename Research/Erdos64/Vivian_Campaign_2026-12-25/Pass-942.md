# Pass 942 — Leviathan: signed exterior banks bound the cost of a covered expensive two-fan

The private detour bank of Pass941 can be installed **on the same original actual rail** with the same genuine endpoints. When that rail has a real complementary integer interval, the independent positive increments have a sharp collective budget. This converts the expensive-fan result into a new obstruction, rather than merely a lower bound on the size of its receiver. In the covered-cutoff branch, the minimum two-fan cost is bounded by O(h+t sqrt(h)), with no reference to ambient N or degree.

## 1. Exact absorption on one actual rail

Use the finite connected receiver graph and actual source w, targets R, shortest w-to-R route J of price t ending at r0, as in Pass939–941. We add a substantive hypothesis: there is a real exterior family of w-r0 simple paths of every integer price in [l,u], whose entire open supports miss the receiver containing J and all bypasses. In particular the exterior choices can be concatenated with each actual terminal path of that receiver. In the unweighted case these prices are actual edge lengths. For positive integer weighted formulations, the same arithmetic applies only where each edge price corresponds to the physical lengths of compatible simple paths.

Let W=u-l and E=u-2l. We assume E>=0. The original interval of actual cycle prices [t+l,t+u] avoids a dyadic power; its lower endpoint is positive and the original closures are simple cycles of length at least three. Let T be the next power of two above or at t+l. Since this entire interval is dyadic-free,
```
        T>t+u,     T<2(t+l),
        0<T-(t+u)<t-E .
```
In particular t>E. This is the exact available price slack above the original shortest rail.

Let P_i be any list of jointly private nonterminal rail bypasses of Pass941, with prices c_i, actual J-span prices a_i, disjoint closed spans and disjoint open supports missing J and R internally. The simultaneous substitutions of any sublist yield one genuine simple w-r0 path: the order on the original rail is fixed, each replaced J span is disjoint, and every bypass only uses its own endpoint span. Because J was shortest in the receiver, every increment delta_i=c_i-a_i is nonnegative (otherwise the one substitution lowers the shortest w-to-R cost).

If all c_i<h and h<=W+1, then delta_i<=W+1. Starting from [t+l,t+u], induction adds each independent choice {0,delta_i}; the two translated intervals overlap or touch. Therefore the full attained interval is
```
              [t+l, t+u+sum_i delta_i].
```
Dyadic avoidance requires sum_i delta_i < T-(t+u) < t-E. The sum of distinct rail span prices is at most t. It follows that every such physically compatible cutoff bank obeys the exact collective constraint
```
                   sum_i c_i < 2t-E <= 2t.                  (1)
```
The sum is over the same bypasses installed jointly, not over arbitrary independently attainable paths. In particular this bound applies to the private selections of Pass941.

## 2. A strengthened mass selection from the finite dual

Let F be the minimum actual two-fan cost from w to different targets in R. Use the finite optimum cover and its actual nonnegative dual weights as in Pass941. Require t<h/10, h<=W+1, and all internal extended-J sites covered by cheap (<h) bypasses. These are actual cutoff conditions. Take the larger parity sublist, remove the possible sink-ending interval, and filter out price <h/t and ratio c_i/a_i<h/t exactly as before. The remaining disjoint-span, dual-tight list has total price
```
                     C > F/2 - t/2 - 3h.                  (2)
```
Let n be its count; n<=t. Rather than choosing the first interval in each block as in Pass941, divide this ordered list into maximal successive blocks obtained by accumulating prices until they first reach h. Each complete block then has total price in [h,2h), with a possible terminal incomplete block below h. Write b for the number of complete blocks. Thus
```
                     C < 2hb + h.                          (3)
```
Choose every other complete block, taking a parity with k=ceil(b/2) blocks. In each chosen block choose an interval of maximum price. Between any two chosen blocks is a whole unchosen complete block: its dual-tight covered sites lie strictly between the actual selected rail spans, and total lambda-weight at least h. Thus the corresponding actual selected bypasses are physically internally disjoint by Pass941's dual-gap exclusion. Their J spans and endpoints are also disjoint. This selection yields compatible real paths, even when every candidate originally belonged to one enormous off-rail owner.

If the number of intervals in a chosen block j is n_j, its maximum price is >=h/n_j. Using the elementary reciprocal-sum bound and sum n_j<=t,
```
     sum selected c_i >= h sum_j (1/n_j) >= h*k^2/t.
```
This is a price-mass bound, stronger than selecting one arbitrary interval per block. No probabilistic disjointness claim is used.

## 3. Fan-cost obstruction

Apply the exact absorption budget (1) to this real selected bank. If b>0 it follows
```
       h*k^2/t < 2t-E,
       k < sqrt(t(2t-E)/h) <= sqrt(2)*t/sqrt(h).
```
If b=0 there is no selected complete block but (3) remains valid, and the desired bound is even easier. Combining (2) with (3) and b<=2k gives in all cases
```
        F < t + 8h + 8h * sqrt(t(2t-E)/h)
          <= t + 8h + 8 sqrt(2) t sqrt(h).                 (4)
```
This holds for each covered cutoff satisfying t<h/10 and h<=W+1. All constants here arise from direct integer and physical accounting. No maximum-degree or ambient size estimate is needed, nor the quantitative signed theorem.

In particular if the true two-fan cost is superlinear on this scale, a cutoff h comparable to t and satisfying the stated conditions gives at most O(t^(3/2)), an improvement over the elementary t*h covering bound. More generally let b_* be the largest cheapest price for straddling an internal J site. Whenever h=max(10t+1,b_*+1) is at most W+1, all sites are covered and (4) applies. A sequence with F much larger than t^(3/2) then has to pay a correspondingly high unavoidable-bypass threshold or else violates the actual exterior reserve. If instead b_*>=W+1, a single internal site forces an expensive bypass at the scale of the actual bank width, the uncovered case of Pass939. A terminal-ending bypass must still be closed via a real exterior return if it is used in a new receiver step.

## 4. Scope

This directly combines the user's independent geodesic-absorption criterion with the new physically compatible fan dual. It is not an upper bound on the maximum w-r0 path, nor an assertion that every large receiver has a costly two-fan. Conditions matter: signed excess E>=0, a real full exterior interval for these very endpoints, strict current dyadic avoidance, and a cutoff with both t<h/10 and h<=W+1. In an ordinary-bank family where E is a fixed fraction of W, t must already exceed E; a large W/t cannot be assumed automatically. When the covered cutoff is unavailable we retain the finite uncovered-departure alternative, not this fan bound.

The result rules out a concrete expensive-fan regime and exposes the exact remaining threshold/size/label dependencies. BC-WEAK and BC-STRONG remain open.

[Controls](check_pass942.js) and [receipt](check_pass942.txt) test the exact compatible-span absorption, maximum-per-block mass bound and constants, including low complete-block counts. The physical disjointness and bank hypotheses are justified in the text, not in the arithmetic controls.
