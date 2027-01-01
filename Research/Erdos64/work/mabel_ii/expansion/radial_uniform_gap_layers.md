# Growth at every merger inside a large-gap receiver

1 January 2027 UTC. Apply the [physical exit test](low_exits.md) to the **successive distance layers inside each escaping component**. One boundary label may split into many separate approaches. We count these approaches before they connect to one another, including different ones at the very same label. The ambient receiver need not have bounded order or bounded degree. No two-endpoint price ratio is assumed on the escaping components themselves.

## 1. First layers at a gap

Take a finite simple dyadic-free 2-connected X on \(n\le2N\) sites with at most three sites below degree three, and distinct terminals x,y with consecutive simple path lengths \(a<b\). Write \(g=b-2a\). Let P be the union of all actual terminal paths of length at most a. By [the exit geometry](low_exits.md#1-the-geometry-of-all-exits), every component U off P has at least two different boundary contacts on P, and every P-ear between different contacts costs at least g. Put
\[
                H=\lfloor(g-2)/4\rfloor,\qquad
                p=1/(1-\delta),\quad q=1+p,\quad b_*=p/q,
                   \qquad F(t)=t^q/\ln^p(2t),
\]
using [the uniform exponents](radial_uniform_turn.md#1-parameters-and-statement). Require H sufficiently large and \(a+1\le\epsilon H\) at a sufficiently small fixed \(\epsilon>0\), in particular allowing \(a=o(b)\). This is the small-minimum branch of [the ring application](ring_receivers.md#3-every-large-receiver-has-its-own-order-bill).

Measure actual distance to P. Let \(U_j\) be the induced part of U at levels 1 through j, and write \(S_j(U)\) for its last layer. Every component of \(U_H\) touches **one distinct label only**, although different components may touch the same one. Indeed each site through level H has a path of length at most H to some label, avoiding P before that last step. Two choices of different labels at the same site or at adjacent sites give a walk with distinct ends on P of length at most \(2H+1<g\). Erasing repetitions gives a prohibited proper ear. Thus the label is constant on each such component. Call these initial components the parts at H.

## 2. Every subsequent join pays in its own component

For \(j\ge H\) take any component A of \(U_j\) containing m parts at H. Every component contains at least one, since a shortest approach to P stays inside until reaching P. At level \(r\in[H,j]\) let \(k_r(A)\) count the components in A of levels at most r. Thus \(k_H(A)=m,\ k_j(A)=1\). For \(m\ge2\) put
\[
        D(A)=\sum_{r=H+1}^{j}(r-1)\{k_{r-1}(A)-k_r(A)\},
                    \qquad \bar t(A)=D(A)/(m-1)\ge H.
\]
There is a fixed \(c>0\) for which every such A satisfies
\[
      \boxed{\quad |A|\ge c(m-1)F(\bar t(A))
                 \quad\text{or}\quad |A\cap S_j(U)|\ge c D(A).\quad}       \tag{1}
\]
In particular the entire U, with distance cutoff beyond its last actual site, must satisfy the first alternative. Its coefficient charges the **number of parts**, possibly much greater than its number of distinct labels, and the actual mean time of joining those parts.

For each label of A take one true price-at-most-a path of P containing it. Their union Y is connected since all use x,y. Keep A, all its actual incidences into Y, and those paths, without bringing in other U components. This actual graph J has
\[
             |J|\le |A|+m(a+1),\qquad
            z(J)\le |A\cap S_j(U)|+3+m(a+1).
\]
All first contacts belong to the at most m labels included. Thus distance from A to Y in J equals distance to P throughout A. Indeed every shortest approach from a site of A sees first-contact sites of the same component at level j. Applying [the simultaneous merger inequality (1)](radial_uniform_mergers.md#1-first-connections-at-a-boundary) in J at threshold H costs no exceptional merger since Y is connected. It gives
\[
     D(A)\ll |A\cap S_j(U)|+3+m(a+1)
           +|J|^{1/q}\big((m-1)\ln(2+|J|/(m-1))\big)^{b_*}.
\]
The old charge \(3+m(a+1)\) is an arbitrarily small fixed fraction of \(D(A)\) by the choice of \(\epsilon,H\). Invert the last term as in [the first-activation proof](radial_uniform_turn.md#5-volume-or-a-thick-sphere-from-the-first-active-turn), absorbing \(m(a+1)\) in the resulting order lower bound. This proves (1).

### A separator in place of a last layer

For this use let \(Z\subset U\) consist of sites of depth greater than H, take any union of components of \(U-Z\), and adjoin Z. Take any connected component A of the resulting induced subgraph that meets a part at H. All its sites up to H are in whole original parts at H. Distances to the restored Y cannot decrease, and the distances in those initial parts are unchanged since all their decreasing approaches stay in them. No claim of unchanged distances above H is necessary. Any site of A missing an X incidence after restoring Y belongs to Z. Use the \(t h_t\) portion of [the merger estimate](radial_uniform_mergers.md#1-first-connections-at-a-boundary) at t equal to H. Thus
\[
               m\ge2\quad\Longrightarrow\quad
       |A|\ge c(m-1)F(H)\quad\text{or}\quad
                              |A\cap Z|\ge c(m-1)H .             \tag{2}
\]
This test needs no bypass for the open part of A in X. A connecting subgraph inside the actual low-price P was sufficient.

## 3. Retained volume after an arbitrary number of activations

Fix one U and any \(T>H\). Let
\[
                 M=k_H(U)-k_T(U)
\]
be the number of joins of the initial parts already made there. Let \(L\ge8\) be any integer and \(V=|U_{T+L}|\). Then
\[
 \begin{split}
                 V&\gg M\min\{F(H),H L\},\\
     V&\gg M\min\{F(H),H L^p\}
                              \quad\text{or}\quad n\gg M H F(L).    \tag{3}
 \end{split}
\]
The second order n refers to the whole original 2-connected receiver X. The tested volume V counts only sites inside U.

Use \(M>0\). If \(V<c_1 M F(H)\) for a sufficiently small fixed \(c_1\), every cut between \(U_r\) and \(S_s(U)\) within \(U_s\), \(T\le r<s\le T+L\), has order \(\gg M H\). To check this, take a minimum vertex separator Z on levels r through s by trimming at last source visits. Let A run over the connected components after retaining all components off Z meeting \(U_r-Z\) and then restoring Z. This calculation is within \(U_s\). The choice excludes every point of \(S_s(U)-Z\) from the retained part, so every edge loss within U occurs at a Z site. Each A meeting an initial part therefore qualifies for (2). It is immaterial that some Z sites have edges into many discarded components. All \(U_T\) components are retained, though several can belong to one larger A. Over the latter components \(\sum_A(m_A-1)\ge M\) ignoring zero-part components. The ones paying by volume in (2) can account for at most \(V/(c F(H))\le M/2\). The other components pay the cut size, giving the claim. This also proves the first line of (3), since each layer is itself an allowed cut and (1) applies at level T.

### A second distance for the stronger window

It is insufficient just to start at the previously activated components and use distance from all of P. A path can leave one activated component, reenter a different lower-level component and use a bottleneck much nearer P. For example give each of u,v,z its own old contact, hence depth one. Join u to v by \(u-l_0-m-l_1-v\). At each i connect \(l_i\) to z by \(l_i-e_i-h_i-d_i-w_i-z\), and from z use two further disjoint arms of four edges to depth five. Here \(m,e_i,d_i\) have depth three, \(h_i\) depth four and \(w_i\) depth two. At threshold two the u and v parts are distinct. At three they have joined while z is in a separate part. From the joined part to the depth-five sites a cut of size one at z suffices, but any cut restricted to depths three through five costs at least two. The two routes along the two arms and from the two \(e_i\) share only z. This is a layered-graph example for the cut rule, with no dyadic or degree premise.

Only for the remaining Menger tests put \(A_*\) equal to the union of the \(U_T\) components with at least two initial parts. It has at most M components. Give each edge internal to a part at H cost zero and all other U edges cost one. Let f be distance from \(A_*\) in this metric, and put \(A_r=\{f\le r\}\). The purpose of f is to make each initial part stay at a single level. There are no contractions in the physical graph. We have \(A_0=A_*\), every \(A_r\) component meets \(A_*\), and \(A_r\subseteq U_{T+r}\). For the latter assertion a zero-cost segment is entirely at actual depth at most H, so after the last such segment only the remaining unit steps can increase actual depth. Without one, start at actual depth at most T.

For \(0\le r<s\le L\) take a minimum vertex separator Z from \(A_r\) to the sites \(f=s\) in \(U[A_s]\). Trimming at the last inner visit permits \(Z\subseteq\{r\le f\le s\}\), also when \(r=0\). Retain the components off Z meeting the surviving \(A_r\), restore Z, and in that union keep just the components meeting \(A_*\), forming R. The entire \(A_r\) survives, including separator sites there and all their induced edges. Every retained site off Z has \(f<s\) and all its U neighbors remain. Each retained component contains one or more **whole** active components of \(U_T\), including at least two whole parts at H.

Let k be the number of whole parts at H in R. A part only partially retained must contain a Z site, by connectedness and the preceding neighbor observation. Thus at most \(|Z|\) parts are partially retained. They meet at most that many additional old labels since each part at H has just one label.

For the rank test take **all of R at once**, with every actual incidence from R to P restored. Include a price-at-most-a path on P for each label of a whole part. Keep the other labels too, but no connecting paths need be added for them. The order is at most
\(V+k(a+1)+|Z|\), and the low count at most \(3+k(a+1)+2|Z|\). This is why a high contact of a partially retained part costs at most one, without a multiplier a or the number of incident edges.

Take the parity of incidences to P in each whole part. Supposing one retained R component has m whole parts, at least \(m-1\) of these parities there are independent even with the extra labels. Indeed choose a base part there, and from every other whole part take a route in R to the base starting and ending at actual feet. Close using the two chosen incidences and a path between their two P labels in the connected union on P, or the common label itself. These are genuine simple cycles, one at a time. Their tested vectors have ones at exactly the two indicated parts. Across different components of R the tests remain independent on omitting one base per component. In total the joint rank is at least \(k/2\) and at most k. A nonzero functional for one whole part charges H genuine edges reaching the next level **in the original distance to P**, since a P excursion reaching the feet of another part, whole or partial, must leave \(U_H\). These charges are disjoint inside the different whole parts. Apply [joint representative accounting](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host) with the displayed low and volume bounds. Absorbing \(k(a+1)\) gives
\[
                 k\ll |Z|/H+V/F(H).                             \tag{4}
\]
In fact if the separator already costs a fixed fraction of \(kH\), the assertion is immediate. Otherwise the support estimate forces order at least a fixed multiple of \(kF(H)\) and the added order is absorbable. We have \(k\ge M\), so every such separator costs \(\Omega(MH)\) when \(V<c_1 M F(H)\) and \(c_1\) is sufficiently small. This works even when the last level would be empty.

### Two successive cuts

Take consecutive f-widths \(\ell_i=\lfloor L/2^i\rfloor\) while \(\ell_i\ge8\), from zero, and \(r_i=\sum_{j\le i}\ell_j\). Suppose \(V<c_2 M H L^p\) as well as the preceding volume assumption. Bounded L are already covered by the first line. As in [the geometric cut proof](radial_uniform_annuli.md#2-superquadratic-growth-or-a-larger-global-volume), take the first pair of successive cuts with \(k_{i+1}\le16k_i\), where \(k_i\) now denotes separator sizes. Such a pair exists by \(V<c_2 M H L^p\), and \(k_i\gtrsim16^{i-1}M H\).

Use the first linkage in U, starting at the last visit of \(A_{r_{i-1}}\) and ending at level \(f=r_i\). Its \(k_i\) paths lie in \(U[A_{r_i}]\), hence survive in R for the second cut. Take the first \(\lfloor\ell_i/2\rfloor\) edges per path. Restore to R just its actual P neighbors and all the R incidences to them. The graph has order at most \(V+O(k_i)\) and low count \(O(k_i)\) by (4) for the second cut: there are \(O(k_i/H)\) whole initial parts and \(O(k_i)\) partially retained ones. In particular there are only \(O(k_i/H)\) **low-level labels**, meaning labels having any retained incidence at a site of \(f<r_i\). Such a site belongs to a whole part, since a part meeting Z has constant f at least \(r_i\). Neither a uniform layering on the old labels themselves nor a degree bound is assumed.

If at least half the prefixes lie individually in nonbridge blocks of this graph, [the path estimate](radial_uniform_all.md) gives \(V\gg k_i\ell_i^p\gg M H L^p\), impossible. Otherwise take one internal block transition on each of the other prefixes. Use the source \(A_{r_{i-1}}\) together with the low-level labels. It has \(O(M+k_i/H)=O(k_i/H)\) components, and the trimmed paths avoid it after their first sites. By [the disconnected-source bound](radial_uniform_components.md#3-an-omitted-common-core-costs-only-its-number-of-labels), there remain \(\Omega(k_i)\) transition sites with disjoint successor components missing this whole source.

The transition sites have f at most \(r_{i-1}+\ell_i/2\). Witness a nonzero parity into each successor component by ambient 2-connectivity in X. A witness has to leave that component without using the transition site again as an intermediate point. Before the first exit or first visit to a P label it must reach f at least \(r_i\). Indeed any missing U incidence is at Z and every visited label must be one of the higher ones. The f-coordinate is 1-Lipschitz on the actual U path until then. Thus at least \(\ell_i/2\) edges are charged in U for each such component. By [the joint support argument](radial_uniform_components.md#4-stronger-windows-with-an-aggregate-exception-bill), \(n\gg k_i F(\ell_i)\gg M H F(L)\). This proves (3) with the original physical graph X as the ambient graph of the parity tests.

## 4. Simultaneous use over different escaping components

Take, in each of any number of distinct U's, a possibly different activation depth T, and let \(M_U\) count its already joined parts as above. For a fixed L, among the U's with
\[
             |U_{T+L}|<c_3 M_U\min\{F(H),H L^p\},
\]
one has the joint bill
\[
                        H\sum M_U\ll n/F(L).                    \tag{5}
\]
Indeed group the exceptional U's by their selected cut index i. Their charged outward portions in the original X are disjoint even at common old contacts, since the portions stay inside their own U. Thus \(n\gg F(\ell_i)\sum k_i\) at each i. Since \(16^{i-1}F(\ell_i)\gg2^{(4-q)i}F(L)\), the resulting upper bounds sum geometrically. This proves (5).

In particular set \(L=H\). Every active component family either has the superquadratic cost already in H further layers for most of its activated parts, or must spend the stronger factor \(H F(H)\) per exceptional merged part in the original receiver. This does not upper-bound the first activation depth, nor prevent a connected component of very large order carrying all the required labels.

## Controls

Run `python -B radial_uniform_gap_check.py` with NetworkX for [the two-distance and partial-part controls](radial_uniform_gap_check.py) and [their receipt](radial_uniform_gap_check.txt). This includes a failure of the unmodified separator rule, and checks restoration of actual stars off the second cut, zero-cost levels on the chosen parts and the rank on complete parts while some of the others are split by the cut. The numerical comparison and limiting inputs are separate.

## 5. Near-minimum gaps with long preceding paths

There is also a whole-receiver version when the original low-price witness length a is too large to pay separately per contact. In the [mixed-contact separation lemma](shared_gap_charges.md#1-separation-with-no-cap-on-the-distance), write R for the lower bound on the price between distinct contacts through any high component. Use \(H=\lfloor(R-2)/4\rfloor\) sufficiently large. Take the entire connected low subgraph as Y, including all its sites, in [the general merger bound](radial_uniform_mergers.md#4-every-activation-slope-at-the-same-later-radius). At depth H each reached part has only one label by the argument of §1. In particular the count of eventual mergers above H is at least the number of mixed contacts minus one per open component. When several open components share a low contact the corresponding combined high component only decreases this lower bound on the number of directions.

At each \(T>H\), use just the mergers from H through T. Write M for their number and D for their total activation depth minus one per occurrence. At every subsequent depth j, either the actual reached graph **including Y once** has order \(\gg M F(D/M)\), or the exterior sphere has \(\gg D\) sites, with the original low sites paid as usual. Use nonzero M and sufficiently large H. The aggregated volume comparison with L further layers and the larger global alternative follow from (4) of the merger proof. This version works with no upper bound on \(a/R\). Its order bill includes all the low sites of Y in the sense of sites lying on low-price paths. Unlike §2 it does not charge the exterior alone when Y itself already pays the entire required volume.
