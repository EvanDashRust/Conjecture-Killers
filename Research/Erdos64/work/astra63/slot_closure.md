# Closing on actual slot words, including a single exceptional slot

## What is being certified

This finite procedure puts its exception test on an **entire slot with the actual joins**. A child that fails a proportional or even an additive test can occur repeatedly in a passing slot. An unpaired slot left over in a parent needs no individual smoothing estimate. Its actual choices are checked in that parent.

The result is conditional on an independently supplied partial bound and on explicit finite coverage. The [reference implementation](slot_closure.py) does not certify the partial bound.

Let N be the one-defect minimum, possibly infinite. Fix an integer \(J\ge1\), a rational \(\delta>0\), and a **verified partial-region certificate** giving \(B\ge4\). Its required implication is [the same as for the pair criterion](pair_closure.md#fixed-inputs-and-bounded-alphabet). No eligible physical expansion of a logical graph with \(n\ge B\) sites and at most \(3n/B\) marks exists when all retained slots pass at \(J,\delta\). This follows from a successful [regional round](regional_rounds.md) with \(B=60s^5\). The true expansion must be below N and keep all stars off the marks, with the indicated distinct-neighbor condition. A slot of menu A passes when \(\max A\le J\) or \(E(A)\ge\delta\max A\), where E is maximum upper minus twice lower over integer intervals.

Use **any finite alphabet** of actual simple 2-connected dyadic-free bodies with distinct bivalent ends and all other sites full. Each raw menu L must have a unit change and \(\max L-2\min L\ge3\). These are [necessary](full_third.md) with [the unit theorem](unit_passage.md) for admissible bodies. Stored constructions need no comparison with N in advance. Every substitution keeps or reduces order.

Write \(X_i=1+L_i\) and
\[
  H=\max(\{4\}\cup\{\max X_i\}),\quad
  P=352B+J^2,\quad
  k_0=1+\left\lfloor (H^2+2H+2B)/2\right\rfloor,\quad
  k_1=1+\left\lfloor (H^2+2H+P+2)/2\right\rfloor .
\]
H uses the actual maximum in the chosen alphabet. No such bound is assumed for the next generation.

## The table, with optional reductions

Take the bare edge and all nonempty slot words over the alphabet with \(k<k_1\) letters. Use both exterior flags and all internal join counts. One may first minimize open order for each exact menu and pair of exterior flags. A slot may be replaced by another listed slot of no greater open order, with the same exterior flags and through menu contained in the original. Keep a covering sublist by this rule, for example all minimal records, always keeping the bare edge. Call a retained record exceptional if it fails the passing test. The **only numerical condition on exceptional inputs** is
\[
                 E(A+A')\ge P                               \tag{1}
\]
for every pair of exceptional records, with repetitions. This uses the real menus of complete slots. Partners need not be chosen simultaneously on different circuits.

There is no numerical test on longer words. In a sum of k charged letters, \(k\ge H\), take a unit pair on H letters and absorb the others one at a time at their extremes. This is possible since the initial interval has width H. Every further letter contributes at least two in excess, and the loss on the first H is at most \(H^2\). Thus the sum gives excess at least
\[
                         2k-2H-H^2 .                         \tag{2}
\]
One slot has physical translation \(1-z\) on this charged sum with z the total identification count. An omitted long word can be left unchanged, using its actual passing bit. Pairing such an exceptional word with **any** other exceptional slot gives (1) by (2) on all their letters and a total translation at most two.

## Why just one slot remains

Apply the table at a physical opening below N with all child occurrences already replaced by words over this alphabet. This is an induction premise. The [physical substitutions](realized_grammar.md#exact-transitions) preserve the two marker-end degrees and the other degree requirements. A duplicated direct edge would require an old unit price on both of its parallel slots, impossible. A new cycle outside an individual body projects to the same simple logical circuit with actual choices in the old slots at precisely the same prices. No interior is used twice. Deleting a site leaves every surviving portion of a chain joined to at least one surviving end and the other slots supply a bypass. All orders stay below N and the resulting graph remains an ordinary body. New terminal prices belong to the previous menu.

On a real simple circuit the passing nonbare slots together have an interval of excess at least \(-J^2\). Indeed a slot with maximum above J pays positive excess. Each smaller nonbare slot has a unit step and maximum at least twice minimum plus one by the raw letter margins and the join count. Reserve up to J of these small slots at unit pairs, then absorb the remaining small terms at extrema if necessary. An empty sum contributes zero.

Give sign one exactly to the exceptional slots. On a balanced circuit C with a positive even number q of them, the excess is therefore at least
\[
                         qP/2-J^2-|C|\ge176Bq-|C|.
\]
Missing dyadics requires \(|C|>176Bq\). Apply [the signed cover argument](pair_closure.md#the-two-possible-unpaid-edges) exactly to these edge signs. The cover has load at most 33, and for a rigid atom of order n the logical graph has at most \(2n\) edges by physical restoration. Fewer than \(3n/(8B)\) exceptional edges on balanced circuits can be present when the count is positive. All unpaid edges belong to one series class with at most two edges. Omitting every exceptional slot and marking its ends and the marker ends contradicts the partial certificate at \(n>2B\). For example with t paid exceptional edges the mark cost is at most \(6+2t\), below \(3n/B\) for \(t=0\) as well as for \(t\ge1\). Every surviving unmarked star is intact. Thus \(n\le2B\), also immediate for a dipole.

No exceptional edge can now occur on a balanced circuit. If any is present they are all in one series class, of size at most two even for the dipole. If both were exceptional any circuit through them would be balanced. Therefore at most one exceptional **slot** remains. With none, the order is at most B by the original partial test. On every circuit (2) and a total translation at most \(2B\) show that there are fewer than \(k_0\) letters. This bounds each individual slot because it is on a circuit. The argument counts **all** letters installed, including on the sole exception.

## Finite transitions and closing check

Check the following in addition to (1).

1. Take the simple 3-connected templates opened at one marker as in [the grammar](realized_grammar.md), and the two-alternative dipole. It suffices to use orders through B with no exception, and through \(2B\) with exactly one. Use retained slot records of fewer than \(k_0\) letters. Check simplicity, exact terminal contact counts, full nonterminals and all logical circuit tests. A parent with no unit change or with raw maximum below twice its minimum plus three may be ignored **only** in this strict-order induction. Require every surviving output to admit a nonempty series word of the alphabet with at most its order and with through menu contained in its own.
2. Every top word of fewer than \(k_0\) letters must close at the fresh bivalent q. Use both ordinary exterior leads, all internal identification counts, and test for a power in the actual prices. The unreduced table may be used. Longer top words already close by (2) as their translation is at most one.
3. Separately check the [no-defect cubic branch](serial_reassembly.md#the-branch-without-a-bivalent-vertex) through B. Its order is at most B since deleting one vertex and marking its three neighbors gives the all-bare strict comparison at order \(N-1\). An all-bare opened cubic template closed by its marker edge tests this branch. No strict-order margin or unit filter can precede that test.

Check 1 is finite even if no upper bound is prescribed for a proposed replacement. A word on j bodies has raw minimum at least j, so j is bounded by the output maximum. All menus and physical orders are exact finite sums with actual join counts. It suffices to keep both ordinary exterior leads when enumerating possible **body** replacements and then remove the two leads to compare raw prices. The order excluding the two external anchors is the order of that chain.

To prove soundness, assume an actual minimum at N. The cubic branch was checked directly. In the genuine branch, after deleting q prove by height that each body in the original derivation admits a series of alphabet bodies with raw through menu contained in its own and no more vertices. Install the inductive words for the children, retaining the original joins. Each chain has bivalent end terminals, so the exterior incidence counts stay unchanged, and every individual installed body is below N. Apply the table and the one-exception proof to the resulting actual parent. Check 1 supplies its replacement, finishing the induction including at leaves. Closing the top series at q would then violate check 2 by menu containment. This gives the unrestricted conclusion by [the wedge equivalence](terminal_comparison.md#exact-reduction).

Even **before** checks 2 and 3, a verified partial bound with (1) and check 1 alone would give the conditional cutoff
\[
                 N\le\max\{B,\ 1+(k_0-1)n_*\}
                              \quad\text{if N is finite},      \tag{3}
\]
where \(n_*\) is the largest stored alphabet order, zero for an empty list. Indeed in the genuine case the installed top chain with the old outer joins and q is still dyadic-free, so by minimality it cannot have fewer sites than N. Its letter count is below \(k_0\). If an actual missed top closing is found, the fresh q construction is itself a witness and one can use two copies to obtain minimum degree three. A numerical failure of (1) or lack of a replacement in check 1 is not a graph witness.

## Certificate generation and order of dependencies

The [code](slot_closure.py) uses the exact constructors of [the realized grammar](realized_grammar.py). It generates one optional alphabet by closing through a specified charged price limit on templates through B with all slots passing. On this limited class every new raw maximum is strictly larger than each child maximum. One may instead take the larger initial list using any slots through the same price limit on templates through \(2B\). The price limit is chosen before testing (1) and check 1. The second scan of transitions is **not** restricted by that price limit. Taking the same cap there could miss the very first unrepresented state. The stored physical realization of least order for each exact price set suffices. A failure of this particular generated alphabet leaves open other choices.

In comparison with [the first-window test](hole_cutoff.md), no predetermined smoothing bound is required of an isolated exceptional slot. More exact physical transitions can consequently be needed. The [parametric alternative](automatic_closure.md) instead allows an infinite family of numerical states. The signed cover input to both arguments is [the simultaneous balanced cover](signed_graph_cover.md), including its separate controls.

The formula (3) has no occurrence of a proposed global circumference. It needs a true partial certificate at the chosen fixed data and a successful transition test at those same data. Neither has been obtained at unrestricted scale. In particular a bounded run of the reference code supplies no unconditional value of B. A restart should keep the [parameter audit](dependency_audit.md) with any trial receipts.

## Reproduction and a deliberately false input

With Python 3.10 or newer and assertions enabled run

~~~sh
python -B check_slot_closure.py
python -B check_hole_screen.py
python -B check_hole_cutoff.py
python -B check_price_dfa.py
~~~

Compare the [slot](check_slot_closure.txt), [hole screen](check_hole_screen.txt), [gap arithmetic](check_hole_cutoff.txt) and [finite automaton](check_price_dfa.txt) receipts. For the first test, the status `COVERED_AT_ASSUMED_PARTIAL_BOUND_ONLY` is **not** acceptance of a proof. The example uses \(B=6\), \(J=1\), \(\delta=1/8\) with an initial charged limit of twenty. It deliberately demonstrates the logical danger of omitting the independent bound.

In fact \(B=6\) is false for the stated partial implication. Take a bare triangle, add one new leaf to each corner and mark the three leaves. There are six sites and three marks, every unmarked star is full, and every nonempty subset of the triangle sees at least three outside neighbors. No dyadic occurs. The strict comparison is valid, since at any order \(3\le n\le6\) the one-defect degrees would give at least \(3n-2>\binom n2\) neighbor pairs counted with multiplicity and hence a square. The control verifies these facts alongside the bounded enumeration. The other synthetic word and placement tests are arithmetic controls and never serve as physical alphabet entries in a proof.
