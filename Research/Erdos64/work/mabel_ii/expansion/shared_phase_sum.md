# The exact summation needed at a repeated pole

2 January 2027 UTC. Here is the effect of a better contact count in [the phase proof](shared_pole_phases.md). The description cost can be removed from the logarithmic loss entirely. A squared, weighted sum over just the small powers of two controls what remains. We also give a numerical obstruction to reducing that loss by these drop budgets alone.

## 1. One free estimate

In [the target count](radial_contact_volume.md#1-statement), in either the physical or logical version, there is additionally the bound
\[
                         \#\text{targets}\ \le\ |S|\exp(O(1+D)).
\]
Root a depth-first tree at the specified entrance in each considered component. Every target has depth through D since its tree path is simple. Delete these trees one depth at a time, starting at their roots. The sites at a new depth belonging to different rooted subtrees are in different remaining components, since every edge goes between comparable sites. Their total number is at most a constant times the current cut size by the same physical component count. Stop after depth D. Combining with the entrance reduction and repeated-gate test in §§3–4 there gives the same multiplier in [the phase count (4)](shared_pole_phases.md#3-high-choices-within-one-price-band), even without using the tails for this multiplier.

## 2. General transfer

Set \(W=\ln(2L)\), \(V=\ln(2+W)\). Suppose the contact bound (4) there holds with common logarithmic cost \(C g_L(D)\) for powers of two \(D=2^k\) with \(0\le k\le J=\lceil3\log_2 W\rceil\). This means the multiplier over the initial charge \(s+b+f\) is at most \(\exp(Cg_L(D))\), with the same incomparability and support licenses, including the logical version for every fixed polynomial price ceiling when used below. For higher D keep the old bound. Write
\[
                   E(L)=1+\left(\sum_{k=0}^J
                             \frac{g_L(2^k)^2}{2^k}\right)^{1/2}.
\]
In this formula it suffices to take the minimum with the old bound and §1 on each scale.

Then the right side multiplier of [the small-block estimate (1)](shared_pole_phases.md#1-bound-on-all-small-blocks) can be taken to be
\[
                                  \exp(O(\sqrt L\, E(L))).        \tag{1}
\]
Indeed if \(a_k\) phase events are coded at dyadic drop \(2^k\), the weighted budget there implies **over all k**
\[
       \sum_k 2^k a_k^2\ \le\ 2\sum_i iD_i\ \ll\ L .
\]
This uses just the first \(a_k\) possible positions in each class. Cauchy gives
\(\sum_{k\le J}a_k g_L(2^k)\ll\sqrt L\, E(L)\). The larger scales cost \(O(\sqrt L)\) by the original inequality \(g_L(D)\ll D/W\) there for \(D>W^3\). For a description, list the k values by unary codes of \(1+k\) bits each, keeping the other instructions. This costs only \(O(\sqrt L)\) since \(\sum_{k\ge0}(1+k)^2 2^{-k}<\infty\), by the same Cauchy argument. The remaining description and halving costs are already \(O(\sqrt L)\) in the proof. This proves (1).

For any common nondecreasing upper bound \(E_*(L)\ge E(L)\), the same change in [the volume transfer](shared_phase_volume.md) gives
\[
                    n\le |S|\exp(O(\sqrt L\, E_*(20L+40))) .         \tag{2}
\]
Use common bounds through \(20L+40\) to cover all scale changes, including \(5p\) at a price through \(3L+4\). The geometric sums over smaller scales use only monotonicity of \(E_*\), and the older cutoff estimates at \(\sqrt L\) cost less than \(O(\sqrt L)\).

Some sufficient logarithmic costs are listed below. All D tests include the prescribed-pole start, the original through maximum and the aggregate label cost of the phase count.

| Logarithmic multiplier in the phase count | Resulting order of \(E_*(L)\) sufficing |
|---|---|
| \(\min(D,\ln(2+D+W)+\sqrt{D\ln(2+D+W)})\) | \(O(V)\) |
| \(\sqrt D\) | \(O(\sqrt V)\) |
| \(\sqrt{D/\ln(2+D)}\) | \(O(\sqrt{\ln(2+V)})\) |
| \(\sqrt D/\ln(2+D)^{1/2+\epsilon}\), fixed \(\epsilon>0\) | \(O_\epsilon(1)\) |
| \(D^{1/2-\epsilon}\) or \(\ln(2+D)^{O(1)}\) | \(O(1)\) |

For the first row use \(D\le V\) and \(V<D\le2W^3\) separately to obtain respectively \(O(V)\) and \(O(V^2)\) for the sum of squares. Only the first row is used unconditionally on the earlier inputs. The final two sufficient conditions would give a lower path bound of order \(\ln^2(n/|S|)\).

## 3. An obstruction in the numerical budgets

Use the first row's displayed function g literally. For arbitrarily large L there are decreasing integer prices through \(c=\lceil\sqrt L W\rceil+2\), with total price at most L, such that transitions kept inside one band \(t\le p<2t\) already have
\[
                            \sum_{\rm kept}g(D_i)
                                       \gtrsim \sqrt L\, V .       \tag{3}
\]
Here each D is the **actual** drop and a power of two.

Take all powers of four D in \([W^{1/2},W^{3/2}]\), and list
\[
                         \left\lfloor \frac{\sqrt L}
                                   {100\sqrt{DV}}\right\rfloor
\]
copies of each, largest first. If there are h entries set \(p_i=1+\sum_{j=i}^h D_j\) through \(i=h+1\). The first price is at most \(1+O(\sqrt L W^{3/4}/\sqrt V)\). The last position used by D is at most \(2\sqrt L/(100\sqrt{DV})\) by geometric summation. Thus each class contributes at most \(2L/(10^4 V)\) to \(\sum_i iD_i\). There are at most \(2V\) classes for large L and \(h=O(\sqrt L)\), so the sum of prices is less than L. All the linear and weighted drop budgets hold.

On every such class \(g(D)\asymp\sqrt{D V}\), giving order \(\sqrt L\) summed cost per class. There are order V classes. Omit transitions which cross a power-of-two band boundary. There are \(O(W)\), each costing at most \(O(W^{3/4}\sqrt V)\), a negligible total. This proves (3).

These are numerical transition lists, with no assertion of a graph realizing them. They show that the extra depth-first estimate and the smaller description count alone do not improve the worst logarithmic loss in this summation. A sharper contact multiplier, or a structural restriction on simultaneous transitions, would have to enter such an improvement.

[Arithmetic checks](shared_phase_sum_check.py) and [receipt](shared_phase_sum_check.txt) exercise the precision of the drop list, the harmonic weights, the omitted crossings and the coding inequalities.
