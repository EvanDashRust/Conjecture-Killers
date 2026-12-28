# An explicit logarithmic allowance and a test at one threshold

The new [ordinary count](ordinary_log.md) makes the logarithmic small-menu allowance in [the finite window](finite_window.md) explicit without the constant from an asymptotic rate. In this note J is still chosen **before** the regional bound is obtained. No numerical value of that bound is assumed.

## One small alphabet

Let \(s\ge4\) be an integer. Use any multiset of genuine nonconstant terminal menus of finite simple connected dyadic-free graphs of order at most N with at most two vertices below degree three, difference gcd one, a unit change, and maximum terminal price at most s. Translations by one to the charged convention are allowed, with the same bound on the uncharged maximum. These hypotheses include the ordinary bodies under [the unit theorem](unit_passage.md#two-terminal-consequence) and nonbare actual slots with two exterior contacts.

Write \(m_i\) for the maxima after the indicated translation, \(w_i\) for widths, q for the sum of the numbers of prices minus one **per term**, W for the total width. Put
\[
       L_s=1+\lceil\log_2 s\rceil,\qquad
       R_s=24\cdot10^{86}s L_s,\qquad K_s^*=4 R_s+2s .
\]
For each term its uncharged maximum is at most \(9+10^{86}(|X_i|-1)L_s\), so \(W\le2\cdot10^{86} q L_s\).

There is an interval in the sum with excess (upper minus twice lower) at least
\[
                     \sum_i(2w_i-m_i)-K_s^*.                 \tag{1}
\]
If at least s terms occur, one may require width at least s. When \(W\ge 2R_s+s\), [uneven addition](uneven_sumsets.md#an-uneven-sumset-test) gives all integers from the total minimum plus \(R_s\) to the total maximum minus \(R_s\). The loss in excess is at most \(3R_s\). Otherwise use one unit pair in every term. Its sum has width the term count. Any subinterval of the full hull loses at most \(2W\) in excess. This proves (1), also for an empty sum using zero.

In the [single-body test](singleton_test.md) the bound is applicable to the charged small terms with \(\gamma m_i\le 2w_i-m_i\). One may take
\[
       K_s=\min\{(1+\gamma)s^2,\ K_s^*\},\qquad
       J=\left\lceil 1+\frac{s}{\delta}
                  +\frac{K_s+1+\delta}{\gamma-\delta}\right\rceil
\]
for any licensed small-term \(\gamma\) and \(0<\delta<\gamma\). The width-constrained finite calculation in the window proof can improve this further. The logarithmic formula also applies to the collection of **small slots** in [the first-body calculation](first_body_pressure.md#a-simultaneous-small-term-allowance) after adding the fixed bare terms with their own cost. At fixed licensed slope and margin this gives an explicit rather large \(O(s\log(2s))\) choice for J. When only the small-term margin is known use the corresponding averaging version of the window. The regional bound and the test of the single bodies in the window still need separate work.

## Comparing the finite predicates

* [Vivian 332](https://github.com/EvanDashRust/Conjecture-Killers/blob/1353a115abc03bf53e85c9a028ef8a4d67c7fcdc/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-332.md) operates with numerical menus and contact flags. [Vivian 333](https://github.com/EvanDashRust/Conjecture-Killers/blob/1353a115abc03bf53e85c9a028ef8a4d67c7fcdc/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-333.md) can test compatibility with physical rings, charging only a bounded number of exceptional slots when its catalogue conditions hold.
* [First failure](first_bad_slot.md) tests universal words at fixed parameters using **real** realizations and their order comparisons. The first failing word may be assumed to have smaller constituent bodies that already pass at all of their outgoing slots. The [singleton window](finite_window.md) replaces a universal word test by looking at single bodies starting **below J**. It decides this individual-body failure predicate for fixed s under the regional inputs. The [62-site control](first_slot_control.md) explains why checking singletons only above J would require more proof.
* These tests have different quantifiers. Failure of the stronger all-word requirement does not reject a particular invariant catalogue with controlled exceptions. Conversely, the latter need not decide the individual-body predicate. For either positive certificate the actual one-defect minimum needs its own final exclusion. Universal words would have a particularly short consequence. The entire genuine-defect cycle menu is one of those shifted words, so its maximum would be at most J by [the actual-minimum application](first_bad_slot.md#what-passing-implies-at-the-actual-minimum).

Under the written inputs, absence of a passing universal choice at **all** thresholds implies \(N=\infty\) because otherwise there are only finitely many graphs of order below N. There is no test of that universal negative here. A failure in one window is insufficient. [The scale constraint](bad_scales.md) gives an alternative for actual full bodies if there are failures arbitrarily far out. One can use (1) for the logarithmic allowance throughout.

For reproduction, [the small control](check_first_slot.py) checks the word arithmetic and the synthetic example, with [the receipt](check_first_slot.txt). It does not enumerate body catalogues or evaluate a regional certificate.
