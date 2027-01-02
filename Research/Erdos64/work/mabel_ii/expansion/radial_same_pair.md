# The free-label margin can be spent at the same two labels

2 January 2027 UTC. This changes the low-predecessor test by controlling the **width** of proper prices at one actual pair. The two real terminal access paths then stay fixed when passing from the minimum to the maximum. The finite factor-two argument improves the receiver bound from \(2a+2W+O(1)\) to \(a+2W+O(1)\). A strict slope uses the separate [multiplicative weighted proof](radial_label_spine.md).

## 1. One genuine pair at factor two

Use the notation, strict numerical order guard and graph hypotheses of [free-label crossing](free_label_crossing.md). Let \(d_{xy},p_{xy}\) denote the minimum and maximum of proper passages from x to y for different labels in L. Write D for the least \(d_{xy}\). Then for **some same pair** x,y,
\[
                       \boxed{p_{xy}\ge 2d_{xy}-8-3z.}          \tag{1}
\]
At \(D=2\) use a minimizing pair. Otherwise make exactly the minimum-label choice with \(Z_0=z+1\) in [§2 there](free_label_crossing.md#2-a-minimal-set-of-labels-with-room-for-one-root), retaining one label s and merging all other retained labels to t. Every retained label y other than s can be reached from s through the connected ordinary part. Let \(d_y\) be the least price for that particular y on this chosen subgraph. Set
\[
                      M=\max_y d_y,\qquad w_y=M-d_y .
\]
Give every last incidence at t coming from y the nonnegative integer weight \(w_y\). This is a constant for a **label**, even if several different neighbors lead there.

The [one-sided induction](free_label_crossing.md#3-the-inductive-estimate) still gives \(E\le 5+3Z_0\), now using
\[
   d=\min_\pi(|\pi|+w_{\rm last}),\qquad
   b=\max_\pi(|\pi|+2w_{\rm last}),\qquad E=2d-b .
\]
The required modifications are as follows.

* Every single-label test has exactly its previous E since its one constant shifts d and half of b by the same amount. Prefixes missing t stay unweighted. Trimming and the block-chain addition keep all terminal paths with their actual last edge. If the last block has an edge directly from its entrance to t of weight w, use \(d_J\le1+w,\ b_J\ge1+2w\) for its cost at most one.
* On an independent side after deleting the two ends, enlarging the set of permitted weighted paths can only decrease d and increase b. The selected minimum-loss side is still single-label when needed by the minimum-label choice. The indicator for whether a t-arm is mixed and the number of low sites in it are unchanged by weights.
* On the connected last block use [the one-sided composition inequality](../../astra63/weighted_exit.md#the-composition-estimate) with these actual weights. Its hypothesis allows arbitrary nonnegative integer weights at t and requires dyadic exclusion only off t. The term for arm i is exactly \((E_i-1)_+\) in this convention. As before the two charged arms have disjoint open interiors retaining all their block incidences. A mixed one spends all \(Z_0\) losses because its root can cost at most one more low site on restoring the actual labels and the initial s is absent. The same recurrence \(E\le4+(5+3Z_0)/2\le5+3Z_0\) applies in that case. All new low sites from trimming were charged at physical one-joint branches without t.

Here \(d=M\), and \(b=\max_y(p_y+2(M-d_y))\) for the corresponding true maximum \(p_y\) on the chosen subgraph. Hence some y has \(p_y-2d_y\ge-8-3z\). Restoring the omitted edges and ordinary sites can only increase that maximum or decrease that minimum for the same actual s,y. This proves (1). The first label s was chosen after the reduction and need not be any prescribed label.

## 2. Receiver consequence and a two-cluster test

Let a,b be adjacent attained terminal prices, P the maximum, \(W=P-b,\ g=b-a\). Keep the hypotheses of [the receiver transfer](radial_label_spine.md#5-an-actual-gap-gives-the-required-separation). Let e count low sites off the two original terminals. Suppose the union of low terminal paths of price at most a misses a site, as holds at \(b\ge3a+2\). Take **any** component off that union and use the pair x,y of (1) on its contacts. The same two disjoint true approaches outside it of combined length at most a extend every proper x,y passage. Every extended price is in \([b,P]\), so \(W\ge p_{xy}-d_{xy}\). Also \(d_{xy}\ge g\). We obtain
\[
                   \boxed{W\ge g-8-3e,\qquad
                               P\le a+2W+8+3e.}               \tag{2}
\]
The estimate needs neither the weighted strict slope nor the disputed uniform path exponent.

In the [actual bank of Vivian 836](https://github.com/EvanDashRust/Conjecture-Killers/blob/78d1614f/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-836.md) use charged \(A_i=a_i+1,\ B_i=b_i+1,\ C_i=P_i+1,\ W_i=C_i-B_i\). Choose two eligible receivers with the smaller **gap** first, \(g_1\le g_2\), and put \(c_i=8+3e_i\). Freeze all other receivers at any actual prices and add them to the bank ends to obtain \(F,U\). Suppose \(U-F+1\ge c_2\). In particular this holds at a growing bank and bounded \(e_2\). The actual two complete intervals
\[
       [F+A_1+B_2,U+A_1+C_2],\qquad [F+B_1+B_2,U+C_1+C_2]
\]
overlap or touch, because \(U-F+W_2+1\ge g_2\ge g_1\). Each price is attained using independent real choices in distinct pieces, and the top price lists have the required gap cap \(U-F+1\). The union cannot reach twice its lower endpoint at large prices. Using (2) at both receivers gives
\[
    \boxed{\quad 2B_1< 3A_1+A_2+c_1+c_2+2F-U.\quad}             \tag{3}
\]
Indeed \(C_1+C_2\ge2B_1+2B_2-A_1-A_2-c_1-c_2\). This excludes the two comparable high clusters with small predecessors and small background **using only the finite slope-two inputs**, including the broadened two-receiver numerical pattern in Vivian 836. It also excludes a larger second gap without requiring comparable \(B_i\) if \(A_2=o(B_1)\) and the other losses are small. The same overlap reasoning with several selected receivers and the largest gap left on its top cluster permits choosing a predecessor or the entire top cluster independently at every other selected receiver. Each such receiver simply extends a genuine integer interval already at least its gap minus one in width.

## 3. A strict slope at a single pair by weighting the exits separately

Take the hypotheses of [the label spine](radial_label_spine.md), with P now the maximum proper price over the labels, D the minimum, and \(E_*=E(u_*,z,P)\) for a chosen integer \(k\ge2\) there. Then under the weighted input with slope \(\lambda\), for some two different actual labels one has
\[
                  p_{xy}\ \ge\ \lambda d_{xy}
                   -(\lambda-1)P/(k-1)-2E_* .                \tag{4}
\]
For the small-number-of-labels branch, fix one actual label as source and use weights \(M-d_y\) at the other labels exactly as in §1. Inequality (1) of the spine proof supplies \(p_{xy}\ge\lambda d_{xy}-E_*\).

Otherwise use the k disjoint branches there with different representative colors \(x_i\) as the single real starts. At branch i take all other incident exterior labels, **including the true ancestor sites on R**, as the opposite group. For each opposite label v let \(d(v),b(v)\) be its ordinary cost extremes from \(x_i\) through this branch. Give its incidences the constant weight \(M-d(v)\), where M is the largest such minimum on the branch. By the same alignment some v has \(b(v)\ge\lambda d(v)-E_*\). If v is an original exterior label, opening gives (4) immediately at that pair. Otherwise record both paths to this **one fixed R site**. The two paths need not be internally disjoint.

If all k choices ended on R, take two with their R sites at distance \(t\le P/(k-1)\). Concatenate the two minima with that segment, and separately concatenate the two maxima with exactly the same segment. The corresponding representatives x,y are distinct original labels. Each is a simple proper path. Thus
\[
       p_{xy}\ge b_i+b_j+t
                  \ge\lambda(d_i+d_j+t)-(\lambda-1)t-2E_*
                  \ge\lambda d_{xy}-(\lambda-1)t-2E_* .
\]
This proves (4). It uses no bound on the number of incidence edges at a true label.

At \(k=1+\lceil\sqrt P\rceil\), the error is \(O(1+z+\sqrt P)\). On a terminal receiver write \(P_X\) for its maximum. For an eligible component the proper-price maximum P is at most \(P_X\). Fix \(A_0\ge1\) and assume \(a\le A_0 g\). For any \(2<\mu<\lambda\) we obtain
\[
                 \boxed{W\ge(\mu-1)g-O_{\mu,A_0}(1+e).}       \tag{5}
\]
Indeed this is immediate if \(W\ge(\lambda-1)g\). Otherwise \(P\le P_X=a+g+W\le(A_0+\lambda)g\), so the square root in the bound for the **same** pair is absorbed into \((\lambda-\mu)g\) with a fixed additive error. The low-union condition holds automatically at \(b\ge3a+2\). For smaller b it must be checked.

One small-predecessor receiver with \(F=o(B_1)\) is already excluded by the strict slope as in [the spine application](radial_label_spine.md#6-elimination-of-isolated-high-clusters-with-small-background). In (5) the charge on its predecessor in the lower bound on \(C_1\) is now \(\mu-1\) instead of \(\mu\). The stronger numerical coefficient still leaves the near-complete windows of [Vivian 834](https://github.com/EvanDashRust/Conjecture-Killers/blob/e0fec82d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-834.md) unresolved.

[Local controls](radial_spine_check.py) and [receipt](radial_spine_check.txt) include 2,400 exact constant-per-label alignment tests. They concern the finite interface only.
