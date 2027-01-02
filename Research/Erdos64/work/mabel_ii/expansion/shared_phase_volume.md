# A squared-logarithm path lower bound with a triple-logarithm loss

2 January 2027 UTC. Apply [repeated-pole phases](shared_pole_phases.md) at the first small-block cutoff, first on a logical graph and then on the physical graph. In particular a step with many children sharing the same pole is not charged as a sequence of passages through that site. All orders below use the genuine physical one-defect comparison strictly below N.

## 1. Result and dependencies

Let X be finite simple dyadic-free of order \(n\le2N\), with a nonempty set S containing every site below degree three. Suppose every simple path of \(X-S\) has length at most L in edges, \(L\ge3\). Put
\[
 W(L)=\ln(2L),\qquad V(L)=\ln(2+W(L)),\qquad
                      F(L)=\sqrt L\,V(L).
\]
Then, for an absolute constant C,
\[
                      \boxed{\ n\le |S|\exp(C F(L)) .\ }          \tag{1}
\]
Besides the [small-block estimate](shared_pole_phases.md#1-bound-on-all-small-blocks), this uses [the contact estimate](radial_contact_volume.md), [the common shadow count](shared_shadow_volume.md), [the four-light-side argument](expander_light_volume.md), [the ordinary decomposition and binary payment](radial_branch_volume.md), and the simultaneous physical component and cut tests in [relative volume](radial_relative_volume.md). In particular the proof of the small-block estimate uses the **earlier** volume bounds at a smaller circumference scale and does not require the improvement in this note.

Consequently for a set U of actual vertices of a dyadic-free graph through order \(2N\), with b distinct outside neighbors and z original low sites in U, as \(t=|U|/(1+b+z)\to\infty\) some simple path wholly in U has length
\[
                    \Omega\!\left(
                   \frac{(\ln t)^2}{(\ln\ln\ln t)^2}
                               \right).                           \tag{2}
\]
Restore all neighbors and use them and the lows as S, padding with one site if needed. Invert (1), restricting to \(L\le\ln^2 t\) since the larger case suffices directly. Then \(V(L)=O(\ln\ln\ln t)\). This applies at both minima on the ordinary and one-defect order comparison.

## 2. First improve the strict logical bound with a fixed initial mark budget

Use precisely [the strict logical hypotheses](expander_light_volume.md#1-statement) with at most four initial marks, at least one by padding, logical simple path cap L and physical through price cap \(H\le(2L)^A\), A fixed. We use genuine private slots consisting of their through passages. In the applications every nonempty open component attaches at both poles, and any part hanging at a single joint off the through core is impossible by strict comparison, pruning at that joint. The slots on the marked logical graph therefore satisfy this hypothesis. Write \(Q(l)\) for the supremum of two plus logical order at path cap l and the fixed price cap H, over graphs with up to four original marks. The older bound already makes it finite.

At a scale \(\sqrt L\le l\le L\), all price bounds are through \((2l)^{2A}\). Use the recursion in [logical volume §4](expander_light_volume.md#4-one-threshold-then-a-smaller-length-cap), changing its threshold to
\[
                              r=\lceil\sqrt l\,W(l)\rceil+2 .
\]
Here are the costs, to make explicit that the new threshold does not enter a continued step exponentially.

* Start with the marks padded to three if needed. A step chooses a group at one heavy block or a maximal light side at the entrance. The numbers of groups and of large-in-length attached light sides at any heavy block are polynomial in \(2l\) over the whole scale, by [§§2–3 of that argument](expander_light_volume.md#2-rooting-after-an-arbitrary-payment). The exterior is through \(O(1+l^2)\) sites, since each continued extension adds \(O(l)\) sites over \(O(1+l/r)\) steps. The price dependence there is only through \(\ln(2+H)\). The designation large in length still means that the restored three-contact graph has a path of length greater than \(0.95l\).
* Every considered block of circumference less than r has order at most \(\exp(O_A(F(l)))\). Apply [small blocks §1](shared_pole_phases.md#1-bound-on-all-small-blocks) with the current logical cut, retaining the original genuine link realizations. The unmarked stars are full and the graph is simple. Even taking one block at a time suffices since the current cut size is polynomial. This bound replaces the earlier exponential in r, which would be too costly here.
* At a small heavy block sum its own sites and the attached sides through length \(0.95l\) with charge \(\exp(O_A(F(l)))Q(0.95l)\), using the per-site polynomial bound and the three-contact restart there. It has at most three marks and inherits H. At this step the larger-in-length light sides are processed separately. They and the light sides at the entrance split into only polynomially many individual blocks. Each such block of circumference less than r takes the same small-block payment. At a block of circumference at least r use the paid extension of the cited proof, including its assigned sides in the continued group only at a heavy block. This cuts \(O(l)\) sites, leaves only polynomially many continued components, and gains at least \(r/2\) on the same simple path.

Thus the logarithmic cost above \(\ln Q(0.95l)\) is
\[
                    O_A\big(F(l)+(1+l/r)W(l)\big)=O_A(F(l)).
\]
At the first scale below \(\sqrt L\) use the earlier bound, paying \(O_A(W(L)+L^{1/4}\sqrt{W(L)})\) on the logarithmic scale. The costs of the larger scales sum geometrically. Bounded L may use the earlier bound directly. This proves
\[
                              \ln Q(L)=O_A(F(L)).                 \tag{3}
\]

## 3. From strict logical pieces to three actual losses

Take any strict ordinary body with longest free path through L. Repeat [the binary charge and coding](radial_branch_volume.md#2-large-children-on-a-physical-ray). At a node with through maximum p, its rigid completion has logical circumference at most \(2p\) and logical path cap \(5p\) by the argument there. Omit the marker and mark its ends. The genuine expansions have physical maximum through p. Thus (3) bounds the logarithm of the number of skeleton sites by \(O(F(\max(3,p)))\). Each link has at most p raw children and \(O(1+p)\) additional sites in its chain, with the same bounds at a parallel node. This changes neither the logarithmic scale nor the strict comparison. The depth and the positions of each child decision at most halving the parent maximum cost \(O(W(L)^2)\) bits. At these decisions sum the logarithmic child costs over price scales \(2^{-j}L\), getting \(O(F(L))\) by geometric summation. The remaining binary choices cost \(O(\sqrt L)\) bits by [the actual free-path payment](radial_branch_volume.md#2-large-children-on-a-physical-ray). The number of all sites of this ordinary body is consequently at most \(\exp(O(F(L)))\).

Now let J be any connected strict physical graph with at most three low sites and path length through L. Use [the maximal two-contact reduction](radial_branch_volume.md#4-three-losses-at-strict-order) with four padded marks. Its unmarked logical sets have at least three outside neighbors and the marked clique completion is 3-connected. Each slot, including any direct alternative, consists of its genuine through passages, since each component touches both poles and the block chain has no side off the through core. The slot comprises at most L blocks, each a bridge or a strict ordinary body, so its physical order is at most \(\exp(O(F(L)))\) by the preceding paragraph. Apply (3) to the connected logical graph with these four marks at both logical and physical price caps L. It has order at most \(\exp(O(F(L)))\). Even using the square of that bound for links gives
\[
                              |J|\le\exp(O(F(L))).                \tag{4}
\]
No simplicity or incidence assumption on a formal merged label has replaced an actual physical comparison.

## 4. The common physical cut

Finally use the [simultaneous one-threshold construction](radial_branch_volume.md#5-one-threshold-with-linear-loss-cost) in X with
\[
                              r=\lceil\sqrt L\, W(L)\rceil+2 .
\]
For large L this is below \(L+1\); bounded L follows already from the previous physical estimate. At a current cut \(S'\supseteq S\) of size s, the number of heavy blocks is \(s(2L)^{O(1)}\). The maximal light sides of physical size at least \(N/2\) number at most four and have \(O(L)\) blocks apiece. Use their blocks and all heavy blocks as candidates. Every other maximal light side restores at its entrance and at most two true \(S'\) labels. Its strict order and the \(3L+4\) cap after restoration give \(\exp(O(F(L)))\) sites by (4). Strictness is only used at this latter size and bounded N can be absorbed directly.

Select all first candidate blocks of circumference at least r. Earlier candidate blocks and those never reaching the threshold have combined order
\[
                                   s\exp(O(F(L)))
\]
by [the small-block theorem](shared_pole_phases.md#1-bound-on-all-small-blocks) at the current cut and the original L. Temporarily deleting these earlier sites and component entrances charges the remaining small light sides outside all selections by the same count via the physical component bound. Multiply by (4) for their total order. The paid extension at each selection enlarges the actual cut by only \(s(2L)^{O(1)}\) sites in total and reaches the retained components by extending the saved simple path by \(r/2\) or more. The construction in the cited proof is independent of the numerical value of r.

After \(O(1+L/r)\) rounds sum these charges. On the logarithmic scale
\[
              \ln(n/|S|)\ll F(L)+(1+L/r)W(L)\ll F(L),
\]
which is (1). The same calculation gives a lower expansion bound \(\exp(-O(F(L)))\) in either connected minimum, using connectedness at bounded-size sides.

The argument improves an order lower test for simple paths. A fixed positive power of order at the guarded local scale would still be needed to contradict [the subpower upper bound](shared_damaged_paths.md). There is no absolute vertex ceiling here. The [phase checks](shared_pole_phases_check.txt), [shadow checks](shared_shadow_volume_check.txt), [contact checks](radial_contact_volume_check.txt) and [earlier threshold checks](radial_branch_volume_check.txt) exercise separate finite parts of the calculation.
