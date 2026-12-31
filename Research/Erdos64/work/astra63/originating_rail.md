# Only the originating rail can absorb the price count

31 December 2026 UTC. This eliminates two branches of [the whole-component trichotomy](whole_component_bill.md#3-a-trichotomy-at-all-exterior-labels) and restricts its remaining unbounded-label branch. The new point in that branch is to count **pairs of a real destination and a price**. An individual destination need not receive a positive fraction of the price range.

## 1. Selection and quantifiers

Suppose there exist ordinary raws of comparable maximum and cutoff H with \(o(H)\) prices of one parity through H, as in [extremal sparse roots](extremal_sparse_root.md). Choose the sequence at the least limiting ratio. There is a choice of a **fixed** sufficiently small reference parameter and a resulting sequence on which the following all hold.

* The changed reference L, with its actual unit slot g, has length \(\Theta(H)\), price below \(H/128\) at its chosen minima, and flanks P,Q from the missing marker e. The fixed exterior into the original raw and either reserve option allow the ordinary linkage test at budget \(H/2\). Use the original path bill \(O(H)\) on arbitrary logical paths. A singleton flank is allowed.
* On this reference no linear family of private crossings from distinct P sites to Q with prices at most \(H/128\) has **both** \(x+p\) and \(x-p\) injective within each Q group. Here and below x denotes the integral coordinate of the start on the held P and p the chosen crossing price. The assertion holds with either flank as source. Open supports must miss both rails, the markers and one another. A common target alone may repeat.

Indeed in the disjoint-mark case use [repeated arbitrary crossings §4](repeated_unpriced_rails.md#4-sparse-window-application-and-an-obstruction-by-affine-signatures) at linkage cutoff \(H/2\). A contrary linear list forces some actual receiver of linear load along a subsequence. Now use [residual receiver exclusion §§2–4](residual_receiver_exclusion.md#2-exact-group-hypotheses-after-a-possible-diagonal). At each fixed reference parameter every \(o(H)\) disjoint paths off the rails hit only \(o(H)\) selected interiors, by the six-foot cut. Were a linear such list possible for arbitrarily small fixed parameters, take the diagonal in §4 there with the sign lists themselves. Ordinary count, separator size and dropped records are all negligible relative to the receiver load on the diagonal. The contradiction uses the shrinking parameter only there. For the conclusion we keep a fixed parameter. When e,g meet, a singleton flank is a trivalent e pole, so a linear family in either direction is impossible immediately.

In particular this forbids linear lists of powers and of [relatively dense menus](dense_receiver_concentration.md#2-choosing-the-ordered-records-at-the-cutoff) under that individual price ceiling. Thin independently at the actual offered labels and prices as there. Along a linear bank of distinct starts and components with **macroscopic** proper maxima, [large destinations](large_destination.md) gives exactly such a family. Hence on this sequence, after \(o(H)\) losses, the whole proper maximum in the [private component bank](private_stem_cut.md) is uniformly \(o(H)\). The lower pressure in [Vivian 634](https://github.com/EvanDashRust/Conjecture-Killers/blob/76c7505d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-634.md) remains a separate conditional calculation at a given reference.

## 2. An aggregate projection bound

Use \(\Omega(H)\) distinct components W outside \(L\cup Z\) for a cut Z of size \(o(H)\), assigned different actual starts \(x\in P-Z\), passing to one source flank. Keep all their real contact slots. Each W has at most ten different contacts in \(L-Z\). Write \(C_W\) for **all** contacts and \(b=b_W\) for the greatest price of a proper passage between distinct contacts. We have \(b\to\infty\) uniformly and \(b=o(H)\). Use \(A_{xy}\) for the set of proper prices from x to an actual \(y\ne x\). Put
\[
                  T_W=\sum_{y\in C_W-\{x\}} |A_{xy}|.
\]
Then, with an absolute \(c>0\),
\[
                            T_W\ge c b                           \tag{1}
\]
outside \(o(H)\) records. There is **no** hypothesis on the size of \(C_W\).

Here is the accounting. In [prescribed entrance counting §§2–3](proper_terminal_count.md#2-counting-all-the-extra-powers) choose the longest x-to-one-contact passage, of length at least \(b/2\). Keep x and its final contact z, treating all the other contacts as exterior labels. In that proof the extra additive charges, beyond \(O(1+T_W)\), can be recorded as the following actual power paths.

1. One between exterior labels per charged component off the longest passage.
2. The exceptional spokes **at z** at the initial and final spoke counts, between z and an exterior label.

In the first case the witnesses are private outside \(C_W\), by component choice. In the second they are private within each counted family. The new rail in the final count is one actual passage, so that count needs only its own family. All other spokes are charged directly to \(T_W\), with their true label. In the final service selection an exterior-label arm can also be counted from its new interior start. Thus writing \(E_W\) for the sum of the above exceptional counts gives \(b\le C(1+T_W+E_W)\) with the absolute constant of that argument. There is no loss from an interior deficiency, since every contact incidence is restored. One could even charge the exceptional z spokes from different counts separately. No distinctness of prices between the two counts is needed.

For each of these boundedly many families take together all the W with \(B\le b<2B\), B dyadic. At each fixed power \(p<2B\) project these true paths onto the **common** set \(L\cup Z\). A duplicate is impossible by doubling, and a dyadic in the simple projection lifts at multiplier p. The open supports are disjoint and miss every label. A projection is strictly below N, so is 2-degenerate. It follows that
\[
         \sum_{B\le b_W<2B} E_W = O(H\log(2B)).
\]
Thus the number where \(E_W\ge b/(3C)\) is at most \(O(H\log(2B)/B)\) in this band. The sum over dyadic B above any diverging lower cutoff is \(o(H)\). This proves (1) by absorbing the constant term. It is important to charge **many witnesses in a single component** when such losses are needed. One arbitrary power per W would not give the factor \(1/B\).

## 3. A small cover of actual signatures

For an offer \((W,y,p)\) write its signatures as the two pairs
\[
                           (y,x+p),\qquad (y,x-p).
\]
Keep different lists for the two signs. For targets on Q take a maximal set of offers with distinct records and no collisions in either list. Its size is \(o(H)\) by §1. For targets in \(Z-L\) do the same. The size is \(o(H)\) by [the off-rail star theorem](signed_star_count.md#4-an-affordable-version) on P with the other rail held, since the number of hubs is at most \(|Z|=o(H)\). Use budget \(H/2\), the true chosen arm prices \(o(H)\) and the original path upper bound. Every real turn in the star uses two distinct W's and only their common receiving site. Again this argument applies at a singleton opposite flank since only P changes.

Discard the selected records. Every remaining such offer uses at least one selected signature. Here is a general estimate for this and later uses. Given lists of \(o(H)\) forbidden signatures, for all but \(o(H)\) records there are only \(o(b_W)\) offers meeting the lists, uniformly. Indeed if at least \(\epsilon b_W\) offers meet them for a fixed positive \(\epsilon\), the interval
\[
                            [x-b_W,x+b_W]
\]
contains the numerical coordinates of at least that many **different** forbidden signatures, counting the labels and sign lists. On this particular record a single signed pair identifies at most one offer. Choose disjoint closed intervals greedily by decreasing radius. The sum of the selected radii is \(o(H)/\epsilon\). Their triple enlargements contain all the tested starts, which are different integers. This proves the estimate, with uniform little-oh by a slow diagonal choice. It does not multiply the size of a forbidden list by the number of price scales.

Consequently
\[
                   \sum_{y\notin P}|A_{xy}|=o(b_W)               \tag{2}
\]
outside \(o(H)\) records. For targets on P we can also discard all offers equal to the actual span when the receiving site belongs to Z. Indeed the sign pointing toward y has coordinate y itself, so these signatures cost only \(2|Z|\).

## 4. The sole remaining destinations at linear scale

The maximum of the individual \(|A_{xy}|\) on P is \(o(b_W)\) outside \(o(H)\) records. Otherwise select a label per offending record. These are relatively dense menus since every price is at most \(b_W\). The [ordinary dense test](bounded_labels_prefix.md#2-ordinary-dense-systems) with the other rail held fixed excludes them. If some targets serve as starts too, a two-color choice retains in expectation at least a quarter of the records with one color at starts and the other at targets. Distinct supports meet only at their endpoints.

In particular the at most ten surviving rail labels of each W contribute \(o(b_W)\). From (1) and (2) the sum over the remaining targets in \(P\cap Z\), even after removing equal-span offers and any prescribed \(o(H)\) forbidden signatures, is at least \(c b_W/2\) outside \(o(H)\) records. Every individual label contributes \(o(b_W)\). These are proper x passages **to the very same flank**, spread over a diverging number of its actual sites. A reference with two trivial flanks was impossible from the outset.

For example fix a positive integer t. We can select \(\Omega(H)\) records, on each of them t different receiving sites in \(P\cap Z\) strictly on one side of x, with one price at each, all changing their P spans. All selected offers have each sign separately injective within its target over the entire selection. Indeed choose a maximal such collection of records, ignoring the option to change the sides of older records. If it had size \(o(H)\), its used signatures would still leave a new record with the stipulated total and negligible individual contributions. Some one side gives t new labels, a contradiction. Reflect on a further subfamily to make the direction common. The t choices are alternatives in W, with no permission to use them simultaneously.

A second useful observation is that the greatest x-to-target price on P can be required to be at most a fixed C times its span **for every such target** on the retained linear bank. If a record violates this at some label, select one violation. Take disjoint closed spans greedily by decreasing length. Their prices sum to \(O(H)\) by simultaneous substitution on P, hence their lengths sum to \(O(H/C)\). Threefold enlargements pay all violating starts by integral spacing. Take C sufficiently large for the desired fixed loss. No analogous span condition is needed for (2).

These conclusions refer to the favorable extremal sequence in §1. They do not cover \(p_X/H\to\infty\), and they give no absolute circumference bound on their own.
