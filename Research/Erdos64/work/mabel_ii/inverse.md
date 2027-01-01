# What follows with no moving-window assumption

1 January 2027 UTC. This is an unconditional structural consequence in the **qualified macroscopic** class, conditional only on the prior ordinary-body results cited here. It is useful even when the deficit from half is not known. It does not give an absolute bound on M.

## 1. Alternative at an explicit scale

Keep the notation \(M,n\) of [mixed growth](mixed_growth.md#1-theorem), with n logical. Fix \(J\ge1\) and \(0<\gamma\le\gamma_0\) for a sufficiently small absolute \(\gamma_0\). A slot is adverse if \(p>J,\ E<\gamma p\) and price one is unavailable. Define
\[
      V=\log\log(16+M),\qquad Z=\log(2+n/M),\qquad
      D=\left\lceil\exp\big(C(V+\sqrt{VZ})\big)\right\rceil      \tag{1}
\]
with C sufficiently large in terms of the fixed data. Use this formula also when D is larger than the relevant logical price cap.

In any proposed growing sequence one has the following alternatives, on subsequences.

* There are \(\Omega(M)\) different anchors incident to adverse slots **of maximum below D**.
* On one maximizing rim there are \(\Omega(M)\) private returning paths, with different starts and possibly repeated ends, each carrying its own adverse slot f with
\[
  D\le p_f=O(M),\qquad
  w_f=o(p_f),\qquad L_f\gtrsim p_f,\qquad
  |I_f|/2-|A_f\cap I_f|\ge c_1 p_f                              \tag{2}
\]
for some fixed \(c_1>0\) and some interval \(I_f\subseteq[1,p_f]\) on each. Here \(w_f\) is longest consecutive width and \(L_f\) the maximum opened logical circumference in the actual raw constituents. The other slots on each of these paths can all be used at minima costing \(o(p_f)\) in total. One can require \(o(p_f)\) logical steps on the path.

Thus in the second alternative there are \(\Omega(M)\) separate narrow raw bodies at their own logical scales, with a **fixed relative shortage** somewhere on the indicated slot ranges. Their selected slots have distinct private open parts of aggregate physical order \(\Omega(M D)\). If \(n\le M^r\) at fixed r then \(D\le\exp(O_r(\sqrt{\log M\log\log M}))=M^{o(1)}\). If \(\log(n/M)=o(\log^2 M/\log\log M)\), D is still subpower in M. Under (2)'s exclusion this is an order-sensitive strengthening of the [intermediate-price necessity](middle.md).

## 2. The payment with a fixed larger number of terms

We need two facts even on a path with arbitrary prices. By [the high-ratio dichotomy](../astra63/logical_heavy_order.md#2-why-large-slots-outside-h-have-proportional-excess) at the fixed donor ratio R, all sufficiently large adverse slots have \(p\ge 2R d\), where d is their minimum. Take \(\gamma_0\) below the fixed positive coefficient in that proof. This choice is independent of D, n and M. The permitted donor is bounded by the bare-leaf comparison. If there are no nonbare slots the marked bound already applies. Treat every actual price-one slot as a unit.

All nonbare slots have a unit difference and \(|A|-1\ge c p\) by [ordinary counting](../astra63/rigid_width_exit.md#2-a-bounded-number-of-real-splits). If r adverse edges of one band \([s,2s)\) are independently usable on a real simple circuit, their priced sum therefore fills its hull with loss \(O(s)\) at either end by [uneven interpolation](../astra63/uneven_sumsets.md). The summed maxima minus R times the summed minima are at least \(r s/2\). For \(r\ge k_0\) at a fixed large absolute integer \(k_0\) we have a genuine interval of top minus R times bottom at least \(r s/4\). Thus, keeping the entire exterior,
\[
 \text{logical length}\ \ge\ \beta r s\qquad
                   \text{whenever }r\ge k_0                     \tag{3}
\]
for fixed \(\beta>0\) and large s by [the donor proof](unit_toll.md#2-keeping-the-entire-exterior).

The number \(k_0\) in (3) need not be three or four. No packing theorem for k arbitrary marks in the whole skeleton is invoked. In particular the two-apex example in [four §2](four.md#2-four-on-a-matching) causes no change in the argument below.

## 3. An iteration started by the mean minimum length

Suppose the first alternative fails on a subsequence, in the sense that the indicated anchor set is \(o(M)\). Disregard those low adverse edges. Let F now be the remaining adverse edges. Use the [first bank](two_pass.md#3-a-first-bank-returning-to-c), without any window premise. In particular \(D=O(M)\) by the large-price test in [arms §2](arms.md#2-two-reductions-on-the-price-of-one-path). In a subsequence with \(D/M\to\infty\) we are already done by contradiction. The true [upper price bound](../astra63/two_reflection_scales.md#5-an-almost-single-logarithm-bound-for-the-whole-physical-price) gives at most
\[
                          q=O(\log(2+M))
\]
bands. We use all of them, without a giant cover.

Take the initial minimum of [mixed growth §2](mixed_growth.md#2-prices-and-the-initial-system), with the additional protected set there empty. Denote its total length by \(m_0\). We claim \(m_0=o(MD)\). If this fails, use \(m_0\gtrsim MD\) on a subsequence. Set \(H=D\), take
\(\Lambda=\log^{60}(16+M)\) and repeat [mixed growth §§3–6](mixed_growth.md#3-inductive-data-and-a-local-estimate). We verify the modifications when only (3) above is available.

* To bound F edges on rails of K, and to pay the disjoint replacements there, withhold fewer than \(k_0\) selections on each rail per band instead of fewer than three. The same total \(O(qb+m/H)\) and the same single-band \(O(b+m/s)\) selection counts follow. The matching exchange uses no prices.
* In the occupied-label count, the simple projection on bins now has bounded circumference by (3), since a circuit of at least \(k_0\) edges has one selected F term per edge. Take a sufficiently small fixed bin diameter in units of s. A longest-path endpoint in any subgraph has bounded degree, hence the same linear incidence bound follows. The two-gap replacement at different target positions still uses just the separation lemma.
* For labels off K the earlier argument on two parallel paired paths might have only four designations. Use the following change, independently in each band. At each label with arms on different rails, its available **pairs of bins on different rails** can be represented by the corresponding two arms through that label. Greedily assign as many distinct unordered pairs to different labels as possible, taking just a maximal assignment. The simple projection of the assigned paths has bounded circumference as above, so only \(O(b+m/s)\) labels have been assigned. Pay all their arrivals by [arm exchange](separation.md#2-the-exchange-operation), at cost \(O(u(b+m/s))\) for path length cutoff u.
* Every still available pair from any remaining such label is in this list. For each bin pair offered by just one remaining label, count that label in another list of size \(O(b+m/s)\) and use arm exchange again. When a bin pair has two or more remaining suppliers, every two origins in one bin on paths to **different** such labels have distance at most \(4u\). Indeed take one opposite mate per label in the other bin and cut out the two rail gaps. These are two disjoint new connections through F of length at most \(2u\), so the sum of the gaps is at most \(4u\) by [exchange (1)](separation.md#2-the-exchange-operation). The labels are off K. Thus all origins on that side are within \(8u\), by comparing through a second label. Pay \(O(u)\) per side of the occupied pair. Every origin at a remaining multi-rail label is on some available pair, so this accounts for them all. For one rail per label the fixed mate proof applies as before.

Consequently **all three bounds (4)** of mixed growth hold at these parameters. The rest of the iteration uses only these bounds, the (4) count on the old support and the marked comparison. Its initial step here is supplied by \(m_0\gtrsim MD\), not by assuming (2) false in the arm theorem.

We spell out the exponent comparison. Put \(L=\log(2+H)\). For C sufficiently large in (1), \(L\ge C V\), \(\log\Lambda=60V\), and \(Z\le L^2/(C^2 V)\). Thus the flow lengths \(O(Z)\) are negligible against every \(a=\lfloor R'/\Lambda^2\rfloor\) with \(R'\ge H^{1/3}\) in the iteration, where \(R'\) denotes its working ratio. There are at least \(L/(100\log\Lambda)\) usable stages for sufficiently large C, by the floor in [mixed growth §6](mixed_growth.md#6-uniformity-and-accounting). Each multiplies the current m by at least \(H^{1/4}\). As \(m\le2n\), this forces \(Z\ge c_2 L^2/V\) with a fixed positive \(c_2\) independent of C, a contradiction for large enough C. This proves the claim.

## 4. Back to physical prices

The initial minimum has \(\Omega(M)\) required rim starts. Since \(m_0=o(MD)\), a linear number of their routes have \(o(D)\) steps. Use [the short extraction](separation.md#3-extracting-ordinary-paths-from-a-second-routing). Even without any moving estimates this gives a linear number of proper C-ears with an F edge and \(o(D)\) steps, private with distinct starts, **allowing** repeated final contacts. Indeed if no such family has linear size then neither the maximal selection nor the distinct-hit matching there has linear size. The remaining private prefixes to \(o(M)\) sites off C are already impossible by the exterior test. That estimate needs just the presence of their F step. Thin the end roles by random coloring when needed.

The summed maximum on each resulting path is at least D. Thus the hypothesis \(\ell=o(b)\) in [arms §4](arms.md#4-which-moving-estimates-are-really-needed) holds. By the unrestricted part of its proof one gets a largest slot of the kind (2), with the stated price, width, internal scale and common relative window deficit. The unrestricted proof first thins to \(b=O(M)\) and uses the actual other minima. The largest slot belongs to F because it fails the fixed test, is not a restricted unit and no disregarded step is used. Each selected raw attaining the indicated logical scale in that slot has width at most \(w_f\) by fixing the other serial terms. Open parts of the selected slots are disjoint.

This proves the alternative. It is a restriction on what must happen at the real opening before any descent. A large n may make D too big to improve the separate intermediate-price result. There is no implication that narrow descendants have the same growth rate in their own logical orders as their parent.
