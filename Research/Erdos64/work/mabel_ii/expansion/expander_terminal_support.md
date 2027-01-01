# Simultaneous short support for the full terminal set

1 January 2027 UTC. This is a more geometric lower certificate than a single large separator. We retain the **same prescribed terminals** with order within a power of linear in their exposure scale. A subquadratic support comes with a necessary list of extra losses. These are measured on a genuine induced graph and must not be erased from a subsequent comparison.

## 1. A single support

Let K be 2-connected and dyadic-free of order \(v\le2N\) with \(d\le C h\) low sites, and let Y be a set of h terminals satisfying [the retention inequality](expander_terminal_majority.md#1-the-concentration-alternative) at fixed C. Write \(t=v/h\), \(L=\lceil\log_2(2h)\rceil\). Use a uniform exponent \(0<\delta\le1/4\) from [the path estimate](radial_uniform_all.md#1-statement-and-order-convention). Then there is one connected induced subgraph P containing Y with
\[
         \boxed{\quad |P|\ll_C L^3 h\, t^{1-\delta},\qquad
                      1+\operatorname{tw}(P)\gtrsim_C h/L^3. \quad}       \tag{1}
\]
Moreover for every deletion D of size at most \(c_C h/L^3\) **in P**, a component of \(P-D\) contains all but at most \(C' L^3 |D|\) of Y. Here \(C'\) can depend on C. We give the construction, which uses only disjoint sets of actual paths at each step. Paths at different steps can overlap.

For two disjoint subsets of Y with at least j sites apiece, \(1\le j\le h/2\), there are at least \(\lceil j/(10C)\rceil\) disjoint paths between them by terminal retention and Menger. Indeed a smaller deletion leaves both sets represented in the same majority. The statement also holds with either side replaced by any larger set of terminals disjoint from the other.

Use [the mixing calculation](expander_sparse_buffers.md#2-a-near-uniform-endpoint-from-most-individual-starts) on the h **terminal names only**, carrying out its exchanges on these actual paths in K. To be explicit, start one unit mass per terminal and let \(p_i\) be the vector of present masses at terminal i by original source. Let
\[
                  a_i=p_i-\mathbf 1/h,\qquad
                         \Phi=\sum_i\|a_i\|_2^2 .
\]
Rows and columns always sum to one. If the potential is nonzero, independent random signs give a vector e for which \(x_i=\langle a_i,e\rangle\) satisfies
\[
 \sum_i x_i^2\ge\Phi/2,\qquad
             (x_i-x_j)^2\le 16 L\|a_i-a_j\|_2^2
                            \quad\text{for every pair}.
\]
Indeed the expectation in the first inequality is \(\Phi\), its maximum at most \(h\Phi\), and the union-bound failure probability of the other tests is at most \(2h^2 e^{-8L}\) by the sign tail bound. After subtracting a median, the energy does not decrease since the original mean is zero. On one strict side there are j positions of distance at least a positive \(\ell\) from that median with \(j\ell^2\ge\Phi/(4(1+\ln h))\), by sorting each side. Join \(\lceil j/(10C)\rceil\) of these positions to distinct terminals of the opposite closed half by the disjoint paths just established. Average each matched pair, sending half the mass at each end to the other terminal along its path. Interior terminals of those paths do not exchange their own masses. The potential drop per pair is exactly \(\|a_i-a_j\|_2^2/2\), so the total drop is at least \(c_C\Phi/L^2\).

After \(O_C(L^3)\) such steps all entries differ from \(1/h\) by at most \(h^{-2}\). Interpret each initial mass as a distribution of actual walks. Every site of K sees total expected visits at most \(O_C(L^3)\) summed over all origins: on one exchange step at most one pair moves through it, of total moving mass one, and any terminal there holds at most one further unit. Any loops may be erased separately for each walk. Take P induced on all terminals and all selected paths. It is connected by positivity of the resulting endpoint probabilities, taking paths only between distinct terminals, with the trivial one-terminal case separate. Each single-step family uses \(O_C(h)\) disjoint paths in the original block K, so its total physical order is \(O_C(v(h/v)^\delta)\) by the path estimate. This proves the order bound.

A deletion of j vertices of P meets at most \(O_C(L^3 j)\) total expected mass. If no component of the remainder contains more than half the terminals, at least \(h/3\) total mass would have to touch the deleted sites for large h, by the endpoint probabilities, counting removed origins as well. Thus for small enough \(c_C\) and \(j\le c_C h/L^3\) there is a majority. Every origin outside it has probability at least \(1/3\) of a destination in the majority, paying the stated bound on the number outside. A centroid of a decomposition weighted by the h terminals now proves the bag lower bound in (1).

## 2. A below-square carrier and what it would take to close it

For example if \(v\le h^{2+\delta/2}\), (1) gives \(|P|=O_C(h^{2-\delta/3})\) at large h. Under [the width versus damage test](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals), **every** induced extension of P within the ambient graph of order \(o((h/L^3)^{2+\eta})\) must have at least \(c_C h/L^3\) sites of internal degree below three. This follows by keeping the very same width lower bound under vertex and edge inclusion. It applies even if the extension is much larger than P. Thus any procedure preserving all these terminals and the short paths, and filling the remaining open incidences at that volume and smaller damage, would give a contradiction. In particular the full-order bound cannot be invoked merely at the number of vertices of P.

There is also a direct actual induced lower certificate with no terminal-majority proof needed beyond the construction of P. Suppose P has such an extension on \(m=O(h^2)\) sites with at most \(h^{1-\kappa}\) low sites for a fixed \(\kappa>0\). Use [reverse descent](expander_reverse_width.md#1-a-descent-with-an-explicit-lower-bound) with \(0<s<\min(\kappa,2a_*-1)\), \(T=d+4+m^{1-a_*}\) and \(w\gtrsim_C h/L^3\). Then \(T(2m/w)^s=o(w)\), so the descent yields one genuine induced 2-connected block of order \(\Omega_C(h/L^3)\) with internal expansion at least \((s/12)v'^{-a_*}\), \(z=o(v')\) and \(z/(\alpha v')\le24/s\). The exposure of the intermediate induced extensions is the missing hypothesis.

In particular the [projected exterior labels](expander_extremal_contacts.md#3-area-at-the-scale-of-the-actual-exterior) of an ambient inclusion-minimal side with a growing exterior give the Y here at a fixed constant loss in h. They are retained together. No choice of favorable endpoints after the mixing process is used to reach (1).

## 3. Finite controls

The [terminal checks](expander_terminal_checks.py) use exact rational averaging on five sets of terminals and test 7,791 residual lists and 805 distinct site assignments in the [simultaneous area calculation](expander_terminal_area.md). [Receipt](expander_terminal_checks.txt). The exchange fixtures test the path load and variance identities only. They are not minimum examples or tests of the asymptotic packing theorem.
