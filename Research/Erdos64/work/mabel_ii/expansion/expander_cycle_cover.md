# A sparse list of fixed boundary pairs covering all physical edges

2 January 2027 UTC. This uses the [ball test and complete product](expander_paired_cores.md) to reverse the first-exit question. Before examining a physical separator we can select a small set of actual terminal pairs. Every physical edge lies on a short simple passage at one of these very pairs, with a disjoint private adjustable return fixed for that pair. The same terminals still work as first hits **after any additional sites are marked**.

## 1. A disjoint choice of the returns

Use the hypotheses of [the adjustable relation](adjustable_expansion.md#1-the-simultaneous-statement), its price R and \(H=\min(n,H_R)\) as in [the paired proof](expander_paired_cores.md#1-the-comparison). Fix k and choose a maximal list of pairwise disjoint closed balls of radius \(r=\lfloor R/50\rfloor\) in the cyclic distance on physical edges. Let their centers be \(e_1,\ldots,e_p\). By [the size of every such ball](expander_paired_cores.md#2-the-size-and-colors-of-a-cyclic-ball),
\[
                 \boxed{\quad p=O(n/H).\quad}                  \tag{1}
\]
Assign each physical edge to one of the centers within distance \(2r\), available by maximality. These are different sets of edges covering X. The assignment can always give the centers themselves to their own cells.

Each ball admits at least \(c_k H\) pairwise disjoint and pairwise nonadjacent connected open networks of bounded order with k independent ordinary unit changes, all chosen sections contained in the open network. Indeed use the same proof without side colors, marking earlier networks and their contacts inside the ball. Every edge at an open site is retained in the ball, since all its true stars are present. Hence **between** different balls the selected open sets are also disjoint and nonadjacent, by edge disjointness of the balls. Exterior contacts can be shared. Each network has exactly two different exterior contacts in X.

Select two networks per ball, or any integer \(2\le j\le c_k H\) of them. For a cell edge f and each of its j networks except possibly one, there is a path of length at most R between that network's two exterior sites, containing f and avoiding all its open sites. Moreover the path can be closed using the network with all k unit changes, giving genuine cycles of lengths at most R retaining f. To see this discard the one network, if any, with an open incidence at f. All others have a marker edge at distance at most \(3r\) from f. A realizing cycle has a proper passage inside the network, since f is an outside edge. The complementary arc is the desired path and we can substitute the choices for bounded extra cost. All assertions concern separate choices of a cycle.

For a network with contact pair \(x_i,y_i\), choose its returning interval \([a_i,a_i+k]\) at bounded price, with \(a_i\ge2\). The **whole** terminal graph on X with the open network omitted has no \(x_i,y_i\) price in
\[
              \bigcup_{D\in\{4,8,16,\ldots\}}
                            [D-a_i-k,\ D-a_i].                 \tag{2}
\]
This follows by closing independently through that network. In particular the covering paths are drawn from genuine spectra with forbidden intervals, one and the same list of forbidden intervals per pair. A route for one network may pass through some other network. Each supplied adjustment is disjoint from its **own** entire exterior path.

## 2. A first-exit cover after arbitrary additional markings

At \(j=2\) let T be the set of all actual contact sites of the \(2p\) networks. There are at most \(4p\) sites. For **any** \(Y\supseteq T\) and any component W of \(X-Y\), every physical edge with an end in W occurs on a proper passage between two different Y labels through W of price at most R. Indeed take a covering path in §1 at one of the fixed pairs and split at successive Y visits. Its segment containing that edge has the required two distinct ends by simplicity. Thus all of W, including every one of its attachment edges, is covered at once in this sense. The price cap is individual, without a disjointness requirement among the passages.

When \(R=\lceil n^r\rceil\), \(1/q<r<1\) and \(g(r)\) as in [the power tradeoff](adjustable_expansion.md#4-a-whole-tradeoff-in-fixed-powers), write \(t<\min(1,g(r))\). Then
\[
                   |T|\ll n^{1-t}.
\]
One can take \(r<1/2\) and \(t>1-r\). At that choice \(|T|=o(R)\), and in particular
\[
                 \boxed{\quad |T|R=o(n),\qquad |T|=o(\sqrt n).\quad}
\]
In fact with \(r=1/2-\delta/16\), \(g(r)>1-r\) by the explicit coefficient calculation in the short-cycle theorem. The covered supports need much more than \(R\) vertices per distinct pair on average. The sum here is on the number of **actual named pairs**, not all \(\binom{|T|}{2}\) possibilities.

## 3. A small actual scaffold

There is also a 2-connected physical subgraph on \(O(pR)\) edges containing all centers and all their two chosen networks with their contacts. First connect the centers by a tree using pairs at cyclic distance at most \(4r+\lambda_1(X)\). This is possible by projecting the connected basis-step system onto the assigned centers. Realize each tree link by a simple cycle through its two center edges. Start with any short cycle at a single center when \(p=1\). Along tree order all unions stay 2-connected since they overlap in a real edge. To include the bounded networks, use cycles joining a center edge to each of its two markers. If a cycle stays within the network, instead use a short cycle joining the other network to the desired one, through their two markers. Such a cycle can also be attached along an edge by first reaching one of these two markers from the center. In the equality case of a marker and center no preliminary attachment there is needed. Every bounded network including both contacts is 2-connected after an artificial contact edge is added: on deleting an open site every remaining part must see a contact by the unaltered open X stars and 2-connectivity. Thus it can be included in full once an exterior bypass between its contacts has been retained. This uses no artificial edge in the final subgraph.

In particular the least order of a 2-connected physical subgraph whose vertices can be used for Y in §2 is at most \(O(nR/H)\). This does not bound the number of sites of the scaffold missing X incidences. A smaller set of **named** contact pairs is already enough for §2.

## 4. A direct lower test on almost all physical sites

Use in addition the hypotheses of [the full-mass selection](full_mass_lower.md#1-the-lower-tests). This section concerns a 2-connected physical minimum, using the order of that host for n, or one genuine lobe in the exceptional case. Choose
\[
              R=\lceil n^r\rceil,\qquad
              r=1/2-\delta/16,\qquad
              1-r<t<\min(1,g(r)).
\]
Choose a full-star exponent a strictly between r and \(1/2\), available by the sub-half partition. Fix sufficiently small \(\gamma>0\) and pick
\[
           r<\lambda<1/J,\qquad J=(1-\gamma)/(a-\gamma),
           \qquad L=\lfloor n^\lambda\rfloor .
\]
This is possible for small \(\gamma\), and \(\lambda<t\). Use L as the scale called R in the full-mass selection. Its retained induced blocks K cover \(n-o(n)\) sites privately. Write v for their individual orders and \(B_K\) for the original list of marks in each block, including shared sites, missing stars and original low sites. We have
\[
 \begin{gathered}
       L/\ln^3(2L)-1<v\le \lceil L^J\rceil,\qquad
       \alpha(K)\ge c_\gamma L^{-(1-\gamma)}v^{-\gamma},\\
       |B_K|\ll_\gamma \alpha(K)v,\qquad
           \sum_K |B_K|\ll_\gamma n\ln^3(2L)/L.                \tag{3}
 \end{gathered}
\]
For the last assertion use the final marked count of that selection, including the bound for the bounded-mark leaves. The total counts **repeated sites**.

Add to \(B_K\) every site of T from §2 in K. This costs at most \(|T|=O(n^{1-t})\) in total since all repetitions were marked already. Drop blocks where the added count exceeds \(v/L\); their summed order is \(O(Ln^{1-t})=o(n)\). Write \(Y_K\) for the resulting marks. To preserve the bounded ratio to \(\alpha v\) even when \(v\gg L\), one can instead drop blocks where the added count exceeds \(L^{-(1-\gamma)}v^{1-\gamma}\). Indeed each removed vertex is then charged at most
\[
                      L^{1-\gamma}v^\gamma
                        \ll n^{\lambda(1+\gamma(J-1))}
\]
per added site. Require \(\gamma\) small and \(\lambda\) chosen with \(\lambda(1+\gamma(J-1))<t\), possible simultaneously. Dropping both types costs \(o(n)\). On all remaining blocks,
\[
                |Y_K|\ll_\gamma \alpha(K)v,\qquad
                 \sum_K |Y_K|\ll_\gamma n\ln^3(2L)/L .
\]

Fix \(0<\omega<(\lambda-r)/(\lambda J)\). Then
\[
            \sum_K R |Y_K|\,v^\omega
              \ll_\gamma n^{1+r+\omega\lambda J-\lambda}
                                    \ln^3(2n)=o(n).
\]
Consequently after discarding further blocks of summed order \(o(n)\), we can require uniformly
\[
              \boxed{\quad R |Y_K|=o(v^{1-\omega}),\quad
                 |Y_K|\ll_\gamma\alpha(K)v.\quad}              \tag{4}
\]
For every edge of K meeting \(K-Y_K\), the two first hits on a path of §1 form a simple passage in K between two different sites of \(Y_K\), of length at most R with the edge preserved and all open sites in \(K-Y_K\). Indeed split the ambient path at \(Y_K\) and first contacts with K if needed. An unmarked site of K has its entire X star there. Following the path in either direction from that edge cannot leave K before meeting a mark, and its two ends if in K are marked. This verifies the assertion even when the chosen center and both endpoints of its private return are exterior to K.

## 5. A linear list of marked pairs inside each retained block

Here is an additional consequence that avoids paying \(|Y_K|^2\) possible pairs. Fix k and abbreviate \(Y=Y_K,\ b=|Y|\). In each block of §4 there is a **forest on these actual labels** with at most \(b-1\) edges, and a family of \(\Omega_k(v)\) disjoint nonadjacent bounded open networks off Y, each assigned to one edge of the forest. For each network independently, its assigned pair supports an actual simple path through it in K of price at most
\[
                             C_k R\ln(2b) .                     \tag{5}
\]
This path may visit \(O(\ln(2b))\) other label sites. On this one path all k unit changes in the network are available without altering any visit to a label, within the same price bound. The order bound in each invocation of the private-network lemma is on an actual subgraph of X. There is no test of dyadic exclusion on a graph formed by contracting the interiors.

Indeed the marks Y already cover every physical low site and incidence loss. Apply [the bounded network test](finite_private.md#1-local-lemma) repeatedly with previous sites and contacts marked. By (4) there are \(\Omega_k(v)\) disjoint open networks as stated. For each take a marker edge incident with an open site. By §4 it occurs on a proper path between two distinct Y labels at price at most R, so \(b\ge2\). Charge one unit of weight on that unordered pair.

In this label graph, repeatedly take an unweighted graph ball about a current site of maximum **weighted** degree. Choose the first radius j where the next ball has at most \(5/4\) times the current sum of weighted degrees. Such \(j=O(\ln(2b))\) exists since the whole degree sum is at most b times the maximum. At most a quarter of the selected ball's volume crosses outside, by comparison to the next layer. Thus at least \(3/8\) of its volume is internal edge weight, and at most \(5/8\) total edge weight disappears on removal. Take a breadth-first tree of the ball, remove its sites and continue on the remaining weighted graph until no edge remains. At least \(3/5\) of all demands have both ends in one selected ball. Keep these demands. The chosen trees are disjoint, and each of their edges is witnessed by one original proper physical path of price at most R.

For a retained demand with initial pair x,y and marker f, let
\[
                          x=x_0,x_1,\ldots,x_j=y
\]
be its tree route, of length \(O(\ln(2b))\). In K take the union F of the original physical demand path and one chosen witnessing path at each tree step. Then \(|E(F)|\le (1+j)R\). There is a pair \(x_i,x_{i+1}\) with a simple path through f **in F**. To see this use the block of F containing f, allowing a bridge. Project every vertex of F to its own site in the block or to its branch's unique joint there. The images of x,y differ since their original path uses f. Hence some consecutive images differ. Between them the block has a simple path through f, by 2-connectivity or the bridge case. Join the actual endpoints using their separate outside branches. The resulting simple path costs at most \(|E(F)|\) and uses no label outside the displayed list.

This path has both terminals outside the marker's open network, so it traverses the network properly. Its bounded replacements lie inside the same open set, adding \(O_k(1)\) and not changing any of the label visits since all open sets miss Y. This proves (5), including the independent choices. The forest argument did not require disjointness of the physical paths selected at its edges.

## 6. A missing lower inequality at this scale

For an actual pair \(x,y\) in a physical 2-connected block K with mark set Y, let \(N_k(K,Y;x,y,r)\) be the largest possible number of disjoint open networks as in §5 off Y with all the indicated choices extendible to individual x,y paths of cost at most r, with at most \(C_k\ln(2|Y|)\) visits to Y. Use the fixed size bound from [the local lemma](finite_private.md#1-local-lemma). Other labels may occur, but their visits for each path must be fixed during its k changes. Put \(r_K=\lceil C_k R\ln(2v)\rceil\). By the forest bound, every retained block in §4 satisfies
\[
       \boxed{\displaystyle
          \max_{\{x,y\}\subseteq Y_K}N_k(K,Y_K;x,y,r_K)
             \gtrsim_k v/|Y_K|
             \gg r_K v^{\omega/2} }                              \tag{6}
\]
with diverging ratio in the last comparison. The same argument can start with **any prescribed** positive fraction of the originally selected open networks as demands, with changed constants.

Thus a bound \(O(r_K v^{\omega/2})\) on this count for every such genuinely induced block, even for just one fixed k, would suffice for a ceiling. It would also suffice to force a fixed positive fraction of sites outside blocks passing this quantitative test. In this criterion the radius is measured on K itself and the number of visits is to a certified set of all its possible exterior-star losses, not to artificial vertices in the co-occurrence graph. We have not proved the necessary upper bound. In particular high multiplicity for one terminal pair is compatible with all its paths sharing nearly their whole exterior.
