# A component after a small separator must see many labels or have a large turn

31 December 2026 UTC. This combines [the sparse ordinary test](sparse_ordinary_flank.md), [shared terminal arms](dense_star_arms.md) and [proper terminal counts](proper_terminal_count.md). It applies where the additional boundary **sites** form a sublinear set. In particular it does not erase a whole second track of linear order at no cost.

## 1. Statement

In a finite simple dyadic-free physical graph of order strictly below the one-defect minimum N take a real path P of length \(m=\Theta(H),\ m\le H/8\). Count the different lengths of simple paths between its ends through H and assume the count is \(o(H)\). Let Y consist of \(o(H)\) sites outside P. Take pairwise disjoint connected interiors off \(P\cup Y\). Restore all their incidences to \(P\cup Y\), no edges among these contacts, and require every interior site to be full after this restoration. Choose a distinct assigned P contact at each.

Apart from \(o(H)\) records one cannot have **both** a bounded number of distinct contacts per record and maximum proper price at most \(H/128\). Proper here means passage through this interior only between **any** two contacts, including Y contacts. Edge multiplicities to the contacts are unrestricted.

If cutting as in [the six-foot theorem](six_foot_transversal.md) within this graph, include the original low sites in the off-P cut where their number is \(o(H)\), and regard cut sites on P as further labels. The theorem here still applies: contacts on the old P are true return tips even if counted as labels in the cut. Thus on a linear list of assignments at distinct off-rail components of that cut, either linearly many proper maxima exceed \(H/128\), or on a linear subfamily the number of distinct labels of the cut tends uniformly to infinity. A deleted exterior with many distinct sites must be accounted for separately.

## 2. Ordinary dense systems

We spell out two changes at an ordinary prefix. If the bounds on the menus of [prefix ear transfer](prefix_ear_transfer.md#2-a-sparse-initial-parity) or [the shared-arm version](dense_star_arms.md) require only
\[
                          |A_i|\ge2,\qquad |A_i|\ge c p_i ,
\]
where \(p_i\) denotes the individual maximum, then the same counts hold against a sparse **ordinary** prefix. Use \(m\le H/8\), all individual link maxima at most \(H/16\). For the hub test use these conditions on every combined pair of arms.

Indeed one traversal at total link maximum comparable to H but below \(H/2\) would already give a linear count by elementary addition. Individual maxima must be \(o(H)\). If the supremum of the total link bill on a traversal is not \(o(H)\), the [extremal-subword test](prefix_ear_transfer.md#1-reducing-a-traversal-to-intermediate-weight) provides such an intermediate traversal. Consequently every traversal of the selected system is affordable. Neither parity adjustment nor any long header is needed.

In the lower count the unit pair was needed only to fix the difference gcd in the median induction. In every nonempty subsystem its difference gcd is at most \(2/c\), since it divides all differences of any one chosen menu, which has at least two elements and density c. This uses the actual entrance x and its own anchor y for the hub system; that passage alone always extends to the ends. The absolute-diameter estimate of [dense rails §5](dense_weighted_rails.md#5-application-to-ears-on-an-arbitrary-path) is unchanged. In the induction the normalized bound is just weakened by the fixed factor. The cut and two-rail parts of [the hub count](dense_star_arms.md#2-two-rails) did not require a unit. Thus there are \(o(H)\) distinct starts in each test, with the usual omission of one anchor per hub.

## 3. Application to the interiors

Fix a bound r on the number of contacts. At bounded proper maximum B, arms from the assigned sites to Y cost \(o(H)\) assignments by [short access](prefix_no_local_arms.md#1-no-short-access-to-a-sparse-set). If there is no such Y contact, a nonzero change out of each assigned site exists by [the exact foot lemma](short_prefix_volume.md#2-every-assigned-foot-of-a-full-component-admits-a-change). These again cost \(o(H)\) assignments by the bounded-change estimate. Thus a linear list in violation can be taken with the proper maximum \(b_i\to\infty\) uniformly.

The [prescribed-entrance estimate](proper_terminal_count.md) now gives, for each record, a **single** actual contact other than its assigned start with \(\Omega_r(b_i)\) proper prices to that start. If the contact is on P these are directly covered by §2, with all prices at most \(H/128\). Arms to Y are disjoint off their selected labels. Charge one singleton at each label. At every other label, every two arms give a real proper P-ear with maximum at most \(H/64\) and the required cardinality up to a fixed factor, by ordinary addition. The hub result of §2 pays all these starts, completing the proof.
