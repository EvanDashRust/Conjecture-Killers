# The ratio obstruction after stopping and two inner tests

30 December 2026 UTC. This combines the [ratio theorem](ratio_windows.md), [three-contact stopping](three_contact_descent.md), [adjustable return bound](adjustable_bare_tail.md), [first inner test](first_bare_rung.md) and [one-foot signed bound](one_foot_signed.md). These are written arguments, with finite checks of their individual steps. No part requires a change of the minimum order.

## 1. The density relative to the span

Assume a growing sequence of ordinary chains below N, each with maximum P and interval width at most \(P^{1-\epsilon}\), for one fixed positive \(\epsilon\). Choose the maximizing A and the section X exactly as in [polynomial span](far_bare_returns.md). Count m bare steps on X. Permit any further \(O(m^{1-\rho})\) deletions for the return test at a fixed \(\rho>0\). Use them together with the sparse nonbare return cut of that note, all protected ends and boundary contacts. Denote the entire deletion set by S. We can ensure \(|S|=O(m^{1-\rho'})\) for a fixed \(\rho'>0\).

For **every fixed** \(c>0\), choose sufficiently many scales as in [the ratio theorem §1](ratio_windows.md#1-scope-and-conclusion). At one of these scales d there are
\[
                            >m d^{-c}                             \tag{1}
\]
pairwise disjoint, entirely bare proper A-returns of span at least d, with an end on X and avoiding S. This is a ratio conclusion at selected **subpower** scales. The separate polynomial-span theorem does not assert that ratio at a fixed power of m.

Indeed use any sufficiently small fixed \(\lambda>0\), also below one quarter the stopping exponent \(\eta\) of [the selection](three_contact_descent.md#4-selecting-a-place-where-all-large-restorations-cost-only-a-bounded-count). In the contrary case, [the local window argument](ratio_window_structure.md) and [the tiered price test](tiered_cap.md) give \(\Omega(m)\) disjoint three-contact restorations at true threshold \(m^{1-\lambda}>D_{i+1}\), to \(o(m)\) labels. The high-price conclusion counts full restorations, with their individual successful folds. As in [the earlier placement proof](far_bare_returns.md#3-forcing-the-span), discard a bounded number for the boundary in a nonzero region. Each restoration base has its two other through incidences. The [actual stopping count](three_contact_descent.md#5-application-to-sparse-label-restorations) is \(O(h+1)=o(m)\) at h labels, a contradiction. The label count here can be much larger than \(m^{1-\rho'}\), which is why the proportional dependence on h matters.

One convenient sequence form follows by taking \(c=1/j\) for successively large fixed j, using a prescribed \(a_0<1\). Take m sufficiently large in each step, so that even the **smallest** test scale exceeds \((\log m)^j\). This works with arbitrary prescribed starting deletions of the indicated order. After selection,
\[
        \log\log m=o(\log d),\qquad d=m^{o(1)},\qquad
               k\ge m/d^{o(1)}.                               \tag{2}
\]
Here k is the number of disjoint returns. It suffices to take a subsequence. The scale can depend on the input and deletions.

## 2. Three possible outcomes

On such a subsequence at least one of the following families exists. Every family has size \(m/d^{o(1)}\) or larger, interpreted as a lower bound. All costs below count actual edges.

1. **Cheap far returns.** There is a matching of bare returns of span at least d and price at most \(d^{o(1)}\), including the possibility of chords.
2. **Long tripods with two close tips.** There are disjoint bare tripods to A with one leg of length one or two. This leg ends at a specified original near tip x in X. Another tip y has separation on A and price through the tripod to x at most \(D^{1/2}\), where the maximum pair price is in \([D,2D)\) and \(\log\log m=o(\log D)\). The two long pair prices are at least \(D/2\). The third foot need not be the original far tip.
3. **Powers to sparse labels.** At designated tips of the original long returns, a simultaneous collection of power paths to a set H containing S, with \(|H|=o(k/\log^B m)\) for every fixed B, has size \(\Omega(k)\). Open parts are disjoint off H, with the possible extra visit to the other tip of their own return as in [the protected subarc rule](first_bare_rung.md#4-exact-double-bivalent-case-and-protected-subarcs). One may insist that the starts be on X with this rule. No bound on the sum of the maximum powers per label follows.

### Proof

Choose an auxiliary \(\nu=d^{o(1)}\) dominating every fixed power of \(\log m\), with \(k\ge m/\nu\). This is possible by (2). Put \(R=\lceil \nu^C\rceil\) with a fixed \(C>10^6/\xi\), increasing C if necessary, where \(\xi\) is the exponent of [the adjustable bound](adjustable_bare_tail.md). If half the original returns have price below \(R^4\), take outcome 1. Otherwise keep the others and apply [the first and second inner tests](first_bare_rung.md) at threshold \(m/\nu^3\) for the simultaneous triple count in each test. All extra cuts are made in the prescribed domain. The claims about avoiding S in the matching and the new proper returns use the very same targets \(A-S\).

If neither rank reaches its threshold, the cumulative extra cuts and fold losses cost \(O((|S|+m/\nu^3)\log m)=o(k)\). For the adjustable case the old return and both alternatives are private against the other retained records. The separated region contains the old prefix, every other route chosen there avoids the suffix after the separating site, and the other original paths and their regions miss the whole support. Use the longest of the three as designated, since all are bare. These prices are at least \(R^4\), so (1) of [the tail bound](adjustable_bare_tail.md#1-conclusion) gives \(o(k)\). This applies separately at each test. Every other outcome after the second test is power access as in 3. The number of labels is \(O(|S|+m/\nu^3)\), as required.

For a high rank we have \(\Omega(m/\nu^3)\) disjoint tripods with the specified leg of length one or two. Discard records with x within \(2R\) rail steps of a nonbare rail step or protected end. The cost is \(O(Rm^{1-\delta})\) for some fixed \(\delta>0\).

Suppose at least half these tripods have maximum pair price at least R. With \(R_0=R^{1/4}\), apply [the one-foot bound §5](one_foot_signed.md#5-a-longest-rail-consequence-even-at-disparate-prices) to those whose cheapest pair either costs at least \(R_0\) or has separation at least \(R_0\), counting a separating protected step as sufficient. Its proof uses the polynomial lower size restriction there only to guarantee \(\log_2(2Bt)\le (B/h)^{.0001}\). In this application \(B/h\ge\sqrt{R_0}\) and \(Bt\) is polynomial in m. Thus the same bound \(O(nR_0^{-.0005}\log(2n))=o(m/\nu^3)\) holds. A remaining cheapest pair must include x, as the other two legs together would otherwise have total at least \(R-2\). Select a largest dyadic class of maximum prices, losing at most \(O(\log m)\) in count. This gives 2.

Otherwise keep the tripods whose three passages each cost less than R. Thin their indices to avoid all other retained original returns, at cost \(O(R)\) in the count. Indeed each tripod uses \(O(R)\) sites and the original returns are disjoint, so every induced conflict graph has average degree \(O(R)\). Restore the old far tip by following the original return backwards to first hit of the tripod, redirecting one branch there as in [the first test §1](first_bare_rung.md#1-the-geometry-and-rank-test). This is valid even when a current tip is distant on A, since **the actual tripod size** suffices for the conflict count. The fixed leg survives, as the backward path stops by the time it reaches the center of that tripod. At the second test its fixed two-edge stub lies on the original return. No new rail visit is made.

If at least half the redirected tripods have maximum pair price below \(R^{100000}\), take their restored far pairs to obtain 1. Otherwise repeat the preceding signed test now with \(R_0=R^{20000}\). Its cost \(O(n R^{-10}\log(2n))\) is negligible even after the extra factor R. Thus 2 follows also in this case.

### What remains

Outcome 2 forces a genuine short third turn. It can face the wrong direction for a change on the terminal traversal. Outcome 3 does not imply that the receiver can actually be used in another route that already passes through it. Even when every price is a power, the near-total service hypothesis of [the cap test](single_power_cap.md) does not follow from (2). Outcome 1 includes long nested orders at bounded cost with no local variation. None of the three is excluded by this reduction.
