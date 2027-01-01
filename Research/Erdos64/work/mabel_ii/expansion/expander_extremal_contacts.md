# The actual exterior as a robust family of contact sites

1 January 2027 UTC. The distinct exterior vertices at a concave extremal side supply the [contact certificate](expander_width_ball.md) **in its own induced closure**. This works for disconnected open sides and unbounded incidence multiplicities. One can preserve the certificate in a much smaller induced region unless many disjoint paths leave every candidate. The amount of initial damage is important when selecting the smaller region.

## 1. Retention after deletions

Take the [ambient extremal selection](ambient_extremal.md#1-selection-and-the-internal-inequality) at \(0<\gamma<1,\lambda\ge8\). Thus U is an inclusion-minimal nonempty set of size at most half the connected host, with
\[
       u=|U|,\qquad B=\partial_G U,\qquad
          b=|B|\le h=u^{1-\gamma}/\lambda .
\]
Put \(\theta=h/u,\ W=G[U\cup B]\) and \(c=(2^\gamma-1)/6\). We use \(h-1-\theta < b\le h\) and \(\alpha(W)\ge c\theta\). For every deletion D in G with \(|D|\le cb/64\), a component of \(W-D\) retains at least
\[
                      b-5|D|/c                                \tag{1}
\]
sites of B. In particular it contains more than half of B, and so does a component of \(G-D\). There is no requirement on edges outside W.

Use just the losses in W. There is a component C of \(W-D\) with more than half of W. Otherwise grouping components between a quarter and half contradicts expansion, since \(|D|<c\theta |W|/4\). Put \(A=V(W)-(C\cup D)\). Its internal exterior is in D, so \(\theta |A|\le |D|/c\). Let \(r_0=|U-C|\le |A|+|D|\). The U sites of C have exterior in D and the B sites of C, because their full stars are present. Thus when \(r_0>0\),
\[
            |C\cap B|+|D|\ge (u-r_0)^{1-\gamma}/\lambda
                                   \ge h-\theta r_0 .
\]
Use zero for an empty remainder. If \(r_0=0\), every surviving B site sees U and is already in C. These estimates prove (1).

Consequently W has bag size at least \(cb/64\) by the terminal centroid test. More generally, if \(Z\subset V(W)\) is disjoint from at least \(7b/8\) of the labels, and a set S of \(o(b)\) vertices separates those labels from Z, the induced part on the reachable side and its true neighbors retains bag size \(\gtrsim_\gamma b\). Indeed delete also a centroid bag weighted by the retained labels. If its size were at most \(c b/128\), those deletions together would leave at most \(b/2\) of the retained labels per component. Even restoring the count of the exceptional \(b/8\) labels would contradict (1). Here the reachable side is formed in \(W-S\) and includes the surviving specified labels, and all neighbors are taken in W. The same retention argument works with a separator and a reachable side in G.

Thus whenever this reachable side is **inside G** with \(O(b^{1-\epsilon})\) exterior and original low sites together, at order \(O(b^2)\), [the reverse descent](expander_reverse_width.md#1-a-descent-with-an-explicit-lower-bound) produces one qualifying induced 2-connected block at the strict exponent. More precisely apply it in the induced closure with \(a=a_*>1/2,\ T=d+4+m^{1-a}\) and \(0<s<\min(\epsilon,2a-1)\) at measured order m and low count d. Then \(T(2m/w)^s=o(b)\) at \(w\gtrsim_\gamma b\). The result has internal expansion at least \((s/12)v^{-a}\) and \(z/(\alpha v)\le24/s\) at its own order v and low count z, with \(z=o(v)\). For a side formed only in W, omitted edges of G at B may cost all b additional low sites. The preceding bound on d is not automatic there.

## 2. A neighborhood lower test at every large extremal boundary

Use the hypotheses and notation \(\delta,a,s,p,q\) of [the outward-path estimate](expander_width_ball.md#1-a-local-alternative-and-the-global-bill) in a 2-connected minimum or true one-defect lobe. For fixed \(\gamma\) take \(b\to\infty\) in §1. Put \(r=\lceil b^{1-\delta/16}\rceil\). We have
\[
       |B_{5r}^{G}(B)|> b^{2+s}
        \quad\text{or}\quad n\gtrsim_\gamma
                                   b^{1-2s}r^q/\ln^p(2b).       \tag{2}
\]
The ball is in the **ambient** graph. Passing to a lobe means applying both the extremal selection and the measurement within that lobe. Indeed use the b sites in place of h terminals in the [outward-path proof](expander_width_ball.md#2-a-cheap-cut-would-give-the-induced-region) with robustness \(cb/64\) in place of \(b/8\). Only the constant in the centroid argument changes, since the preceding deletion has size \(o(b)\). The [extension to disconnected starts](expander_width_ball.md#6-the-starting-set-may-be-disconnected) is necessary here because B itself need not even contain an edge.

For a family of disjoint open U inside which the balls cannot be assumed disjoint, a more precise accounting follows. Fix \(H\le b\le 2H\), \(r=\lceil H^{1-\delta/16}\rceil\). Suppose balls of radius \(5r\) about the label sets have multiplicity at most M at each physical site. The number of the sets with ball order at most \(H^{2+s}\) is
\[
                 O_\gamma\left(
                     \frac{M n\ln^{p+q}(2H)}
                          {H^{1-2s}r^q}\right).                 \tag{3}
\]
The total count including larger balls is \(O_\gamma(M n/H^{2+s})\). In fact disjointness of U is not needed under this **ball** multiplicity assumption. A label-incidence multiplicity bound alone would be different.

Here is the thinning proof. Independently sample each such small ball with probability \(1/M\). Conditional on retaining a ball, each one of its sites belongs to more than \(20\ln(2H)\) retained balls with probability at most \(H^{-10}\) for large H, by the elementary binomial tail bound at mean at most one for the other balls. Since a small ball has at most \(H^{2+s}\) sites, with conditional probability at least one half it contains no such site. Keep only the selected balls without such a site. There is a realization with at least a fraction \(1/(2M)\) of the original list and multiplicity \(O(\ln(2H))\). In [the joint representative proof](expander_width_ball.md#4-joint-comparison) the charged edges can therefore be used at most \(O(\ln(2H))\) times. The same holds for the separate thin-ball branch in §6 of that proof: the actual length charges are in disjoint smaller balls within any one chosen neighborhood. Thus for f selected branches
\[
                 fr\ll_\gamma\ln(2H)
                     \{1+n^{1/q}(f\ln(2+n/f))^{p/q}\}.
\]
In this use f might exceed n by the multiplicity factor. The right-hand estimate for the joint representative remains valid by using its **image rank** at most f and the monotonicity of \(x\ln(2+n/x)\). Equivalently one may observe that each branch costs r sites up to a constant, so \(f r\ll n\ln(2H)\), implying \(f<n\) eventually. Invert as before to get \(n/f\gtrsim r^q/\ln^{p+q}(2H)\). Each kept ball gives at least \(c_\gamma H^{1-2s}\) such charges, proving (3). Larger balls cost \(H^{2+s}\) sites each against the M allowed appearances, giving the total assertion.

The principal loss in applying this to the [opposing blocks](opposing_blocks.md#3-a-fixed-slope-for-a-bounded-ratio) is that neither the order of a ball about the true labels nor its multiplicity is bounded from above by the corresponding count of selected open vertices. Also \(u\) may exceed \(b^{2+s}\) by an arbitrarily large factor. In particular this argument should not be used to assert that the actual closure W itself already has the smaller order needed in §1.

## 3. Area at the scale of the actual exterior

Use now the greater input set of [terminal majority](expander_terminal_majority.md), with the fixed-modulus or [label-pair substitute](expander_terminal_majority.md#7-a-substitute-at-the-actual-small-order). Use its \(\eta=(\delta/4)^2/(8\cdot10^5)\). Suppose \(\gamma\) is fixed, \(b\to\infty,\ b=o(u)\) in §1 and the ambient graph has at most one low site. Then
\[
                            \boxed{u/b^{2+\eta}\longrightarrow\infty.}       \tag{4}
\]
This is a lower bound in terms of **the number of actual boundary sites** b. It is not a lower bound by the square of the inverse boundary rate \(u/b\).

Indeed the [almost-spanning block](ambient_extremal.md#2-an-almost-spanning-genuine-block) in W has order \(v=u-o(u)\), expansion \(\gtrsim_\gamma b/u\), and \(O(b)\) low sites. When there is an ambient defect assume it is outside U as in [the opposing selection](opposing_blocks.md#3-a-fixed-slope-for-a-bounded-ratio). The central block argument requires only \(b=o(u),\ b\to\infty\), and the chosen fixed \(\gamma\). Alternatively use its first proof for \(\lambda\to\infty\); bounded \(\lambda\ge8\) still gives \(\theta\to0\) and the same private-group estimate. The terminal set must be chosen carefully: membership in a majority by number of terminals alone need not imply membership in the volume giant. We use the projections of the actual labels B.

At a joint x of the central block, its private group contains at most \(O_\gamma(1)\) sites of B by (1) with the single loss x; the majority there is on the side of the central block, by the order estimate in §1. Project all B sites onto the block, keeping sites of the block themselves and otherwise representing a site by the sole joint of its private group. There are \(h\asymp_\gamma b\) distinct images. After any deletion of \(j\le c'_\gamma h\) block sites, the volume giant in W still carries all but \(O_\gamma(j)\) of the original labels by (1), and all but \(O_\gamma(j)\) of their distinct images as well. Indeed discard images lost themselves, and note that an original site reaches its other surviving image without a further block site. The surviving images in this giant remain connected within the block by the one-joint condition. Since the block omitted only \(o(u)\) sites in the first place, the component of the images in the block has order \(u-O_\gamma(ju/b)-o(u)\) whenever \(j=o(b)\). Thus this terminal set satisfies retention in the block, with the additional property that after every \(o(h)\) deletion its majority has order \(u-o(u)\). This directly contradicts the concentration alternative at \(u=O(b^{2+\eta})\). Hence (4).

At the stronger area threshold in [the width-carrier test (5)](expander_width_carrier.md#4-a-consequence-without-damaged-closure), (1) also gives
\[
       |B_{5b}^G(B)|\le C_0 b^{2+\eta}
                \quad\Longrightarrow\quad
                          n\gtrsim_{\gamma,C_0} b^{1+q}/\ln^p(2b).
\]
As in (2), the volume on the left is measured in G. No simultaneous disjointness of neighborhoods from different choices of U is assumed here.
