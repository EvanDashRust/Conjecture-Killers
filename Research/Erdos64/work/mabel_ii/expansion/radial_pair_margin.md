# Strict margin at the same two labels, with no price-scale error

2 January 2027 UTC. Use the hypotheses of [the free-label strict slope](free_label_margin.md), with its uniform [damaged-pole inputs](shared_margin_damage.md#2-uniformity-of-the-damaged-induction). Write z for the ordinary low count and \(d_{xy},p_{xy}\) for the least and greatest proper prices between labels x,y. Then for some fixed \(\lambda>2\) and C
\[
                \boxed{\exists x\ne y:\quad
                     p_{xy}\ge\lambda d_{xy}-C(1+z).}          \tag{1}
\]
This is a further written transfer of the cited analytic and computational proof obligations. The [finite same-pair alternative](radial_same_pair.md) has a weaker slope. Its §3 gives a different proof at strict slope with an extra square-root price loss.

## 1. What the endpoint weights change

Assume every pair has \(p_{xy}<3d_{xy}\), since otherwise (1) holds immediately. This persists on restricting the ordinary graph and the original incidences. We may assume every proper price is at least three. Choose the minimum-label test with \(Z_0=z+1\) losses as in [the strict-slope reduction](free_label_margin.md#1-claim-and-reduction). Keep s and merge the other retained labels into t. Give t-incidences arbitrary nonnegative integer weights, constant on each original label. Write d for the minimum of \(|\pi|+w\) and b for the maximum of \(|\pi|+\lambda w\) with w the one last weight. We will obtain
\[
                            b\ge\lambda d-C(1+z).
\]
The alignment \(w_y=M-d_y\) from [the finite proof](radial_same_pair.md#1-one-genuine-pair-at-factor-two) then gives (1).

Use the 2-connected comparison class of [the smaller comparisons](free_label_margin.md#2-the-smaller-comparisons) **without** a maximum-price cap, using weighted extrema when t occurs. Every original end in a comparison is still a prescribed end. With j bivalents off them the same \(J=j+\mathbf1_{\{s,t\}\subseteq V(Y)}\) is at least one on mixed tests. A mixed t-arm omits s and has positive damage by minimality of the label count.

Use the same minimum-violation induction for \(b-\lambda d\ge-KJ\), with these changes.

* On a single-label terminal piece the weight cancels in the comparison. On a private chain only the last block or bridge receives the weight. A proper smaller mixed block has the original artificial site as one end but omits s. The private estimate (a) of [damaged ends](../../astra63/damaged_ends.md) thus retains its \(Kj+O(1+j)\) error. For an undamaged arm we use the strictly larger slope (b) on its **unweighted** prices only.
* Direct edges, disconnected terminal deletions, chart comparisons and high-degree mark deletion work with the weights, as in [the weighted proof](../../astra63/weighted_damage.md#the-damaged-end-proof-with-arbitrary-edge-weights). Do deletion before any rounding. For the integer interface round each weighted maximum arm witness down, a loss of at most one per arm in (a). Each is a lower record for a genuine shifted witness. The minima are integers. The short metric counts an edge to t at one plus its weight, preserving the 1-Lipschitz property in every physical interval. No added shift is used in the interior. The ordinary end is physical and the shared larger end uses only arm bounds and a physical contact.
* The remaining check is the disjoint larger end at t. Here one cannot bound its normalization by the smallest proper price. Sections 2–3 below replace the last step of [the previous transfer](free_label_margin.md#4-a-thin-strip-next-to-the-folded-end-uses-just-one-actual-label-per-crossing-test).

## 2. The rigid leg

Use \(E,x,w,c,d,L,R,T\) and the positive limiting value \(Z_*\) denoted by Z in [the disjoint larger-end proof](../../astra63/damaged_ends.md#disjoint-larger-end). In this calculation d is the indicated chart mark and w the unused exit. The given terminal of that proof is t. Before the far-third argument only the weighted arm extrema and physical core are used. In particular on a denial sequence with \(\lambda\downarrow 2,\ K\to\infty\), the calculations through (e), (f) and [rigidity of all marks](../../astra63/damaged_ends.md#the-marks-are-all-rigid-at-this-scale) apply with the weighted records \(a_i,B_i\). The translation by R on short prices and \(\lambda R\) on long prices is made before division by T, so no bound on \(R/T\) is used. Uniformly in the arms, with \(z_e\) the initial-end loss count,
\[
             T\to\infty,\quad z_e=o(T),\quad
                a_i-R=o(T),\quad B_i-\lambda a_i=o(T).
\]

For the **local strip test only** omit all damaged t-arms. Their number is at most \(z_e=o(T)\). At most that many core sites suffer new low degrees. Every remaining arm is single-label. Writing its ordinary extrema as \(d_i,b_i\),
\[
        (2+\eta-\lambda)d_i-O(1)\le b_i-\lambda d_i
                                   =B_i-\lambda a_i+O(1)=o(T)
\]
by the fixed larger undamaged slope. Thus its ordinary extrema are both \(o(T)\) and every retained incidence weight is \(R+o(T)\), even if R is large. The original weighted records at c,d remain available for comparisons in the original end.

Use a fixed closed strip \([Z_*-2\omega,Z_*-\omega]\) in normalized coordinates on the x,d leg L, with \(0<\omega<Z_*/30\). Apply [the far-third test](../../astra63/damaged_ends.md#a-contradiction-at-the-far-third-of-a-rigid-leg) with t,w protected. The metric foot estimate is inside the physical core. The untouched intervals need comparisons only at components omitting t, with the extra \(o(T)\) degree losses allowed. Hence there are \(\Omega(T)\) protected feet, one off-leg component accounts for \(o(T)\), and we may ignore the at most two components interfering with the other chart legs and the mark c. A direct t-incidence in the strip would violate the clean minimum since its weight is \(R+o(T)\).

## 3. A short and a long proper route between the very same labels

For any remaining off-leg component W with a strip foot y and an incidence to t, join the foot to that incidence with open part in W. This costs at most \((2\omega+o(1))T\) in ordinary units. Prepending L from x gives a clean route to t and the end weight is \(R+o(T)\).

Take two different such components with distinct strip feet \(y_1<y_2\) and any one t-incidence each. Suppose the restored labels are different. We have two proper passages between these labels.

* Join the approaches by the direct L segment between the feet. This costs at most \((5\omega+o(1))T\).
* Follow the first approach to its foot, L backwards to x, then a real path outside E from x to w, the w,d chart leg, L backwards to the second foot and the other approach. The first L portion alone costs at least \((Z_*-2\omega-o(1))T\).

For the outside path, \(\{x,w\}\) is the first interior separating pair at this larger end and differs from the whole opposite mark set. Some opposite mark is outside the pair. Its component in the arm-free core minus the pair is omitted from [the construction of E](../../astra63/weighted_first.md) and reaches both exits by 2-connectivity of the core. Take the x,w passage there. It misses **both terminals**, including the original s. The W approaches miss the remaining chart legs by selection, and the two L portions are disjoint. Thus both passages are simple with entirely ordinary interiors. Their ratio is greater than three, impossible.

The incidences were arbitrary. If any such W supports two true t labels, any other component with a t incidence must have the same single strip foot as W. Otherwise choose different feet and different labels in the two components. Hence either W is the sole such component or all of them touch just one common strip site. In either case ignore the affected \(o(T)\) feet. All comparisons still needed on the strip now use at most one actual terminal label per component.

Apply [weighted crossing (10)](../../astra63/weighted_crossing.md#price-near-a-prescribed-gap) on each tested W with its true L contacts, w and the one restored label where present. This is a physical graph. The proper length bounds are unchanged in normalized units. At an actual t passage the last weight \(R+o(T)\) cancels the translation on a short price, and the long weight similarly cancels \(\lambda R\) up to \(o(T)\). The continuations at c,d in the original end can still use their original records even for an arm omitted in the local test. The four-bin argument and the two final chart contradictions are then those of [damaged ends](../../astra63/damaged_ends.md#a-contradiction-at-the-far-third-of-a-rigid-leg).

This proves the disjoint larger-end estimate (d) on candidate violations. The quantifier is the same as in [the guarded audit](shared_margin_damage.md#2-uniformity-of-the-damaged-induction). Failure of uniform constants as the slope decreases and K increases gives the denial sequence used above, and the strip is fixed on its final subsequence. The remaining potential inequality, choice of its coefficient, actual joins and terminal block-chain sum are [the minimum-label calculation](free_label_margin.md#5-order-of-choices-and-conclusion), giving (1). The constants have not been evaluated.

## 4. Application

In [the receiver setup](radial_same_pair.md#2-receiver-consequence-and-a-two-cluster-test) use unchanged terminal approaches at the pair in (1). The result is
\[
                W=P-b\ge(\lambda-1)(b-a)-C(1+e)
\]
whenever a component off the low paths exists. This last hypothesis is necessary to apply the argument. There is no upper bound on the ratio of the lower price to the gap in this conditional implication.

[Local controls](radial_spine_check.py) and [receipt](radial_spine_check.txt) include 41 pairs of actual short and long routes through separate strip components. They concern the finite interface only.
