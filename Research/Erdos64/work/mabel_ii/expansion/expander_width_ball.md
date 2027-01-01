# The cost of a small neighborhood around a width witness

1 January 2027 UTC. This combines [the reverse descent](expander_reverse_width.md) with an actual family of outward paths. A small neighborhood need not itself have few damaged vertices. Either it supplies a qualifying induced region or many of the outward paths change blocks. For a connected starting set the disjoint paths force **separate** physical length expenditure in a common cycle-space representative. Section 6 removes the connectedness condition by a packing and block-cut argument.

## 1. A local alternative and the global bill

Let G be simple dyadic-free and 2-connected on \(n\le2N\) sites, with at most one below degree three. Use the [uniform path exponent](radial_uniform_all.md#1-statement-and-order-convention) \(0<\delta\le1/4\), the [strict expansion exponent](expander_beyond_half.md#1-statement-and-constants) \(a=1/(2-\zeta)>1/2\), and put
\[
          s=(2a-1)/8,\qquad r=\lceil h^{1-\delta/16}\rceil,\qquad
                   p=1/(1-\delta),\quad q=1+p .
\]
In particular \(0<s<\delta/100\). A connected set Y in G will have one of these lower certificates for large h:

* \(1+\operatorname{tw}(G[Y])\ge h\).
* Y contains h distinct sites such that after every deletion of at most \(h/8\) vertices from **G** some component still has more than half of the h sites. For instance the [disjoint-list criterion](expander_reverse_width.md#3-contact-criteria-for-the-lower-witness) can be verified using linkages anywhere in G, not necessarily inside Y.

Write \(B_j(Y)\) for the sites at distance at most j from Y. Suppose
\[
                            |B_{5r}(Y)|\le h^{2+s}.              \tag{1}
\]
There is the following alternative.

1. There is an actual induced 2-connected subgraph K inside this neighborhood of order \(v\gtrsim h\), expansion \(\alpha(K)\ge (s/12)v^{-a}\) and low count \(z=o(v)\) with \(z/(\alpha(K)v)\le24/s\).
2. The graph G has \(f\gtrsim h^{1-2s}\) actual rooted branches as in §3, each costing at least r distinct edges of a common connected quotient representative. With the uniform inputs of [the representative test](radial_uniform_turn.md#1-parameters-and-statement),
\[
                    n\gtrsim h^{1-2s}r^q/\ln^p(2h)
                               \ \gg\ h^{3+\delta/2}.           \tag{2}
\]
Here \(\gg\) in the last comparison means a diverging ratio. The first alternative is impossible at arbitrarily large h by [the large-block escape](expander_subquadratic_escape.md) with its additional fixed-modulus hypotheses. Independently, the only case calling for that alternative is a cheap cut in §2. Its width contradiction follows also by [the direct tree-decomposition bound](expander_reverse_width.md#4-an-alternative-width-upper-bound-without-the-extra-block-ratio-input), without those additional hypotheses. Hence every such connected set in a sufficiently large minimum has
\[
       |B_{5r}(Y)|>h^{2+s}\quad\text{or}\quad
                    n\gtrsim h^{1-2s}r^q/\ln^p(2h).             \tag{3}
\]
For pairwise disjoint sets \(B_{5r}(Y)\) satisfying (1) in a single graph, the right side of (2) **adds** at fixed h up to a common constant. The witnesses themselves can be chosen in distinct lobes if the ordinary minimum has a cutvertex, by applying the theorem separately in the two true one-defect lobes. We make no hypothesis about the number of incidences at a root or about a bound on distances outside the given neighborhood.

## 2. A cheap cut would give the induced region

Use the actual distance layers. Request
\[
                              m_0=\lceil h^{1-2s}\rceil
\]
vertex-disjoint paths from Y to the layer at \(3r\), with endpoints counted. One may stop on first arrival and trim to the last visit to Y. If these paths do not exist, Menger gives a vertex set D of size less than \(m_0\) meeting every such path, allowing losses at the ends. Take U to be all sites reachable from \(Y-D\) in \(G-D\). It lies strictly inside that layer and its entire exterior B is in D. This works also for an empty final layer. For \(F=G[U\cup B]\), the order \(m\le h^{2+s}\) by (1), and its low count d is at most \(|D|+1\), since all U stars are present.

The induced F has bag size \(1+\operatorname{tw}(F)\gtrsim h\). In the first case of §1 simply delete the lost Y sites at a loss of at most \(|D|\) in bag size. For the second case, suppose a centroid of a tree decomposition with weight on the surviving designated sites has a bag of size below \(h/16\). Delete that bag and D in G. Every surviving designated site is in U, and cannot reach any other site by going outside U after removal of D. No surviving component can have over half the original terminal count, by the centroid test. But \(|D|=o(h)\), contradicting the lower certificate.

Apply [the reverse descent §1](expander_reverse_width.md#1-a-descent-with-an-explicit-lower-bound) with its exponent s as here and \(T=m^{1-a}+d+4\). For a lower bound \(w\gtrsim h\) on bag size as just obtained,
\[
      T(2m/w)^s\ll
           (h^{(2+s)(1-a)}+h^{1-2s})h^{(1+s)s}=o(h).
\]
Indeed \(2a-1=8s\). Thus the descent applies and gives precisely alternative 1. In particular an order \(o(h^2)\) of U is allowed, and the expansion and ratio in that alternative concern the same induced subgraph, not different descendants.

## 3. Actual branches for the remaining outward paths

Now keep the \(m_0\) disjoint paths. Choose an integer \(R\in[4r,5r]\) with last layer of size \(O(h^{2+s}/r)\) by averaging. The connected induced graph \(W=G[B_R(Y)]\) has order \(v_0\le h^{2+s}\) and low count at most \(1+O(h^{2+s}/r)\). In each path going from Y to its first hit of level \(3r\), keep the part from its last hit of level r before that first hit. These disjoint parts have at least \(2r\) edges, stay between levels r and \(3r\), and have disjoint prefixes back to Y.

Only \(o(m_0)\) such parts are contained in single 2-connected blocks of W. Indeed at g such parts the uniform path estimate applied to W gives
\[
      2r g\ll v_0^{1-\delta}
                    (1+h^{2+s}/r+g+v_0/N)^\delta
               \ll h^{2+s} r^{-\delta},
\]
since \(g\le m_0\) and \(v_0\le 2N\). Therefore \(g=O(h^{2+s-(1+\delta)(1-\delta/16)})=o(h^{1-2s})\). We have made no assumption that all paths in W lie in blocks.

On each remaining part choose a site x where consecutive edges belong to different blocks of W, including bridges in this comparison. The two neighbors in question are separated in \(W-x\), since a joining path would give a cycle through both edges. The predecessor still reaches Y along the original path. All of Y is connected in \(W-x\), since x lies outside Y. Thus the component \(C_x\) of the successor misses the whole Y.

For different paths with choices x and y, the prefixes in W show \(y\notin C_x\) and \(x\notin C_y\), because the paths are disjoint. In particular the \(C_x\) are pairwise disjoint. For example if \(C_x\) met \(C_y\), the connected subgraph \(C_x\cup\{x\}\) avoiding y would then place x in \(C_y\). This is why a connected starting set and **genuine disjoint paths back to it** enter the proof.

On G take the binary functional on its cycle space counting edges from x into \(C_x\) modulo two. It is nonzero since G is 2-connected and the two neighbors of x can be joined avoiding x in G. A witnessing simple cycle with odd value must leave W on the \(C_x\) side before returning to x. Thus it uses at least r edges of W inside \(C_x\cup\{x\}\), because its first departure must reach level R from depth at most \(3r\). These charged edge sets are disjoint across x. They are also disjoint between the different neighborhoods allowed in §1.

## 4. Joint comparison

Use all \(f\gtrsim h^{1-2s}\) such functionals together, or the entire list for any disjoint family at this h. Project to their actual image, of dimension at most f. By [the connected representative bound](expander_quotient_support.md#1-the-support-bound) with [the uniform input convention](radial_uniform_turn.md#1-parameters-and-statement), the total number of cyclic edges in a minimizing representative is at most
\[
              C\{1+n^{1/q}(f\ln(2+n/f))^{p/q}\}.
\]
Every functional has some nonzero preimage there, hence a witnessing **simple** cycle there by decomposition. The witnesses need not be disjoint. The r required edges for each lie in their own disjoint charged parts of §3. Thus the display is at least fr. Rearranging gives
\[
                         n/f\gtrsim r^q/\ln^p(2r).
\]
For the logarithm, if \(n/f\ge r^q\) there is nothing to prove, and otherwise its logarithm is \(O(\ln(2r))\). This proves (2) and the additive assertion, since \(1-2s+(1-\delta/16)(2+\delta)>3+\delta/2\). No independence of the binary tests was assumed.

The local alternatives here are lower requirements at actual width witnesses. They do not prove such a witness of prescribed width exists at a specified distance from a boundary. In particular a long list of two-ended passages in series need not supply the contact certificate in §1.

## 5. Checks

Run `python -B expander_width_checks.py` with NetworkX. The [finite script](expander_width_checks.py) computes exact bag sizes by vertex elimination and checks 4,975 side splits and 273 block choices. It tests 224 separate physical branch charges with connected starting sets and verifies 500 rational scale margins. [Receipt](expander_width_checks.txt). The fixtures test these individual geometric or algebraic claims, without imposing all hypotheses of a first witness.

## 6. The starting set may be disconnected

In fact the order dichotomy (3) and the additive bill extend to **arbitrary Y** with either of the two stated certificates. At a cheap cut the proof in §2 uses no connectedness of Y. Here are the two changes to the other case. Put \(m_0=\lceil h^{1-2s}\rceil\).

First suppose at least \(m_0/100\) sites of Y can be selected at pairwise distances exceeding \(r/10\). Then their closed balls of radius \(l=\lfloor r/30\rfloor\) are disjoint. If (1) holds at least half of these balls have order
\[
                    O(h^{2+s}/m_0)=O(h^{1+3s})
                                      =o(l^{1+\delta/2}).
\]
They are completed since other centers lie farther away. The [disjoint thin-ball estimate](radial_uniform_turn.md#1-parameters-and-statement) charges their count times \(l^q/\ln^p(2l)\) to n. Equivalently use its individual articulation tests and the same joint representative as in §4. This gives (2), including the additive use across disjoint neighborhoods.

Otherwise take a maximal such separated set and put \(Y'=B_{\lfloor r/5\rfloor}(Y)\). Every component of \(G[Y']\) contains a selected site, by maximality and shortest paths back to Y. It follows that \(G[Y']\) has fewer than \(m_0/100\) components. The graph W in §3 may now have more than one component, an allowed input in the path estimate there. The selected sites x of block change are outside \(Y'\); their pairwise disjoint prefixes still reach Y.

In this setting discard any x whose successor component \(C_x\) in \(W-x\) meets \(Y'\). There are fewer than \(6m_0/100\) such losses.

For the count contract each connected component of \(G[Y']\) in **W itself** to one root vertex, dropping loops and duplicates, then take the block-cut forest of this contracted graph. None of the x sites is contracted. A separation between the predecessor and successor at x is preserved, since no contracted set crosses it. For each component retain the minimal subtree connecting its root vertices. Any discarded x is a site node in this subtree, since two roots are separated there. Its paths in the full forest to the root vertices cannot all be blocked by the other discarded site nodes, by its own physical prefix. In the retained subtree the number of roots and branching nodes together is at most twice its number of roots. Suppress every degree-two nonroot node between them. Along the open part of each resulting chain at most two discarded sites can occur: a third would be blocked in both directions from every root by two of the others. Thus there are at most six times the total number of roots in discarded sites. This is below \(6m_0/100\), as claimed.

Every remaining \(C_x\) misses all of \(Y'\). The proof in §3 that different such branches are disjoint now uses the disjoint prefixes and this last property. It does not need further connectedness. These give \(\Omega(m_0)\) charges, proving (3). In particular for a set of h robust terminals one can start from just those h sites, without presupposing a short connected subgraph joining them.

The [same finite control](expander_width_checks.py) checks this last forest condition on 6,756 admissible marked-tree lists and encounters 829 blocked lists. This checks the necessary path-to-root condition only; the proof above needs no sufficiency claim.
