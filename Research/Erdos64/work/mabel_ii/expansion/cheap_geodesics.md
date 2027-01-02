# A polynomial count of actual prices at bounded stretch

2 January 2027 UTC. This is a strengthening of the geodesic seed. An entire repeated branching argument is needed, even though the final window loss is stated just in terms of a single basis tail. The [tree counts](cheap_tree_count.md) and [ear tests](cheap_branches.md) only use actual prices below a fixed multiple of the root distance.

## 1. A family of geodesics

Take X simple, dyadic-free and 2-connected, of order \(n\le2N\), z original sites below degree three and the numerical comparison strict below N. Use the [guarded quotient exponent](expander_inherited_cover.md#2-the-interfaces) \(q=1+1/(1-\delta)\) for \(0<\delta\le1/4\), or \(q=2\) with the trivial disjoint-path input. In particular
\[
            \tau_D\ll z\ln(2n)/D+nD^{-q}\ln^{2q-1}(2n)            \tag{1}
\]
for the codimension of the D-short span in X.

Fix \(0<\theta<1/8\), and take any family of geodesics P of length r for which the closed \(60r\)-neighborhoods of their vertex sets are pairwise disjoint. Use \(h=5,\ C_h=10^6(h+1)^2\). Call one poor if there are at most \(k=\lfloor r^\theta\rfloor\) different simple path lengths between its own endpoints at cost through \(C_h r\), even allowing every larger path to be different. The number \(b_0\) of poor roots satisfies
\[
         \boxed{\displaystyle b_0 r\ll_\theta
          1+z(1+\ln(2n)/r)+n r^{-q}\ln^{2q-1}(2n).}             \tag{2}
\]
In fact this holds if only paths within the closed \(60r\)-neighborhood are counted, provided one allows all the original P sites in a price test. We later protect *outside* continuations separately.

## 2. Starting the branching without losing a power of k

It suffices to use large r, since disjointness handles bounded r. Set
\[
            t=\left\lfloor \frac{r}{10^6(h+1)k}\right\rfloor ,
               \qquad L=40(h+1)t.
\]
Keep only poor roots. On each root forbid the following positive small changes in a large set of positions. A proper P ear of price at most 3L has span at most this much by geodesicity. Call it positive if its price is strictly greater than its span. Take a maximal collection of such positive ears whose **left tips** have pairwise coordinate distance greater than \(5(3L)\). Their closed spans are disjoint and the ear interiors are disjoint by the geodesic distances. Fewer than k were chosen since k would give \(k+1\) different prices on replacing the first 0 through k of their intervals, all within the cap and within the permitted neighborhood.

Discard all positions within \(10(3L)\) of a selected left tip. This costs at most \(k(20(3L)+1)<r/10\) positions eventually. In particular no positive ear of cost at most 3L has an endpoint at any surviving site. The following form is useful. A tree off P with three distinct P tips as leaves, all distances among them at most 3L and **at least one surviving tip**, cannot occur. Indeed each pair price is at least its span, and equality for all three is impossible since the middle leaf has a positive branch. Thus some positive ear exists. Its left tip is within 3L of the surviving one and therefore more than \(5(3L)\) away from every previously selected left tip, a contradiction.

Test all remaining internal sites by [the four cases](cheap_branches.md#1-the-test-at-an-internal-site) at \(D=r\). Case 2 is impossible since a geodesic has no chord. In cases 1 and 4 separately keep maximal sublists whose first ordinary neighbors \(w_x\) are pairwise farther than L in \(X-V(P)\).

Each selected start now accounts for **at most two** starts of its case. Three first neighbors in a common L-ball would give a tree as above by a breadth-first search and appending the three incidences. The selected U of case 4 are disjoint. A short power record there has two distinct P ends and length at most \(2t\). One endpoint is within coordinate distance t of x or is x itself, by its access via a low crossing. This gives a forbidden positive ear close to x, since equality to the span would double a power. Thus case 4 always costs a genuine missing parity, original low site or exceptional order.

Apply the [rank argument](cheap_branches.md#2-charging-one-round) with the initial paths themselves and the chosen F, one connected test per root. No F hits a case 3 site as an incidence. Across roots all supports used in this calculation lie in the stated neighborhoods. The number \(b_1\) of selected children of case 1 therefore satisfies
\[
                  b_0 r\ll b_1+ b_0+ z+\tau_r+1 .              \tag{3}
\]
The absence of a \(k^3\) factor in front of \(\tau_r\) uses geodesicity at this first step only.

## 3. Paying the later prices at lower scale

From every child take [the subsequent tests](cheap_branches.md#2-charging-one-round), with \(D=t\). Every base path and every ear charged in the proof stays in the permitted root neighborhood. Indeed the first ear costs at most \(4r\), and the next ones cost at most \(4t\) each. The attached trees used in the counts are within \(2L+10t\) of this material. The root support bound therefore applies even when several turns are used in one price test.

The first \(t-1\) open sites at all nodes at depth h are disjoint by [the separation proof](cheap_branches.md#3-separation-across-a-whole-tree), giving \(b_h\le n/(t-1)\). Since \(k^7\ln(2t)=o(t)\) at \(\theta<1/8\), (1) of the branching proof gives, with \(a=k^3/t=o(1)\),
\[
              b_j\ll_h a(b_{j+1}+z+\tau_t+1)\qquad(1\le j<h).
\]
The \(b_0\) on the right of (3) is absorbed at large r. Thus
\[
        b_0 r\ll z+1+\tau_r+a\tau_t+n a^{h-1}/t .
\]
We have \(a(r/t)^q\ll k^{q+4}/r=o(1)\) for \(q\le7/3\), also with q replaced by one. Further
\[
             a^{h-1}/t\ll r^{-(1-\theta)-(h-1)(1-4\theta)}
                        \ll r^{-q}.
\]
At \(h=5,\theta=1/8\) the exponent in the denominator is \(23/8>7/3\). Applying (1) at both thresholds proves (2).

## 4. Windows with prescribed geodesic exteriors

Along one geodesic take sections of length \(201r\) with disjoint interiors. Count prices at their two ends keeping the rest of the original geodesic fixed. Allow changes only within the closed \(20r\)-neighborhood of a section's **central r steps**, with total section price at most \(C_h r\). Require each replacement to miss the original geodesic off its section. Then the number of sections with at most k such prices obeys (2) as well. All retained alternatives on distinct sections work simultaneously.

Use the whole length \(201r\) for the initial P in B. Do §2 just on its central r steps. In selecting positive ears include any with a left tip within \(4L\) of these steps (distance along the path). This includes every potential ear contradicting the three-tip test. Count only the central sites as starts of the four cases. Their loss bound is unchanged. In (3) use the central r steps with one extra edge on each end for the path in the incidence test. Its attached F meet that path at their chosen starts. No interaction with other sections occurs.

Every root price query uses at most \(201r+4hr+10^4(h+1)kt<C_h r\) edges. All off-path material, including incidences to old labels, stays within distance \(20r\) of the original central steps. This follows from the cost bounds as in §3, starting with the \(4r\) bound from a central site. For tree witnesses the bound uses the depth of their branches, even if their entire order is much larger. Every visited old site either belongs to the unchanged P or to this same neighborhood. In particular a path can never skip any portion outside the neighborhood, since its possible departure and reentry points are in one consecutive P interval by geodesicity. Thus every path used is counted in this version as well. The supporting neighborhoods are disjoint and avoid the exterior vertices by genuine geodesicity. Separation inside a root uses the full B as before.
