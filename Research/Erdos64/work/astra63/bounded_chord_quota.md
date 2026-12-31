# A linear packing of bounded chorded cycles in subcubic graphs

31 December 2026 UTC. Written proof. This removes **all dependence on order** in the length cutoff in the subcubic case of [short chorded cycles](short_chorded.md), under the extra condition of dyadic avoidance. It uses the bare case of [the short-cycle quota](short_quotient_packing.md) and the [priority theorem](priority_quotient.md). The constants below admit explicit finite recursions. They are extremely large.

## 1. Result and constants

Let G be finite, simple, subcubic and without a simple cycle of dyadic length at least four. Put \(n=|G|\) and let d count vertices of degree below three. There exist absolute constants \(A,C\) with this property. If Z meets every chorded cycle of length at most A, then
\[
                            n\le C(d+|Z|).
\]
A chord is a physical edge between two nonconsecutive vertices. Only cycle edges count toward the length. In particular any maximal packing by vertices of these chorded cycles in a cubic avoiding graph has size at least \(n/(AC)\). No assumption of order-minimality, bridge exclusion or a 2-connected ambient graph is made.

It suffices to find absolute constants \(A,\tau>0\) for which a nonempty G with \(d\le\tau n\) has one such cycle. Apply this to \(G-Z\), since removing Z creates at most \(3|Z|\) new vertices of degree below three. We specify constants in their order of dependence. Let \(g=2^{120}\), and suppose at first \(d\le n/60\). The bare quota gives a disjoint family of cycles of lengths at most g covering at least \(n/22\) sites, by total deficit at most \(3d\). Thus there are at least
\[
                               \lambda_0 n,\qquad \lambda_0=1/(22g)
\]
such cycles.

Take L large compared to g, to be fixed only at the end. Assume no chorded cycle of length at most \(3L\) exists. Let X consist of exactly the edges of G on some simple cycle of length at most L, and their endpoints. It has minimum degree two, with all starting cycles present. Mark the bivalents of X. These are the potential exterior sockets. They can fail to have their one actual exterior edge only at sites counted by d.

**Every simple cycle of X of length at most L contains a mark.** Otherwise at each of its vertices the third edge is on another cycle of length at most L sharing an incidence with the first cycle, by subcubicity. Thus a proper ear of length at most L starts there. The two-ear argument of [short chorded cycles §3](short_chorded.md#3-a-short-cycle-of-full-copies-gives-a-chord) gives a chorded cycle of length at most \(3L\). In particular X induced on its unmarked vertices has girth greater than L.

Every component of X of order at most L contains at least three marks. Indeed in one of order w with b marks, delete a single edge at each mark to leave a forest by the preceding observation. Hence its cycle rank \(1+(w-b)/2\) is at most b. For \(b\le2\) this gives \(w\le4\), and the only possibilities, \(K_4\) and \(K_4\) minus an edge, contain a chorded square.

## 2. A positive density of pairs with a real change

We obtain \(\lambda_* n\) mutually vertex-disjoint connected subgraphs of X of order at most h, each with two distinct marked sites admitting two paths inside that subgraph differing in length by one or two. Both \(\lambda_*>0\) and h are absolute and can be chosen before L.

Start with the cycles above. At a step we have \(\lambda n\) or more disjoint cycles, each of length at most H, where initially \((\lambda,H)=(\lambda_0,g)\). Also maintain an upper bound j on their numbers of marks, initially g. Choose an integer r with
\[
 r\ge 2H+2\lceil\log_2(48/\lambda)\rceil+4,\qquad
                            L>3r+2H .
\]
For each cycle C of length m fix a mark x, and on C a site y either way at distance \(\lfloor(m-1)/2\rfloor\) from x. The two arcs from x to y differ in length by one or two. If y is marked there is already a successful subgraph, C itself. Otherwise search from y by its third edge in X, to depth r in edges, stopping on first contact with another mark or the original cycle. All intermediate sites are unmarked. In this search there is no repeated unmarked vertex off C, nor any return to y, since one would get an unmarked cycle of length at most \(2r+1\).

* A path meeting a mark outside C first supplies the success by appending it to the two arcs.
* A path returning to C gives an ear with unmarked ends and unmarked interior. Each of the two cycles formed with a C arc has at least one mark by §1. The two sets of marks partition the old marks of C. Thus we can continue with a cycle on at most \(H+r\) sites having at most \(j-1\) marks.
* A search without either outcome gives a complete binary tree after the first step, with \(2^{r-1}\) vertices at distance r. Every one of these paths starts from the chosen y by its third edge.

We count failures of the last kind. At any one vertex w at distance r in such searches reverse all their paths to w. These form a tree of depth r rooted at w since all sites on them are unmarked and \(L>2r\). Their ends y are distinct since the original cycles are disjoint. Put \(D=\lceil(r+H)/2\rceil\). Two reversed paths cannot branch at depth \(b\ge D\). If they did, follow one from y to the branch point and the other to its end \(y'\), and then follow the other cycle to its mark. This walk of length at most \(2(r-b)+H\le r\) starts by the prescribed third edge at y and never returns to y, by disjointness of the cycles and the tree property. Erasing loops retains the first edge. A mark or return to C was therefore accessible within the failed search, a contradiction. It follows that w accounts for at most \(3\cdot 2^{D-1}\) reversed paths. The failures number at most \(3\cdot2^{D-r}n<\lambda n/8\).

At least \(\lambda n/3\) of the old family now give successes or at least \(\lambda n/3\) give smaller-mark cycles. In that subfamily all resulting objects have order at most \(H+r\) and contain, or are within that distance of, their original distinct sites y. In fact the objects both contain y. Greedily retain a disjoint subfamily. Each choice excludes at most \(3\cdot2^{2(H+r)+1}\) candidates by the subcubic ball bound. Thus we may take the next constants \(H'=H+r\), \(\lambda'=\lambda/(10\cdot2^{2(H+r)+2})\). In the continuation case decrease j. The continuation is impossible at \(j=1\), so at most g steps suffice. Taking the worst constants over this fixed recursion proves the assertion. It also specifies all the lower bounds on L used in this section.

## 3. Retain three exterior sockets

Take the disjoint successes of §2. Choose an integer \(u>\max(10h,24/\lambda_*)\), and require \(L>u\). For each success, look out to distance u in X for a third mark different from its two chosen ones. For an unsuccessful search, there is no other success at distance at most \(u-h\), since it would give different marks. Balls of radius \(\lfloor u/3\rfloor\) around the original unsuccessful subgraphs are therefore disjoint. Each contains at least \(\lfloor u/3\rfloor\) vertices. Otherwise its entire component would be within the original search, and such a small component must have at least three marks. Thus fewer than \(\lambda_* n/2\) searches are unsuccessful.

Adjoin a path to a third mark in each of the others. Keep disjoint enlarged objects greedily as above. For instance, with \(h_1=h+u\), at least
\[
               \lambda_1 n,\qquad
               \lambda_1=\lambda_*/(10\cdot 2^{2h_1+2})
\]
can be retained. These will be the **seeds**. Each seed already supports a fixed variable pair and has at least three marked sites.

## 4. Turn them into cells with few low sites

Put
\[
 \alpha=\lambda_1/2,\qquad
 \tau=\min(1/60,\alpha^3/10^6),\qquad
                    M=\lceil10^6/\alpha^3\rceil,\qquad L>4M .
\]
Suppose \(d\le\tau n\). Remove all seed vertices from X temporarily. Partition each connected component of the remainder using a rooted spanning tree. Detach subtrees at a deepest vertex whose current subtree has order at least M, continuing until fewer than M sites remain. Each detached subtree has between M and \(3M+1\) sites by subcubicity. Keep also the final nonempty remainder, which is connected. In total at most \(n/M\) tree edges were cut.

Merge into a seed any residual part adjacent in X to a seed, choosing one if there are several. Do this using only the original adjacencies to seeds, with no further rounds. The enlarged seed is connected, all original choices are retained, and its order is at most
\[
                            B=h_1(1+3(3M+1)).
\]
Keep the other parts as connected cells. A part with no adjacent seed that contains fewer than two marks must be incident with a tree cut. Otherwise it is a whole small component of X with fewer than two marks, impossible. At most \(2n/M\) such parts occur. Take each vertex outside X as a singleton cell.

Use as intercell seams **only the edges outside X**. Every marked site in X that was originally cubic has one such edge. These seams cannot be internal to a cell or parallel between two cells if \(L>2B\), since the cells are connected by X edges and G is simple. A loop would close inside a cell, and a pair of parallel seams would close using the internal paths at both cells, possibly trivial on one side. Such a cycle would certify membership in X of the very seams used. The same argument lifts a simple quotient cycle with k edges to an actual cycle of length at most \(Bk\). Every edge between cells that belongs to X was omitted from the quotient on purpose.

Write Q for this simple quotient, with \(n'\le n\) cells. At least \(\lambda_1 n-d\ge\alpha n\) seeds avoid the d low vertices of G altogether. Each has three surviving seams with different contacts, including both contacts of its switch in §2. Thus Q has at least \(\alpha n'\) good vertices of degree at least three, and \(n'\ge\alpha n\). The number of cells of degree below two is at most
\[
                    d+2n/M\le \alpha^2 n'/10000 .
\]
Here a singleton outside X has all its old edges. Any part without a low original vertex has all its marks restored by real seams.

Finally impose \(L>B G_0\), with the explicit threshold from [priority §6](priority_quotient.md#6-an-explicit-alternative-at-bounded-degree), taking \(\Delta=3B\) since each cell has at most B physical vertices of degree at most three. This choice and all the previous requirements concern absolute constants fixed independently of n. Take the least integer meeting each lower bound as it arises, using the last of the g iterations in §2 for \(h,\lambda_*\) and imposing all the requirements on L at the end. The quotient now has girth larger than that theorem's threshold. Its lifted dyadic cycle is impossible in G. This proves the claim with \(A=3L\), and one may take \(C=1+3/\tau\).

The proof uses only a subgraph of G when assembling the final quotient. In particular the search for a third mark licenses no simultaneous use of a third route through a seed. The only variable choices retained there are the two x-to-mark passages of §2. A simple quotient cycle uses at most one of them.
