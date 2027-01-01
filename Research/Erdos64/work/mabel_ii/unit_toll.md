# Outside toll one on the full-range branch

1 January 2027 UTC. This removes the need to bound the global negative interval bill Q in [the layer proof](layers.md) for full-range windows. The ordinary donor comparison changes the cost even if the outside prices are arbitrarily high. It uses the real proof of the interval at the designated positions. A pair of nearly half-full lists alone does not give that interval.

## 1. A single exact interval on all the used positions

At a rigid opening take a fixed sufficiently large dyadic band \([s,2s)\) of actual slots. Use the full-range tests of [layers §§1–2](layers.md#1-setup-and-conclusions), choosing the ratio \(t/s\) in that proof to be a sufficiently small fixed \(\eta>0\) instead of \(\gamma/50\). Use both the window and bottom tests there. It is sufficient to have moving lower half with a sufficiently small fixed loss in units of p on the full ranges of the designated menus, with genuine whole slots. The early hits and enough prices in the first w-window follow by testing its subwindows. The low parity input is automatic there. All constants can be chosen before taking s large.

On a real simple circuit containing r of these slots, \(r\ge3\), their independent sum contains
\[
              [L,U],\qquad L\le C\eta rs+O(r),\qquad
                      U\ge (2/3-C\eta)rs-O(r)                    \tag{1}
\]
at an absolute C. Indeed use two main menus and the bottom window of a third of **smallest** maximum among the first three. Their interval starts by \(2+t+w+1\) and reaches at least \(p_1+p_2-t\). This pays at least two thirds of the sum of the three maxima up to the stated error, since the third was least. Each of the remaining slots adds up to its maximum and increases the lower end by at most \(1+t\) by the translated overlaps. These are simultaneous choices on this one circuit.

## 2. Keeping the entire exterior

Use the bounded ordinary donor of order v, minimum a and ratio \(R=v/(a+1)\) in [donor trimming](../astra63/donor_trim.md#a-version-independent-of-slot-boundaries), taking \(\eta\) small enough for
\[
                          U-RL\ge rs/2
\]
for all sufficiently large s. Let j count **all** other logical edges of this circuit. Unpack them into k ordinary raws with u actual unit leads, joins and bare steps. Then \(u\le k+j\). The original support realizes every length in
\[
                         \sum_{i=1}^k A_i + u+[L,U]
\]
on simple cycles, and has at least \(\sum_i (v_i-1)+u+U\) sites by taking a realization at U with those exterior raw interiors available. A genuine order comparison is available since the support is below N. Consequently the cited donor inequality gives
\[
                        rs/2\le (R-1)j+3v .                    \tag{2}
\]
This is the point of using genuine slots even on the untested portion. The bound is independent of every outside maximum, minimum and signed interval. In particular it remains valid in the presence of designated spokes from all higher bands. Real edges of price one may be kept at that unit. If no nonbare raw exists there are no such designations.

For large enough s, a toll \(C_R/s\) per outside edge now pays the full r on real circuits. If the opening is qualified at scale M, a cycle using the marker pays instead from an upper bound \(O(1+M/s)\) on its number of designated edges, since after removing the marker it is a simple logical path. This gives a feasible dual for the LP of [layers §3](layers.md#3-the-actual-lp), including if the capacities on the designated edges are suppressed. The price at the marker is paid just once. Even at an unqualified root, if that path count is available it can be used.

By [integral matching packing](transversal.md) and 2-degeneracy of the opening,
\[
          \operatorname{matching}(F_s)=O(1+n/s)
\]
at qualified openings with \(M=O(n)\). This also applies to any chosen subclass in the band. In particular **all** such designations of maximum at least a growing H admit a vertex cover of size
\[
                              O(1+n/H).                          \tag{3}
\]
To sum the additive ones do not pay one per scale for the extreme upper tail. Above \(C_0 K\) the [giant-slot theorem](logical_scale.md#3-consequence-at-an-opening-realizing-a-positive-fraction-of-m) gives a single star at openings realizing a fixed positive fraction of M. Thus (3) uses the macroscopic qualified setting.

In the remaining bands use \(O(1+n/s)=O(n/s)\) for \(s\lesssim M\) and sum geometrically. A cover is supplied by the ends of any maximal matching in the union or by the union of individual covers. The rooted forest construction of [layers §5](layers.md#5-where-exact-arithmetic-may-still-be-needed) also gives \(O(1+n/s)\) occupied pairs of a hub and a disjoint tree piece of **logical diameter** at most \(c s\) in the graph off the band cover. This follows by using unit lengths and (2) on the lifted circuit of four or more representatives. A pair which alone gives a genuine interval with \(U-RL\ge c' s\) is forbidden within one such pair of a hub and a sufficiently short piece. For a compatibility test giving only ordinary signed excess, keep the original toll test.

In particular when each occupied pair has multiplicity at most \(D(s)\), the fixed-threshold ceiling needs only a vanishing tail \(\sum_{\text{dyadic }s\ge T}D(s)/s\) through the \(O(M)\) price range. For the higher star one still needs \(o(n)\) spokes or a sufficiently small fixed fraction in the marked comparison. For example one may use \(D(s)\le C s^{1-\delta}\) at all prices, with **any** fixed \(\delta>0\), since the maximum price is \(O(n\log^C(2n))\) by [the price bound](../astra63/two_reflection_scales.md#5-an-almost-single-logarithm-bound-for-the-whole-physical-price). The summed counts above M are then \(o(n)\) by the single-band estimate. No rate on the original signed decay is needed.

Here and in this argument the outside toll is a dual bound. It is not the physical length of the exterior, and the donor comparison is never used to replace one actual high-price passage by an imaginary unit.
