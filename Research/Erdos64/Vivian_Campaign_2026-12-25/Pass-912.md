# Pass 912 — Leviathan: terminating high-band descent with arbitrary actual contact count and preserved pair banks

Pass861 normalized high-minimum escape only through two-contact descendants. Pass880 supplies independent low two-fans at a high-band boundary of arbitrary arity. Pass911 rules out the bounded-ratio final window far above its predecessor. We can now retain all real contacts of a high-only component and carry all its actual pair comparisons into a genuinely well-founded descent, even if the number of contacts increases. This removes a significant restriction from the earlier descent. It does not turn the smaller open test into a new hypothetical global minimum.

## 1. Pairwise exterior invariant in the actual H

Let H be the true vertex-minimal one-defect dyadic-free graph. A current state is an actual nonempty connected open U with its set of used true exterior labels L, k>=2. Every ordinary incidence of U in H is retained, and the closed test U union L has strict order <N. All ordinary degrees are full except possibly the unique original q. Label-label edges are omitted. A proper path connects distinct labels with nonempty open interior wholly in U.

For every unordered pair x,y of different labels keep an independently realizable full integer interval [l_xy,u_xy] of actual paths in H with those ends, whose interiors miss U. Such a path is allowed to visit other labels: a proper path inside U has no internal label, so closure is simple. We do not require these exterior choices to coexist for different pairs. Define W=min(u_xy-l_xy), and F=max(0,max(2l_xy-u_xy)). Both quantities refer only to the explicitly retained actual interval for each pair, not to extrema of the entire outside graph. Let D be the least all-pair proper price of U.

Initially an ordinary-bank two-terminal receiver supplies W equal to its actual bank width and F=0 when its signed reserve is nonnegative. More generally require F<=eta D, where eta>0 is any fixed constant. No labelled multi-contact graph is asserted to inherit the true minimum merely from its size.

## 2. A common high gap certifies a genuine smaller ordinary state

Suppose there are attained proper prices on both sides of an empty common interval (a,b); in particular every actual proper price, across *all* pairs of L, is <=a or >=b, and D<=a. Assume b>6a+4. Let F_a consist of the old labels and all actual ordinary low-witness sites, and take any nonempty actual component Z outside F_a seeing at least two contacts M in F_a. Such a component exists by the least-high path and low-closure argument of Pass880. When U is a full-star component in the actual 2-connected H every component off F_a has at least two contacts; otherwise restrict to the ones traversed by high paths. A high path cannot lie entirely within F_a, by the same low-closure proof.

For every different c,d in M, the actual two low-witness fans of [Pass880 §3](Pass-880.md#3-high-components-and-actual-mass-migration-in-the-mixed-regime) give disjoint approaches through F_a to two different old labels x,y, totaling t_cd<=2a. They avoid all other old labels internally. If a contact is an original label, take its trivial approach and route the other contact to a distinct old label; if both are old labels both approaches are trivial. We make this choice separately for each new pair. Concatenating the approaches, any proper path in Z between c,d, and a corresponding old exterior path yields an actual simple cycle in H. The original exterior interior misses U; the approaches lie in F_a (and avoid any additional old labels), while the proper path misses F_a except at its own ends. In particular the precise old exterior path may have visited additional old labels without collision.

The new inherited intervals are exactly
```
[l'_cd,u'_cd]=[l_xy+t_cd,u_xy+t_cd].
```
Every member is realized by a real simple path outside the **new ordinary region** Z; these paths may meet other new labels, just as permitted in §1. All new contact labels are genuine, and every their incidence to Z is retained. No ordinary damage is created by omitting alternative old labels, because the entire new contact list M is kept. The high lift of every proper Z price has a site outside all low witnesses; it cannot be low in the old state. Hence
```
D' >= b-2a,   W' >= W,   F' <= F+2a.
```
There is a strict well-founded physical reduction: |Z|<|U|, since at least one actual low proper witness has a nonempty ordinary interior and every such interior site lies in F_a. The **closed** order need not strictly decrease (every removed low site might become a new contact, for example), but it is at most the previous closed order, so stays strictly below N. The decreasing integer is the count of actual ordinary vertices, not an unverified global minimum or a formal price parameter.

## 3. Terminating normalization of all multiplicatively separated common gaps

Set lambda= max(11, 3+2/eta). At any current state choose any common gap with b>=lambda a and both low/high witnesses, and perform §2. Since a>=D and F<=eta D,
```
F' <= (eta+2)a <= eta (b-2a) <= eta D',
D' >= (lambda-2)a >= (lambda-2)D.
```
The first inequality uses eta(lambda-2)>=eta+2; b>=lambda a also ensures the low-closure guard even at a>=2. Actual bank width never decreases. The ordinary rank drops strictly. Thus the process terminates in finitely many steps at an actual full-star open state with no common proper-price gap of this multiplicative size. It can have an arbitrarily large actual contact list, but inherited pair intervals and exact avoidance conditions remain available for every one of those pairs. If initial W,D grow in a hypothetical family, so do the terminal values. In addition the cumulative signed debt satisfies
```
F_j <= F_0 + 2 sum_{i<j} a_i
    <= F_0 + (2/(lambda-2)) D_j (1+1/(lambda-2)+...).
```
This follows from a_i<=D_{i+1}/(lambda-2) and geometric growth of the D_i. There is no hidden additive debt proportional to number of new labels. This is stronger than the two-terminal descent of Pass861: it does not drop incidences to other high-child labels, does not require the closed order to fall strictly, and permits the common gaps to occur successively in different many-port physical states.

When additionally every old pair has some low proper witness, all old labels and low-witness sites are connected in F_a. Any two new contacts have an exterior route within F_a of length at most 3a, by their two (possibly overlapping) low tails and a low witness connecting the indicated old labels. This is a separate metric walk-and-loop-erasure bound, not the two-fan simultaneous lift. If b/a tends to infinity along a succession of states, Section 2 then gives small exterior diameter relative to D', and the guarded connected-label detour theorem of Pass911 applies with at most the original one low ordinary site. Thus such a descendant itself has diverging all-pair proper detour ratio. For a fixed lambda normalization the ratio need not diverge, and when the low label graph is disconnected this short exterior diameter claim is not available. In either case the pair bank inheritance and signed invariant still hold.

## 4. What is and is not resolved

This turns **unbounded common scale separation** into a legitimate terminating physical normalization. It now applies even when an obstructing proper excursion sits in a very high-arity owner rather than a two-contact child, the obstacle expressly left open by Pass861. After normalization, all consecutive prices in the union of the actual proper-pair menus are multiplicatively close, but an individual pair may still have a very large gap skipped by other pairs. The union is not itself a single usable menu, and the new exterior intervals may differ substantially between pairs despite the common width and signed-debt bounds. A next theorem has to handle these asynchronous pair gaps or use the guarded activation/packing results within the normalized state. No assertion that a fixed number of descent steps suffices, nor that the final contact count is bounded, is made.

BC-WEAK, BC-STRONG and Erdős #64 remain open. The inheritance, rank decrease and debt estimates are finite physical deductions; the optional final detour-ratio implication retains Mabel's guarded signed-input dependency. The old two-contact bank may still originate in a series class, but later tests need not be actual series components.

[Controls](check_pass912.js) and [receipt](check_pass912.txt) verify the geometric debt inequalities with exact integers and construct explicit many-label exterior lifts with private ordinary interiors. Fixtures have artificial bivalent sites, and do not establish the full-star minimum hypothesis or any guarded cutoff theorem.
