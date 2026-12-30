# Charging repeated visits away from a prescribed set

30 December 2026 UTC. This optimization is separate from [the hard girth floor](even_girth_payment.md). It pays for high occupancy at every site outside a chosen set H. At H it permits arbitrarily many visits. These sites can be on the old support. The argument gives prices at all scales, not only at the penalty scale.

## 1. Objective and the number of free labels

In a finite simple graph G fix \(H\subseteq V(G)\), \(h=|H|\), and \(\lambda>1\). Among all even edge sets choose F maximizing
\[
   W_H(F)=|E(F)|-\lambda\left(c_H(F)+
           \sum_{v\notin H}(\deg_F(v)/2-1)_+\right).
\]
A component always has an edge. Here \(c_H\) counts components missing H. Write \(m=|E(F)|\), \(A=V(F)\) for the incident sites, and \(e_H\) for the sum of positive parts. The empty choice is available, so
\[
     e_H+c_H(F)\le m/\lambda,\qquad
     \#\operatorname{comp}(F)\le h+m/\lambda .                  \tag{1}
\]
Both terms being penalized matter. A cycle through a free label costs nothing if its other sites are new. For example if the circumference is c then \(m\ge c-\lambda\) by trying one cycle.

Suppose G is connected, dyadic-free of order at most [the one-defect minimum](terminal_comparison.md) N, with all sites of degree below three included in H. Then
\[
                      \sum_{x\in H}d_G(x)\le8m+9h+1 .          \tag{2}
\]
Indeed put \(Z=A\cup H\). The incidence multigraph between H and the components of \(G-Z\), with one edge per actual incidence, is a forest. For any circuit including a parallel pair, join the two inner tips in each used component by a simple path, allowing a coincident tip. This gives a physical cycle using no F edge and no A site except possibly in H. A two-edge circuit expands to at least three edges by simplicity. Adding the physical cycle preserves even degrees and does not increase either penalty term, impossible.

For nonempty Z there are at most \(2|Z|+1\) complementary components by [the physical component bound](cut_path_bound.md#from-paths-to-order). To recall the strict comparison, set aside one component. In the subgraph of the other ones with all incidences to Z retained, every residual component vertex has full degree. Since one component was omitted the graph is 2-degenerate, so one can peel a Z vertex and at most two residual components touching it. Those not yet removed retain full stars and the count follows. The edges internal to Z number at most \(3|Z|\), since deleting one site first leaves a 2-degenerate graph. The incidence forest thus has at most \(h+2|Z|+1\) edges and (2) follows. If Z is empty the degree sum at issue is zero.

In particular if H consists of z initially named sites covering all deficiencies and every site of ambient degree at least D, then
\[
                        (D-9)h\le8m+Dz+1.                     \tag{3}
\]
There is no order-to-perimeter factor. We may take \(D/\lambda\to\infty\) to get \(h=o(m/\lambda)\) when \(m\to\infty,\ \lambda=o(m)\) and \(z=o(m/\lambda)\). This estimate only concerns the optimizer at **that same H**.

## 2. Recovery of the penalty after deleting old trails

Suppose we add a family of edge-disjoint paths of positive length whose ends are in \(A\cup H\), internally private off \(A\cup H\), using no F edges. Also delete any subset of F edges so that parity holds everywhere. Require that non-H starts and ends are distinct, and all added paths are directed to have at least one endpoint in H. Then the penalty does not increase. Indeed every touched non-H endpoint loses at least one incidence by parity. Every new internal vertex has degree two.

An H-free component after the change uses no added edge, since every new path is present in full and reaches H. If it was not an unchanged old component, some vertex in it has lost an incident edge. This vertex was not a new path endpoint since it lies in an H-free component. It therefore lost at least two incidences while retaining degree at least two. It pays a decrease of at least one in \(e_H\). Different such components have different paying sites. This proves the assertion even for a removal cutting many old components into pieces.

More generally we may use an additional set J of j labels, disjoint from H but possibly on A. Require that every added path has an end among \(H\cup J\), and impose the distinct-end restriction outside these labels. If \(r_J\) counts the total number of added endpoint incidences in J, a direct application with \(H\cup J\) in place of H gives an increase of at most \(j+r_J/2\) in the original penalty. New H-free components containing a J site cost at most j and increases in the excess at J cost at most \(r_J/2\). In particular with just one projected circuit visiting J sites as distinct vertices the increase is at most \(2j\). One cannot promote J without accounting for this cost.

## 3. Arms to H at every price

Consider paths from distinct sites of \(A-H\) to H, no F edges, with open interiors disjoint from one another and from \(A\cup H\). For any integer \(R\ge1\), the number of arms with price at least R satisfies
\[
                       \#\le m/(2R-1)+m/\lambda+2h .            \tag{4}
\]
Indeed split Euler tours of the old components into consecutive trail bins of at most \(2R-1\) edges as in [even-girth payment](even_girth_payment.md#2-all-labels-at-once-with-no-ordering-test-at-a-hub). Assign one occurrence at each start, and use H vertices as a separate set of label nodes. A simple circuit including a parallel pair of this bipartite graph gives a test adding its arms and removing at most \(2R-1\) old edges per visited trail, namely the turn between the two starts. Parity holds, overlapping old vertices are harmless and §2 excludes a penalty increase. Thus there is no such circuit. The forest count and (1) give (4).

For example, if \(m\to\infty,\ \lambda\to\infty,\ h=o(m)\), any such family of unbounded minimum price has \(o(m)\) arms, without a rate assumption between the price and the penalty. The same proof for a single arm to H removes an old path from its start to that same end when available. Two arms to a common H end pay their combined price by the old distance between the two starts. For an individual ear off all the old sites joining two sites of \(A-H\), replacing a shortest old path by that ear cannot increase the penalty either. The new path reconnects the original endpoints. Any new component away from that path costs a reduced excess at an internal site of the removed path. Thus (1) of the even-girth note holds for this objective too.

## 4. Choosing a small budget for additional labels

Apply the preceding arguments to an optimizer chosen **jointly**. Given an initially free set \(H_0\) and a fee \(\beta>0\), maximize
\[
                        W_H(F)-\beta|H-H_0|
\]
over \(H\supseteq H_0\) and F. For that H the within-H tests above still hold. More importantly, in §2 an added set J of j label sites may be promoted to free for fee at most \(\beta j\). Doing this before the change cannot decrease the uncharged score \(W_H(F)\), since it only forgives excesses and component charges. Thus one pays \(\beta j\) **once in total**, including arbitrary repeated visits on the comparison itself.

In a growing application let G be 2-connected dyadic-free of order n at most N, with \(z=o(n)\) deficient sites including all bivalents. Put them in \(H_0\). There are choices with \(\lambda\to\infty,\ \beta\to\infty\) and
\[
                          \beta h=o(m),\qquad m\to\infty .       \tag{5}
\]
Here are the scale details. At any fixed integer \(\lambda\ge2\), take a maximal packing of disjoint cycles of length at least \(2\lambda\). By [the order consequence of polynomial cuts](polynomial_cut.md#6-from-priced-components-to-arbitrary-path-families), for some absolute C the union of size u satisfies \(n\le 2^{C\lambda}(u+z+1)\). Indeed add that union to the initial deficient sites, padding by a site if needed. Its own even score is at least \(u/2\). Thus the optimal value \(V(\beta)\), for **every** fee, is at least \(n2^{-C'\lambda}\) if \(z+1\le n2^{-2C\lambda}\), increasing the constants and taking \(\lambda\) large. The upper bound is \(3n\) by the edge count.

Use the fees \(2^i,\ 1\le i\le \lambda^2+1\). Multiplying consecutive ratios \(V(2^{i-1})/V(2^i)\) shows some i with \(i\ge\lambda\) has ratio \(1+O(1/\lambda)\). For an optimizer at \(\beta=2^i\), the earlier fee would improve its score by \(\beta |H-H_0|/2\). Therefore \(\beta |H-H_0|=O(V(\beta)/\lambda)\). Choose \(\lambda\) tending to infinity so slowly that \(2^{\lambda^2+1}(z+1)=o(n2^{-2C'\lambda})\). This proves (5) since \(V(\beta)\le m\). The proof requires neither \(m=O(V(\beta))\) nor a bound on the slope of each individual optimal solution as the fee changes.

In particular take any \(O(h)\) more labels, including old occupied sites, then test arbitrary arms from outside those labels. At minimum price \(R\ge 2\), using bins of R edges, every even arm subset of j edges would gain at least \(jR/2\) before the *single* promotion cost. The projection therefore has at most \(2\beta|J|/R\) edges in any even subset, so at most \(4\beta|J|/R\) nonbridges. The bridge count is still bounded by the order of the projection. This gives \(o(m)\) arms when \(R\to\infty\), if (5) holds.

## 5. Short sectors and the remaining interface

A short sector here is a trail of F between two H sites, possibly the same, whose internal sites are distinct, outside H and bivalent in F, of length at most r, \(r\ge2\). Use all such trails up to reversal. Their interiors are disjoint. Let T consist of their internal sites, and put \(B=A-(H\cup T)\). No bound on the lengths of other trails is assumed. The next statements separate B because old B sites are **not** freely reusable terminals.

In \(G-(H\cup B)\), a family of disjoint paths of length greater than \(2r\) between different T sites and internally missing T has size at most \(2rh\). Indeed a path between two sites of one sector can replace the segment between them, which would improve the score. Otherwise thin to distinct endpoint sectors, losing a factor at most \(2r\), since each has at most r internal sites. At each end remove the sector tail up to one H end and keep the other tail. Every chosen start is still connected to H by that other tail. Project the changes to edges between the two removed H ends. On a circuit of this projection, including a loop, perform all those changes. They preserve degrees modulo two and preserve the off-H degree at each used tip. No detached component is created by removing tails. The gain is positive, impossible. Thus the thinned projection is a forest.

By the [long A-path hitting bound](long_ab.md#checking-the-core-proof), deleting at most \(8r(2r+1)h\) vertices Q there kills all such paths. This use allows deletion of T sites. Let p be the maximum number of vertex-disjoint paths from T to B in \(G-H\). A separator J of p sites blocks those paths. In what follows we assume G is 2-connected, all its deficiencies are included in H, and use the joint optimizer with fee \(\beta\).

Set \(C=H\cup Q\cup J\), \(c'=|C|\), and take the return core D on \(T-C\) in \(G-C\). It misses B. Every site of D is within distance \(2r\) of T by an original surviving return after the Q deletion. A component outside D incident with D attaches at a single site, as in [the return-core argument](long_ab.md#checking-the-core-proof).

Mark the sites outside D and C at original distance greater than \(5r\) from H. Consider any packing of disjoint paths in \(G-C\) from \(T-C\) to these marks. Trim at the last T site. Each path has one final joint in D before entering a singly attached component U containing its mark. The U's are distinct. As in [the two-fan argument](even_girth_payment.md#4-a-finite-cut-for-remote-sites), use the path up to that joint and then a route through the mark to a site of C, missing C internally. There are two outside sites for the fan when \(|T-C|\ge2\), the only nontrivial case. Every resulting path has price greater than \(4r\), since the starting site was within r of H. Its open interior misses A. Indeed until the last step it misses B by J, and it was trimmed at its last T site. Each path uses no old F edge except possibly its last edge. This exception cannot occur, because the penultimate site is outside A.

Thin to different starting sectors, costing at most r. Remove the initial tail to H on the original side of each chosen tip, leaving its other direction. Promote \(C-H\) to labels for this test. The projected edges run from the removed H ends to C. Every even subset gives an admissible change. The off-C penalty cannot increase, by retaining the opposite tails. This holds even if a new end in C belongs internally to one of the removed tails. The removed incidences there have even parity and only promoted sites may receive the additional incidences. The gain per path before promotion exceeds \(3r\). Hence the thinned graph has at most \(2\beta c'/(3r)\) nonbridges, by binary averaging. The original packing size is at most \(rc'+2\beta c'/3\).

Add a separator of at most that many sites for the marked paths. The union of the remaining components meeting T is within original distance \(5r\) of H. Its exterior neighbors belong to the final cut. Apply [bounded radius](radius_N.md) after adjoining that cut. A shortest route toward H can be stopped at its first contact with the cut. This gives, for fixed r and an absolute-in-G constant \(C_r\),
\[
                        |T|\le C_r(1+\beta)(h+p).              \tag{6}
\]
In particular, under (5), if \(|T|\ge\epsilon m\), there must be \(\Omega_{r,\epsilon}(m/\beta)\) disjoint links to B. This is an interface with the **other** occupied sites, rather than a count against the ambient vertex set.

## 6. A quantitative upper tail for these links

If \(s\ge4r\), then in any linkage from T to B in \(G-H\), after stopping at first B and starting at last T before then, the number of links of length at least s is
\[
                        O\big(r(h+m/s+m/\lambda)\big).         \tag{7}
\]
All lengths below are at these trimmed ends. Thin to distinct T sectors as before. The opposite endpoints are distinct B sites. Set aside those at non-H sites of F degree at least four, at cost at most \(e_H\). Split F into elementary trails by stopping at every H site and every vertex of degree at least four. Separate all-degree-two cycles avoiding H are also allowed. Suppress no real vertex in a physical comparison.

Use bins of at most \(b=\lfloor s/2\rfloor\) edges along trails of length at least b, with at most \(2m/b\) bins. For a shorter trail having a non-H branch end use the whole trail as a bin. There are at most \(4e_H\) of these by summing degrees of those ends. Short separate cycles use one bin each, at cost at most \(c_H\). On each shorter H,H sector pair consecutive B hits and, if there is one left over, arrange that it is the first and join it to the first H end. These turns are disjoint on edges. None lies on a used short T sector.

To specify the resulting auxiliary graph precisely, remove a T tail to H for each intended use. For a binned opposite endpoint draw an edge from that removed H end to the appropriate bin. For an unpaired hit on a short H,H sector draw an edge from its T-tail end to the H end chosen on the receiving sector. For two paired hits there draw a single edge between the H ends of the two removed T tails. Distinguish every actual H site but use it just once in the auxiliary vertex list. Any simple circuit, including a loop or parallel pair, is impossible. Add the corresponding links, remove their T tails, and remove all the indicated turns at their other ends. At a used bin turn only between the two hits of this circuit. At most r edges per link are lost in the T tails and at most b per link at the receiving ends. This is less than the added length. Every new link stays connected to H by the opposite T tail, so it touches no new H-free component. At each non-H endpoint the old loss balances the new incidence. Any detached H-free component is paid by a lost excess at a surviving internal deletion site, just as in §2. Consequently this would strictly improve the optimization. The forest count and the fact that one auxiliary edge represents at most two links give (7).

## 7. A further choice at a fixed penalty

If \(\lambda\) is held fixed, we can strengthen (6) along a growing graph sequence with \(z=o(n)\) to
\[
              p=o(m)\quad\Longrightarrow\quad |T|=o(m)
                        \qquad\text{for each fixed r}.         \tag{8}
\]
The choice of optimizers is part of the statement. Take \(H_0\) just the z deficient sites. Pass to a subsequence on which \(V(j)/n\) converges for each positive integer fee j. The limits decrease to some \(\rho>0\) by the packing lower bound at fixed \(\lambda\). Choose integer fees \(\beta_i\to\infty\) sufficiently slowly that \(V(\beta_i)/n\to\rho\), and \(\beta_i z=o(n)\). In fact
\[
          V(\beta_i')/n\longrightarrow\rho
          \quad\text{whenever}\quad
               1\le\beta_i'\le\beta_i,\quad\beta_i'\to\infty
\]
by comparison with every fixed fee. Testing the optimizer at half-fee thus gives (5).

In any later comparison needing an additional \(j=o(m)\) sites, reduce the fee to \(\beta_i'\) tending to infinity sufficiently slowly so that \(\beta_i' j=o(n)\). The score difference is \(o(n)=o(m)\), so a gain greater than \(o(m)\) before the promotion fee is still excluded. Thus in §5 when \(p=o(m)\), promoting \(C-H\) costs only \(o(m)\), and the even subsets used there have size \(o(m)\). Their bridges cost \(O(c')=o(m)\) and the same radius proof gives (8).

The order of quantifiers matters. This argument for promoting **every** \(o(m)\) set uses a positive lower bound on \(V(\beta_i)/n\) at fixed \(\lambda\). It does not give (8) with \(\lambda\) growing. Formula (6) already works for growing \(\lambda\), subject to the explicit fee. Also when p is large the links in (7) are allowed to be short. An edge from a short sector to a long sector is not thereby a forbidden switch.

## 8. Bounded contacts on long sectors prevent long outside returns there

Here is an additional consequence when short sectors do interact with the other occupied sites. Use any sequence of the within-H optimizers with \(m\to\infty,\ h=o(m),\ \lambda\to\infty\). No fee assumption is needed. Fix r and use the short H,H sectors T of §5. A rail is an elementary trail as in §6 with length at least \(l\to\infty\), taking a linear listing for its internal bivalent sites. On an all-bivalent cycle use any linear listing with a cut at one site. Take disjoint connectors of bounded length from T to different internal sites M of rails, using different T sectors. Require the open interiors to miss \(A\cup H\).

**Claim.** For every fixed b the number of disjoint outside paths of diverging minimum length between two different sites of A with one end within b steps of M along its own rail is \(o(m)\). Their interiors must avoid \(A\cup H\). No disjointness from the connectors is assumed.

Suppose at least \(\epsilon m\) such ears are given, with lengths at least \(p\to\infty\). Call the indicated tip x and the other y. Discard those with y in H or at a non-H site with degree at least four in F, losing \(o(m)\). Each connector meets at most a bounded number of the ears by its length and their disjointness. Discard ears meeting more than a sufficiently large fixed number J of connectors, costing at most \(\epsilon m/8\) by incidence counting. Also forbid the one connector, if any, using the short sector containing the ear's own y.

**Triples of reserves.** We can retain \(\Omega(m)\) ears for each of which there are three allowed connectors with rail tips \(u<x<v<w\) within a fixed distance B of x. Indeed assign each x to a nearest site of M on the same rail. At most \(2b+1\) distinct x choose one site. Except for \(O_{J,b}(m/D+\#\text{rails})\) assignments, each assigned site has at least \(J+2b+6\) predecessors and successors in M within distance D. To see this sum the gaps to the indicated earlier or later rank along each rail. Every step is counted only a bounded number of times. Take D sufficiently large and \(B=D+b\), allowing for the short interval within b of the assigned site. Removing the forbidden connectors still permits the required triple.

Thin at constant cost to disjoint closed windows \([u,w]\). The chosen connector triples are then disjoint. A triple can meet only a bounded number of other ears, and only a bounded number of their y sites can be on its three bounded T sectors. The directed conflict graph therefore has bounded outdegree. A constant fraction survives free of these conflicts by deleting minimum-degree sites in the underlying graph and coloring in reverse. The ear's own y is not in its window by the individual distance bound (1) of the even-girth note as transferred in §3.

For each intended use delete the two intervals of old edges from u to x and v to w. Insert all three connectors, cutting one old tail to H at each of their T sites. The opposite short tails remain and reach H. Insert the long ear at x. Its x site still reaches v along the untouched part of the rail and thus also reaches H. All of u,x,v,w and the three T tips have balanced degree changes. Only y and three H sites remain to be balanced, counting parity. The total length spent so far is at most \(2B+3r\).

**Other end.** Choose an integer \(g\to\infty\) so slowly that
\[
              g=o(l),\quad g=o(p),\quad g(1+h+e_H+c_H)=o(m).
\]
The y tips on elementary trails of length below g with a non-H branch end, or on short separate cycles, number \(o(m)\) by (1). There are two remaining possibilities, at least one with \(\Omega(m)\) ears.

1. For y tips on H,H sectors shorter than g, keep at most one per sector at a factor g. There remain \(\Omega(m/g)\gg h\) records. At y cut one tail to H and retain the other. This costs less than g. Its sector was disjoint from all reserve sectors by the conflict test, and it is not a rail. The only parity requirements left are at H.
2. Otherwise split the long elementary trails (and separate cycles) into bins of at most g edges, of total number \(O(m/g)\). Use an independent uniformly shifted grid on each linear listing, with partial end bins. Retain only windows entirely within a bin, losing an expected \(O(B/g)\) fraction. The y tip is in a different bin, by the individual distance bound. Color bins red and blue independently and keep a red window with a blue y. Thus \(\Omega(m)\) records remain. For any subset with even count at each blue bin, delete the alternating gaps between successive y tips there in the linear bin order. This costs at most g per tip. These changes miss all the retained windows and the short sectors, with a possible shared bin endpoint harmless since only edges are deleted there. The bins on a cycle can be formed by cutting it open for the listing and using the same real site at the two ends, assigning a tip to only one occurrence.

In each case each record imposes one binary column, indexed by H and, in case 2, also the blue bins. There are more columns than rows. A nonempty selection sums to zero over the binary field, so perform the indicated changes simultaneously. Every added path is connected in the result to H by a preserved tail, and all non-H endpoints have balanced degree. Any new H-free component is paid at a surviving internal deletion site by the argument of §2. The unchanged price for repeated H visits is essential. As \(p>2B+3r+g\) eventually, this strictly improves the optimization, proving the claim.

The claim rules out many long outside returns near a dense bounded supply of links to short sectors. It does not say that such links must be dense, that an arbitrary path from a reserve can be used alongside the ear, or that the rest of the long rails are close to the usable contacts.

## Controls and an elementary obstruction

For fixed H alone short sectors really can dominate. Use two sites as H and an even number of internally disjoint three-edge paths between them, with no other edges. Every cycle has length six. Taking all edges is even and has zero penalty, hence is optimal. Every occupied interior site is on a short sector. This synthetic host has many deficient interior sites. It does not satisfy the sparse-deficiency application.

[Finite checks](check_even_payment.py) and [receipt](check_even_payment.txt) test penalty recovery and the hard-girth estimates on small graphs. They include arbitrary graphs for assertions that do not require dyadic avoidance. The comparisons and asymptotic implications remain written arguments.
