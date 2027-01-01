# Selecting a weak side by its actual exterior

1 January 2027 UTC. The prior [core transfer](../core_transfer.md) and [one-third profile](../third_separator.md#4-inclusion-minimal-regions) minimize the count of damaged sites **inside** a candidate. Here we minimize using only distinct outside vertices. No price is assigned to the number of edges incident with one such vertex. The distinction matters at high degrees.

## 1. Selection and the internal inequality

Let G be a connected graph on n sites. Fix \(0<\gamma<1\) and \(\lambda\ge8\). Set
\[
         f(s)=s^{-\gamma}/\lambda,\qquad \phi(s)=s f(s),
                   \qquad \phi(0)=0 .
\]
Suppose a nonempty set of size at most \(n/2\) satisfies \(|\partial_G U|\le\phi(|U|)\), with \(\partial\) the exterior vertex boundary. Choose any inclusion-minimal such set U. Write
\[
    u=|U|,\quad B=\partial_G U,\quad b=|B|,\quad
    W=G[U\cup B],\quad w=u+b,\quad h=\phi(u),\quad \theta=f(u).
\]
We have \(1\le b\le h\), \(u\ge\lambda^{1/(1-\gamma)}\), and
\[
    b>\phi(u-1)-1\ge h-1-\theta .
\]
Indeed removing any one vertex of U adds at most one to its exterior. More generally, for \(\varnothing\ne R\subsetneq U\) the labels of B seeing U only in R satisfy
\[
   |\{x\in B:N_G(x)\cap U\subseteq R\}|
                   < |R\cap\partial_G(U-R)|+\theta |R| .          \tag{1}
\]
This follows by retaining \(U-R\) and using \(\phi(u-|R|)\ge\theta(u-|R|)\). At \(|R|\le1/\theta\) the first term alone pays the left side by integrality. For instance, a small component of \(G[U]\) has no exclusive labels.

The closed region W is connected and its internal vertex expansion satisfies
\[
                    \boxed{\alpha(W)\ge (2^\gamma-1)\theta/6.} \tag{2}
\]
Take a nonempty A in W of order \(a\le w/2\). Write \(Y=\partial_W A,\ y=|Y|\) and \(D=V(W)-(A\cup Y)\). Put \(u_1=|A\cap U|,u_2=|D\cap U|\) and \(b_1=|A\cap B|,b_2=|D\cap B|\). Both parts of U are proper. The first follows from \(w/2<u\), the second because a nonempty A consisting only of labels has at least one U neighbor. By minimality, using zero on an empty part,
\[
                         \phi(u_i)\le b_i+y .
\]
Indeed all U stars are present and there is no edge from A to D. If \(y\ge a/8\) there is nothing to show. Otherwise
\[
 b_1\le b+y-\phi(u_2)\le\theta(u_1+y)+y,\qquad
 a\le(1+\theta)(u_1+y).
\]
Hence \(u_1\ge a/2\) and \(u_2\ge u-a-y\ge a/2\) since \(a\le9u/16\). The smaller of \(u_1,u_2\) is at most \(u/2\), so
\[
        h+2y\ge\phi(u_1)+\phi(u_2)
            \ge h-\theta y+(2^\gamma-1)\theta a/2 .
\]
This gives (2) and connectedness. Nothing here requires \(G[U]\) itself to be connected.

## 2. An almost spanning genuine block

Now suppose G is a globally order-minimal counterexample. Use \(N\le n\le2N-1\) from [the one-defect comparison](../../astra63/terminal_comparison.md#exact-reduction). Along any applications with \(h\to\infty\), W has a 2-connected block K with
\[
 \begin{aligned}
  w-|K|&\le b\{1+(2\lambda)^{1/(1-\gamma)}\}=o(u),\\
  \alpha(K)&\ge (2^\gamma-1)\theta/12,\qquad
  \#\{\text{sites of K missing a G incidence}\}\le2b .          \tag{3}
 \end{aligned}
\]
The qualification on h is essential in this proof.

Put \(t=6/((2^\gamma-1)\theta)\), so \(t=o(u)\). At each cutvertex x of W there is a unique component of \(W-x\) of size above \(w/2\). Otherwise each component has size at most t by (2), and taking a union just larger than t but of size at most \(2t\le w/2\) contradicts (2). The union of all other components has size at most t as well. Direct each cutvertex in the block-cut tree toward the large side. Direct each block towards any adjacent cutvertex whose arrow points away from it. There can be at most one such neighbor since the away sides are disjoint and have more than half the vertices. A terminal block K exists since a directed walk cannot backtrack. It has for each attached cutvertex x just the small outside group \(P_x\) there. If there are no cutvertices take all of W. The groups are disjoint and each contacts the rest only at its x.

Write \(r_x=|P_x\cap U|,\ b_x=|P_x\cap B|\). If \(r_x=0\) then a label there must see x in U. Removing no sites does not test (1) in this case. Instead count **all such labels individually**, at total cost b. For \(r_x>0\), use (1) on \(R=(P_x\cap U)\cup(\{x\}\cap U)\). The [hinge check](shared_review.md) is necessary because a label inside the group can also see x. Every one of its labels sees U only within R, and at most x can see \(U-R\) from R. Thus minimality and (1) give
\[
    (u/r_x)^\gamma\theta r_x=\phi(r_x)
                 \le b_x+1<2+\theta(r_x+1) .
\]
As \(r_x\le t=o(u)\) and \(\theta=o(1)\), this gives \(\theta r_x=o(1)\) uniformly and \(b_x\le1\). In fact \(b_x=1\). With no such label, retain the full G stars on the nonempty \(P_x\cap U\) and x. Its size is at most \(t+1<N\). If x is a leaf, prune it, leaving at most one new bivalent. Otherwise only x could be low. Both outcomes contradict minimality of N. Thus also \(r_x\le(2\lambda)^{1/(1-\gamma)}\). Moreover x lies in U for these groups by (1), since \(b_x=1\) and \(\theta r_x<1\). The actual boundary of \(P_x\cap U\) consists of x and its one exterior label, since a sole contact is excluded by the same comparison.

So at most b groups occur, each paid by a distinct label. This proves the size bound in (3), using \(\theta(2\lambda)^{1/(1-\gamma)}=2^{1/(1-\gamma)}h^{-\gamma/(1-\gamma)}\). Hence K is a nonbridge block for sufficiently large h. Its exposed sites are among the old B sites and the joints. To check expansion take \(A\subset V(K)\) with \(0<|A|\le|K|/2\) and attach its full groups in W. The new exterior is exactly \(Y=\partial_K A\). If the enlarged side has size at most \(w/2\), apply (2). Otherwise it has size at most \(w/2+o(w)\). If \(|Y|\ge |A|/8\) we are done. Otherwise the opposite private side has size between \(w/3\) and \(w/2\) for large h, with boundary contained in Y. Apply (2) there. This finishes (3).

## 3. The scale at which extremality must stop

Use any \(a=1/(3-\sigma)\) in [the improved escape bound](expander_escape.md#1-result) with \(0<\sigma<2\delta\) as there. Fix \(0<\gamma<a\). On the above hypotheses we have
\[
                        u=O_{\gamma,a}(\lambda^{1/(a-\gamma)}).
                                                                    \tag{4}
\]
In fact along \(\lambda\to\infty\) the estimate is little-o. Otherwise there is a sequence with \(u\to\infty\) and \(u^{a-\gamma}/\lambda\) bounded below by a positive constant. Then \(\theta\ge c u^{-a}\), \(h\to\infty\), and \(b=o(u)\). The induced 2-connected K in (3) has order at most \(n\le2N-1\), expansion at least \(c'|K|^{-a}\), and at most \(2b=O(\alpha(K)|K|)\) low sites. The cited divergence of low sites divided by expansion times order contradicts this. This proves both assertions. Independently, using just [the earlier escape theorem](../third_escape.md#1-a-structural-conclusion-with-marks), the same proof holds for every fixed \(a<1/3\) above \(\gamma\), since then \(t^3\ln^4(2u)=o(u)\).

The selection is available at a genuine moving scale. The [global expansion upper bound](expander_multiscale.md#1-setting) gives a set with exterior rate at most \(C_a n^{-a}\), so we may take \(\lambda=c n^{a-\gamma}\) for \(0<c\le1/C_a\) and n large enough. It follows that some inclusion-minimal region has
\[
             c^{1/(1-\gamma)} n^{(a-\gamma)/(1-\gamma)}
                         \le u=o(n),\qquad b/u\le f(u).
\]
The case \(h=O(1)\) represents a region with bounded actual exterior and \(u=O(\lambda^{1/(1-\gamma)})\). No large internal block is inferred in that case. These bounds use unevaluated constants and give no absolute order limit.

## 4. Which exceptions survive there

When \(h\to\infty\), (3) gives \(u-o(u)\) sites in K and \(o(u)\) exposed sites. Mark all exposures and all old B sites in K. Apply [physical section packing](../section_packing.md#1-statement) **to K** with those marks and the fixed parameter b of [the crossing construction](crossing_packing.md#4-packing-independence-and-fundamental-edges), distinct from the boundary count here. There are \(\Omega(u)\) disjoint ordinary supports P within U for every fixed set of parameters there. Their interior stars are full even in G. We may thus perform the ambient crossing argument inside each support with **G's** short classes, or those of a chosen connected induced host containing the supports. In particular for every fixed \(K_0\ge2\), and any ambient root,
\[
             |X_{K_0}\cap U|+\nu(E_{K_0}[U])\ge c_{K_0} u
\]
along these applications. The witnesses can be kept simultaneously on adjustable cycles at any fixed number of roots. These are separate from the possible long arms of tree paths to those roots. This strengthens the conclusion at weak extremal sides from two fixed event types to **arbitrarily high fixed thresholds**. No rate in \(K_0\) is claimed.

The remaining alternatives are concrete. A bounded bill h may conceal long strings at just a few contacts. A divergent bill requires a large internal block, many genuine independent crossing witnesses, and expansion below the obstruction in §3. The proof gives no incompatibility between those three conditions at their actual scales.

[The finite controls](check_ambient_extremal.py) and [receipt](check_ambient_extremal.txt) test the split constraints, every block of connected atlas graphs, explicit disconnected examples with no square or octagon, and the finite contraction used in [the simultaneous selection](extremal_banks.md). The [unbounded obstruction](disconnected_side.md) handles arbitrary fixed short tests. The [component distribution estimate](shared_components.md) is complementary to the internal expansion inequality.
