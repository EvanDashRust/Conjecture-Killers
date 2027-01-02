# Pass 992 — Leviathan: failure of bank renewal forces damage on every early price carrier

Pass 991 gives an actual close pair of extreme receivers. If every fixed-width interval in the smaller-maximum partner fails to reopen a forbidden window in the larger, those intervals are confined to a thin top price tail. Here the bounded private adjustment theorem turns that arithmetic confinement into a general physical restriction: every early through carrier must have a linear population of actual damaged stars. This uses the whole extreme receiver, not a bound on its circumference or a search for counterexamples.

## 1. The exact no-renewal threshold

Use a true close pair i,j of Pass 991 oriented by maximum P_i>=P_j, with actual connector c, minima d_i,d_j, and fixed width W_0. Assume that **none** of the actual full intervals of width W_0 in j, translated by c, reopens a forbidden window between the extrema of i. This includes the intervals produced by the fixed private-adjustment theorem, not just an arbitrarily chosen bank. By 991 §3 each such interval starts at a price

    l_j > Q := P_i-2d_i-c+W_0.                            (1)

In the extreme family with c=O(D), both d_i=o(P_i) and D=o(P_i). Failure itself implies P_i-P_j<2d_i+c-2W_0. Thus Q=P_j-o(P_j); this is a top price restriction in the very same actual j, not a low hull estimate in some other receiver.

Choose the local constants C_0,D_0 for k=W_0 in [Mabel finite_private](https://github.com/EvanDashRust/Conjecture-Killers/blob/183f2213e1f34dd7067d42e2abe523aa5914585d/Research/Erdos64/work/mabel_ii/expansion/finite_private.md), with all its bounded marked-slot and strict-order premises. These constants are fixed before D grows. Put a_* = Q-D_0-1. For large D, a_* is much larger than d_j and differs from P_j only by o(P_j).

## 2. Damage in every genuine early low hull

Let d_j<=a<=a_* be any integer threshold. In the actual physical ordinary slot of j with two genuine ports s,t, let F_a be the induced union of all ordinary sites, along with s,t, occurring on true s,t paths of price at most a. This is connected. We do **not** assume its full terminal maximum is <=a; in particular a high crossing composed out of low witnesses is permitted.

Mark the two ports, and every ordinary site of F_a missing any actual original H incidence from F_a. Its ordinary nonports are full in the original H, since j is a genuine q-free private branch. No original ordinary defect needs to be charged there. Let Z_a be this set of distinct marks; in particular |Z_a| is at most two plus the number of ordinary sites with a missing true incidence. Inducing in the slot retains every true edge between its sites; all ordinary stars of j itself were complete in H.

We claim

    |F_a| <= C_0(1+|Z_a|).                                (2)

Otherwise the fixed private-adjustment theorem with ambient H and X=F_a supplies an unmarked physical open set U of order <=D_0 with exactly two different actual exterior contacts in H. Its genuine two-contact network admits a through traversal with W_0 independent unit adjustments, all off its true ports. Note that no U site is an old marked terminal s or t.

Take one actual original low witness of price <=a through any chosen ordinary site of U (this is how F_a was defined). That simple path passes through U from one actual exterior contact to the other, since both s,t are outside U and U has only those two contacts. It visits U in a single traversal: another visit would repeat a contact. The two low witness flanks are entirely off U. Replace the traversal by the offered actual W_0 independent choices, keeping those same flanks. Each resulting simple terminal path is in j (U and its contacts are within F_a, because the selected U is unmarked and hence retains every H incidence). Its variable part has at most D_0+1 edges. Thus there is one full width-W_0 interval whose upper endpoint is at most a+D_0+1<=Q, contrary to (1). This proves (2).

Equivalently, at least

    |F_a|/C_0 - 3

different ordinary locations of **every** such early hull have some missing actual star incidence. Do not replace this number by the number of bivalent vertices in F_a: a site of high degree can lose an incidence without becoming low. The cardinality is the number of actual damaged sites, not the number of edges or repeated owners.

This generalizes the low-hull damage bill at a single genuine forbidden window to the entire age range from the actual minimum up to P_j-o(P_j), conditional on fixed-width bank closure failure. No degree, owner order or full hull terminal-maximum bound is assumed. It also supplies a converse finite sufficient condition for renewal: any one such low-age carrier with mark density below (2) forces a fresh window in i.

## 3. Scope and descent target

In the extreme family of 990 and close pairing of 991, either the fresh fixed-width bank genuinely crosses a forbidden window, or the paired receiver's early price filtration has linear star damage at almost every price scale up to the maximum in the precise threshold sense of (2). The latter must be attacked by physical low-hull/exterior geometry, not merely by postulating an even larger maximum. Large degree can still pay a damaged site without a bivalent, and a missing incidence can activate much later than the threshold; (2) alone gives no uniform metric expansion or count of new vertices per step. It also does not say that the new owner, if extracted at a genuine window, has the complete-star form.

All graph/order guards of the fixed private-adjustment theorem are preserved, with W_0, C_0,D_0 chosen before D and strictly below the comparison through its given input. This pass does not import the disputed Pass804 power estimate. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass992.js) and [receipt](check_pass992.txt) test literal low-witness replacement through a private two-contact network and safe age-threshold arithmetic. No analytic input or true minimum is claimed certified by these fixtures.
