# Pass 714 — a genuine geodesic block chain carrying the remote subball bank

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 713](Pass-713.md) proved that a near-linear ball contains many separated thin subballs which directly share a few remote active closure components. A sparse collar cut of that closure placed much of their travel on serial bridge-block chains. Those are real edges of the closure, but not necessarily bridges or block chains of the original induced ball. We now replace them with **actual full-star two-ended block chains of the physical ball**, prove that one positively priced chain contains polynomially many separated subballs, identify it on the original radius geodesic, and show that its genuine exterior bypass cannot activate until almost the entire original thin ball has been traversed. This is a more concrete structural obstruction; no fixed-factor growth or unrestricted solution is claimed.

## 1. Use the same separated bank and a sparse actual collar

Keep the setting and parameters of Pass 713:
$$
           m=|B_R(v)|\le K R^{1+\epsilon},\qquad
                  r\asymp R^\beta,\quad g\asymp R^\gamma,
$$
with \(0<\beta<\gamma<1\), \(\gamma+\epsilon<\beta(1+\delta)\), \(3\beta-2\gamma>2\epsilon\), \(1-\gamma-\epsilon>0\), e.g. \(\beta=1/2,\gamma=1/2+\delta/8,\epsilon<\delta/32\). Here H is a true 2-connected edge-minimized dyadic-free minimum, \(n\le2N\), with at most one original low site. R is a completed radius, and \(\delta\le1/4\) is the all-scale exponent. As previously choose q separated low-degree roots along the first half of a real radius-R geodesic P, each moved at most one edge from its chosen P vertex, retaining a bank with
$$
  q\asymp R/g,\quad A_i=B_b(v_i)\subseteq B_{R/2+O(r)}(v),
 \quad b\asymp r,\quad |A_i|\le C m/q,\quad h_i\le C m/(qr).
$$
The actual balls are disjoint and have set distances at least g. All their root and outward cut edges have total count \(h\le C m/r\). By Pass 713 §1 their genuine minimum terminal forests have active middle-segment length at least \(c_1r\) in **each** retained ball.

Choose the same real low-mass collar \(j\in[5R/8,3R/4)\) with \(h_H(j)\le C m/R\). Let
$$
                G=H[B_j(v)],\qquad Z=\partial_{\rm in} G ,
$$
where Z consists of actual vertices of G having a neighbor outside G (not an arbitrary sphere proxy). Then \(z=|Z|\le h_H(j)\le C m/R\), \(G\) has order at most m, and at most \(z+1\) actual vertices of degree below three. All selected middle forest segments are in G. **Do not cut the physical graph at the selected subballs for this pass.** The cuts helped choose a useful collection of actual paths; G now has all its original induced edges.

In fact \(m<N\) in this asymptotic thin regime. Otherwise \(n\le2N\le2m\); the all-scale theorem on the original 2-connected H with just the actual length-R geodesic gives \(R\le C n^{1-\delta}\le C'(R^{1+\epsilon})^{1-\delta}\), impossible at large R since \(\epsilon<\delta\). Thus actual later comparisons on regions of G may use the strict one-defect order hypothesis.

## 2. Genuine two-ended chains in the block tree of G

Use the real block/site incidence tree, including bridges, as in [Mabel's thin-balls decomposition, §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/thin_balls.md#3-each-ball-gives-a-tree-whose-every-exit-costs-a-lot) and Pass 704. Mark the actual boundary Z, the root v, and the original low site if present. All actual block centers and cut sites are retained in the minimal tree connecting these marks. Indeed a hanging unmarked open branch could attach to the rest of G only at one actual cut vertex, with no neighbor outside G except possibly at that common attachment; deleting it would separate H. Every unmarked pruned real site thus lies in a single actual block and has its full original incidences there.

The leaf/branch degree count gives \(O(z+1)\) branching block centers, branching real sites, and total incidences at them. In addition declare all blocks adjacent to a marked real site or a branching real site special. Their number and summed incidences are still \(O(z+1)\): branching block centers have bounded total branching degree by the same tree count, and all remaining such block centers have degree at most two. The remaining maximal chains of consecutive unmarked degree-two block centers joined through ordinary degree-two articulations are the clean chains. They have two actual ends. Include single-block chains among special blocks for pricing. The number of remaining genuinely multi-block chains, and the total special-block contact count, are \(O(z+1)\). This is the usual tree decomposition with the particular addition that the actual root is a mark.

Each remaining chain \(Q_\ell\) is the union of its actual blocks and all their real edges, has two ends \(s_\ell,t_\ell\), and has an internal real articulation through which every \(s_\ell,t_\ell\) path inside it passes. All open vertices retain their original H stars. No original low site lies in an open part (it was marked). The chain has no exterior incidence except at its ends, and different chains have private open parts with edge disjointness, possibly sharing an end. Ambient 2-connectivity yields a genuine exterior simple path for every such chain: of two internally disjoint actual paths between its ends, at most one can be internal, because every internal path uses that articulation; a simple path entering its open region must traverse it. Root v is not in an open part, and the final endpoint of P beyond B_j is also outside.

These are **actual physical blocks of induced G**, not the bridge-blocks of the truncated closure from Pass 713. The chain decomposition is independent of the chosen receiver forest.

## 3. Almost all selected middle travel occurs through actual block contacts

Take the active middle segments of the minimum forest for the retained subballs. Remove their two ends to produce a collection of pairwise vertex-disjoint actual paths in G, allowing singletons; the dropped length costs at most \(O(h)\). Each ball contributes at least \(c r\) length after this trimming, at least for all sufficiently large R (uniformly \(h_i=o(r)\)). There are \(O(h)\) such paths and their total length is \(\Omega(qr)\). The paths no longer use any abstract closure vertex.

Split each actual path into its visits to individual blocks of G. A simple path cannot leave and reenter a block: its actual block-tree route would have to repeat an articulation. A complete visit to an ordinary clean-chain block traverses it between its two actual articulation contacts. The visits not of this kind are:
* visits to special blocks (including individual one-block chains);
* partial visits in the remaining clean blocks that do not traverse both contacts.

Every special-block visit not containing an endpoint of a chosen path enters/exits through articulation contacts. Since the chosen paths have disjoint vertex sets and are simple, the total count of these visits is bounded by the sum of special-block contacts plus the number of path endpoints, \(O(z+h+1)\). A partial visit to a clean block must contain an endpoint of a chosen path: there are only the two actual articulation contacts for entering or leaving that block, and a simple path cannot repeat the same one. There are therefore \(O(h)\) partial visits. This counts visits themselves, not just the number of the blocks they use.

Trim both ends of each special or partial visit to make a vertex-disjoint family of paths in actual nonbridge blocks, and pay any bridge visits or missing end edges by the number of visits. Apply the all-scale theorem to this family **in G**, with at most \(z+1\) low sites and order at most m. Since \(h=O(m/r)\) and \(z=O(m/R)\), the total length in discarded visits is at most
$$
       C m^{1-\delta}(1+z+h)^\delta+O(1+z+h)
                  \le C m/r^\delta
                  =o(qr).                                     \tag{4}
$$
The last equality follows from \(\gamma+\epsilon<\beta(1+\delta)\). Thus across the family, \(\Omega(qr)\) of travel consists of **complete actual contact-to-contact visits** to blocks of genuine multi-block chains. Let \(P_{i,\ell}\) be the sum of these complete visit lengths attributed to chosen ball i and chain \(\ell\).

For chain \(\ell\), let \(p_\ell\) be its largest actual \(s_\ell,t_\ell\) path length. This is precisely the sum of the terminal maxima of its constituent blocks, by seriality. Every complete visit uses the two contacts of its block. The chosen paths are vertex-disjoint, and each simple path visits a block at most once; hence no block can supply two of these complete visits. Therefore
$$
                        \sum_i P_{i,\ell}\le p_\ell.            \tag{5}
$$
This step is why a geometric claim about arbitrary long paths inside blocks is not needed: we charge only complete block-through paths. From (4) and the original per-ball length, all but \(o(q)\) balls have \(\sum_\ell P_{i,\ell}\ge c r\).

As a secondary quantitative consequence, if V_tr is the number of such complete visited blocks, trimming their ends gives a disjoint packing of at most V_tr block-contained paths of total size \(\Omega(qr)-O(V_{\rm tr})\). If \(V_{\rm tr}\) is already a fixed fraction of qr there are many blocks. Otherwise apply the all-scale theorem to the remaining substantial length; the bound implies
$$
                 1+z+V_{\rm tr}\ge
                   c\,\frac{(qr)^{1/\delta}}{m^{(1-\delta)/\delta}}.
                                                               \tag{6}
$$
For the large-r regime any term from trimming is covered by the preceding fixed-fraction case (the right side is at most \(O(qr)\) since \(qr\le C m\)). Thus up to the boundary term, the through length cannot have come from only a very small number of giant constituent blocks.

## 4. The true chains carry positive signed menus and many subballs

Write \(c_\ell\) for the actual circumference of \(Q_\ell\), zero if it is a tree, and \(E_\ell\) for its best signed interval excess. Each chain's own low-site count is at most two and its order is less than N. Mabel's [linear omission theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/linear_omission.md#1-statement) implies
$$
                          E_\ell\ge c_0p_\ell-C(c_\ell+1).       \tag{7}
$$
To bound the total circumference error, choose an actual longest cycle from each chain with a cycle, then remove its two possible chain ends. A cycle lies in one actual constituent block of G; after this removal each remaining part is a physical path in a nonbridge block (or open an entire retained cycle at one edge). At most two paths per chain and a constant lost length per chain are involved, their sites disjoint across open chains. The all-scale bound in G, with \(O(z+1)\) paths and low sites, gives
$$
                  \sum_\ell(c_\ell+1)\le C m/R^\delta
                                                 =o(qr).       \tag{8}
$$
Here \(\gamma+\epsilon-\beta<\beta\delta<\delta\), so the last comparison is valid. In particular disjoint open regions and their actual cycles were used, not cycles embedded in a quotient.

Discard every chain with \(E_\ell<c_0p_\ell/2\). By (7)–(8) the sum of its \(p_\ell\) over discarded chains is \(o(qr)\). By (5) this also bounds their complete visits from the entire ball bank. Therefore all but \(o(q)\) chosen balls still have \(\Omega(r)\) actual complete traversals in **good positive chains** with \(E_\ell\ge c_0p_\ell/2\).

There are at most \(C(z+1)\) chains. For each of these good balls assign one good chain receiving at least \(c r/(z+1)\) of its actual traversal length. Some one good chain Q thus has
$$
             s\ge c\,q/(z+1)\ge c_K R^{1-\gamma-\epsilon}        \tag{9}
$$
distinct assigned balls, and \(p_Q\ge c q r/(z+1)^2\). Every assigned ball contains an actual complete traversal of a constituent block of Q, hence both its real contacts. At least one such block can be selected per assigned ball, and these selected blocks are distinct, by (5)'s disjointness argument. Consequently their actual contacts are compulsory vertices of **every** physical terminal path through Q. Order one such contact from each assigned ball along the real chain. Any terminal path visits these contacts in that chain order. Consecutive contacts lie in different chosen balls at actual metric separation at least g. Hence its *minimum* terminal price \(d_Q\) satisfies
$$
                  \boxed{d_Q\ge(s-1)g\ge
                             c\,R/(z+1)\ge c_K R^{1-\epsilon}.} \tag{10}
$$
This is stronger than merely a large maximum of arbitrary paths in a serial quotient. It is a compulsory physical route-length bill. We already know the chain is good, so \(E_Q\ge c_0p_Q/2\ge c' d_Q\).

There is also a useful global label-price count. Among good chains the number of distinct ball-chain incidences is at least \((1-o(1))q\). For any one chain with \(\ell\) distinct such ball labels, its compulsory ordered contacts imply \(d_\ell\ge(\ell-1)g\). Summing over all such chains, their number is \(O(z+1)=o(q)\) by \(1-\gamma-\epsilon>0\). Thus
$$
                      \sum_{\text{good }\ell} E_\ell
                                \ge c qg\ge c'R.               \tag{11}
$$
This recovers a linear-in-R genuine reserve attributed to the separated-ball visits. It does not charge overlaps between independently selected arbitrary paths: every compulsory contact is used on a physical through path of its own actual chain. Different chains have private open parts.

## 5. The positive chain lies on the original radius geodesic

There is a stronger geometric conclusion from the **full original star** property. If a connected actual ball meets the open part of Q but is not contained in it, it must contain an end of Q. A path inside the ball from its own center to an inside or outside witness, or the concatenation of such paths, must cross an actual end because no other exit exists. Thus, since the assigned balls are disjoint, at most two of the s balls meeting Q can fail to lie wholly in its open part. More precisely a ball meeting Q at an endpoint already contains that endpoint, so these cases are also in the two exceptions. All other assigned balls are genuinely contained in Q's open part.

Each of their chosen low-degree roots is within one edge of its original selected point on P, and b≥1. Those original geodesic points lie in the balls, so P itself meets Q's open part. For large R there are many such balls by (9). Because the root v was marked, it is outside Q's open part, and the far endpoint of P is outside B_j. A simple path with both endpoints outside a true two-ended region can have only one open visit to it; that visit enters one real end and leaves the other, otherwise the path repeats an end. Here that visit is a subpath of the actual original geodesic P. Therefore
$$
                  \boxed{d_Q=d_H(s_Q,t_Q)
                              =\text{length of the visit of P in Q}.}  \tag{12}
$$
No exterior shortcut can beat the true terminal minimum because P is an ambient shortest path; the internal visit attains it. In particular Q is a genuine two-ended chain on the original root-to-depth-R geodesic, with at least \(s-2\) entire selected thin balls in its open part, not a serial chain produced by cutting a closure. Any necessary exterior re-entry has to bypass an interval of actual radial-geodesic span at least \(c_KR^{1-\epsilon}\).

## 6. Its exterior bypass is forced to activate almost at the original ball boundary

Let Q be the chain from §§4–5, with positive excess \(E=E_Q\) so
$$
           E\ge c R/(z+1)\ge c_K R^{1-\epsilon}.
$$
Define U to be the least integer radius of an actual exterior \(s_Q,t_Q\) path from root v: the least radius for which the induced ball contains such a simple path avoiding every chain edge and open chain vertex. It exists by ambient 2-connectivity, and U>j, because Q is a genuine multi-block chain of G; no exterior bypass inside G between its ends can avoid its separating internal articulation. This last claim can be seen directly in the actual block tree of G.

We will show a much later activation. The thin original volume (1) and \(\epsilon<\delta\le1/4\) imply
$$
          \sqrt{m\log(2+m)}=o(E),\qquad
                        m/E=O_K(R^{2\epsilon})=o(R).
$$
Take a large fixed constant B in terms of the signed Steiner comparison constant and put
$$
                   w=\left\lceil B\,m/E\right\rceil+2 .
$$
For large R this is a short integer outer window, \(w=o(R)\), \(R-w>j\). Average over the real depth layers \(R-w,\ldots,R-1\) to find a layer j' with true size at most \(C m/w\). In the induced \(B_{j'}(v)\), the low count is at most \(1+Cm/w\): all vertices strictly before the outer layer retain their original star. The entire Q is already in this ball. If \(U\le R-w\), this ball would also contain a genuine exterior return of Q. Then the signed Steiner theorem for **one** genuine region would give
$$
                  E\le C'\{1+Cm/w+\sqrt{m\log(2+m)}\}.
$$
Choose B large enough so the middle term is ≤E/4, and take R sufficiently large so the other terms are ≤E/4. This is a contradiction. Thus
$$
                 \boxed{U> R-w\ge R-C_K R^{2\epsilon}-O(1).}    \tag{13}
$$
The result specifies a particular real, positively priced, geodesic serial chain and a nearly full-radius lower bound on activation of *its* exterior path. It does not merely infer that some unknown comparison component reaches remote depth. Every real exterior bypass of this Q must reach beyond that nearly full-radius cutoff.

Equivalently choose any actual internal chain articulation p. Every simple \(s_Q,t_Q\) path in H avoiding p is genuine exterior: if it used the open chain, the only permissible exits are its two ends, so it would have to traverse the internal chain and its joint p. A path using a chain edge but not an open vertex would have to be an edge directly between the two ends; that cannot be an edge of a genuine multi-block chain. Thus (13) is also a robust **one-vertex deletion distance-to-exterior wall** for every internal joint of this same chain. H−p is connected by true 2-connectivity; the path is not claimed nonexistent, only unavailable before the stated depth. The time/distance at which payment eventually occurs could be much greater, and no absolute ceiling is obtained.

This is compatible with the earlier Pass 703 one-articulation equivalence and delayed activation volume payment. Here the new information is the actual chain containing polynomially many separated balls, lying on the original geodesic, with a positive interval menu and a concrete lower bound on activation depth; the abstract serial chain of Pass 713 has been replaced by a physically licensed region.

## 7. The wall forces a long detour around a cheap actual joint

Write \(d_H(v,s_Q)=a_s\) and \(d_H(v,t_Q)=a_t\), with \(a_s\le a_t\) after orienting Q along P. Since both lie in B_j and (12) gives \(d_Q=a_t-a_s\), every exterior path must have length at least
$
                2U-a_s-a_t
                 =d_Q+2(U-a_t)
                 \ge d_Q+cR,                                  \tag{14}
$
using its real visit to some depth≥U and \(a_t\le j<3R/4\), (13), and large R. Thus the exterior cost exceeds the actual shortest internal terminal price by a **linear-in-original-radius detour**, not merely by the thin subball scale.

We can also choose a cheap real internal joint on P. The assigned s balls' complete visits in distinct constituent blocks give at least s distinct internal articulation contacts (choose a contact in each block other than the global ends, possible for every block of a multi-block chain; distinct balls cannot contain the same contact). By the absolute linear edge bound, or the elementary proper-order edge bound of [Pass 693 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4898f1ba3ba8a9a37387b943117e5eac4db416ef/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-693.md#1-input-and-minimum-licenses), the sum of their original degrees is at most \(C m\): they retain their full stars in G. Choose one such p with \(\deg_H(p)\le C m/s=O_K(R^{\gamma+2\epsilon})\). With the concrete exponents of §1 (or the additional parameter restriction \(\gamma+2\epsilon<1\)), this is \(o(R)\).

Let u,w be the predecessor and successor of p on the actual geodesic P through Q. Their true H distance is two; the chosen path u-p-w is a single excursion when p is deleted. They belong to opposite sides of the internal chain articulation, so any simple u,w path in H−p must include a genuine exterior return between the two ends of Q. Indeed the only possible exits from their respective chain sides are the corresponding real ends; a path between them without p cannot traverse the internal chain. By (13), the u,w detour reaches depth at least U, hence its length is at least \(2U-d_H(v,u)-d_H(v,w)\ge cR\). Apply the one-excursion estimate of [Pass 674 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4898f1ba3ba8a9a37387b943117e5eac4db416ef/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-674.md#1-excursion-transfer-without-a-degree-assumption) to F=H−p, which is connected by 2-connectivity, and q=2, k=1. Its low count is at most \(1+\deg_H(p)\). It gives
$
                   cR\le d_{H-p}(u,w)
                       \le C(2+1+\deg_H(p)+\sqrt{n\log(2+n)}).
$
Absorb the cheap joint degree to obtain \(n\ge c'R^2/\log(2+R)\) by the usual inversion (if n≥R² the claim already holds). This is an independent physical short-turn certificate of the **known conditional near-quadratic ambient bill**, not an improved unconditional n-versus-radius bound. It also provides a concrete strategically selected turn whose detour must be large, outside the whole thin-ball interior, despite its middle vertex having sublinear degree. We have not proved that the remote detour is impossible.

## 8. Controls and next target

[Deterministic controls](check_pass_714.js), [receipt](check_pass_714.txt) check the real block decomposition, full original stars of open chain interiors, genuine complete versus partial block visits, uniqueness of complete visits by disjoint paths, containment of a ball meeting a chain when neither end is in the ball, actual root-path crossing, and the delayed-window arithmetic. These generic fixtures may contain dyadic cycles; the controls do not verify the signed or all-scale proof inputs in Lean.

The next question is whether a very long true geodesic chain with mandatory separated contacts permits **replacement at a joint, or two distinct physical exterior choices whose signed lengths cannot both avoid powers of two**. Any such proof must retain true degrees and actual exterior paths. A path entering an open chain cannot be counted as its own exterior. The chain's large genuine menu and its almost-full-radius activation wall are a concrete starting obstruction. No conclusion that the chain is impossible has been made. Ordinary radius≥6, five p5 patterns open; no numerical increase or unrestricted vertex/circumference ceiling and no solution.
