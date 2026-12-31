# Three steps from an independent collection of high vertices

31 December 2026 UTC. The [two-step argument](served_radius_two.md) iterates one layer farther at bivalent marks, with a definite bound even at unbounded maximum degree. We separate a projection-free result at one actual center from a simultaneous bound with many centers. A site of degree above three will be called high in §§4–5. The adjective is not used for the sites of degree three.

## 1. Marked result

Let F be a finite simple graph with no square or octagon. Suppose every mark has degree at most two, and that no simple path of length two or six joins different marks. Keep S for the unmarked sites of degree at least three having a marked neighbor, and U for the remaining unmarked sites. Let b count marks of degree below two. Put
\[
          D=\{u\in U:\ d_F(u)<3\text{ or }N_F(u)\cap S=\varnothing\}.
\]
Then
\[
                  |U|\le66|D|,\qquad |F|\le1188|D|+4b .             \tag{1}
\]
The second conclusion follows directly from the first by [the general marked bound](served_radius_two.md#1-the-marked-statement).

Consequently a simple dyadic-free graph G of minimum degree at least three cannot have a vertex x of eccentricity at most three all of whose neighbors are cubic. Mark the old neighbors in \(F=G-x\). Marks are bivalent, and a two- or six-edge path between them would give a square or octagon in G. All unmarked sites remain full. Every unmarked site of U would have a neighbor in S, giving \(D=\varnothing\). More quantitatively, if f sites in G are at distance greater than three from x, then
\[
                           |G|\le1+363 f .                         \tag{2}
\]
Indeed D consists just of such sites, and [the bivalent-mark count](served_bivalent_count.md#1-result) gives \(|F|\le(11/2)|U|\).

## 2. The unserved vertices

Let \(k(u)=|N_F(u)\cap S|\) for \(u\in U\). Call u single when \(k(u)=1\), rich when \(k(u)\ge2\). The sites outside D in U have degree at least three, have no marked neighbor, and are single or rich.

If \(u,v,w\) is a path in U with positive k at both ends, then **both ends are single**. In fact the S neighbors of u and w are disjoint by the square through v. Each choice at u and at w gives a bare path of length four, so the two chosen sites have the same mark. No site of U has two S neighbors with the same mark because of the square. This proves the assertion. It also proves that v has at most two U neighbors with positive k: three would require three different S sites with the same mark. Further, v has at most one rich neighbor in U.

There are at most \(6|D|\) single sites outside D. To see this, their induced graph has maximum degree two. There is no triangle in it, since the three assigned S neighbors would be distinct and have one mark. There is also no simple path \(u_0,\ldots,u_6\) on seven such sites. Writing \(s_i\) for the single S neighbor, \(s_0,s_2,s_4\) all have the same mark and consecutive entries of this triple are different. Thus \(s_0=s_4\), and similarly \(s_2=s_6\). The two different S sites give the octagon
\[
                        s_0,u_0,u_1,u_2,s_2,u_6,u_5,u_4,s_0 .
\]
A cycle on five or six sites is impossible: equality at cyclic distance four makes two of the S assignments at distance two coincide. Together with the square exclusion this leaves paths with at most six sites.

Each endpoint of such a path and each isolated single site has a neighbor in D. Otherwise it has at least two neighbors in U off D. They have positive k, so both must be single sites by the path rule. Thus the path components use at least one edge to D per three vertices, counting both ends at a nonsingleton path. Each site of D can pay at most two such edges, giving the claim.

## 3. Rich sites and the last forest

Write I for the isolated sites of \(F[S]\). At a site u in U with \(k(u)\ge3\) there is an S neighbor i in I, by [the two-contact assertion](served_radius_two.md#3-paying-for-leaves-and-triangles). Site i has at least two U neighbors. Any second U neighbor w must be single: an additional S neighbor at w together with the two choices at u different from i forces equality of the two marks at u. Here the additional S site cannot be either of these two by the square \(u,i,w,\cdot\). Hence the number of sites of k at least three is bounded by the number of single sites, at most \(7|D|\). Distinct such sites u require different i, and their chosen single sites w cannot be shared either.

Discard temporarily from the U count

* D and the single sites outside D,
* all remaining sites of k at least three,
* sites of k two still present that have no rich U neighbor in the original count.

The last item costs at most \(8|D|\), since each such site must see a U site with k zero or one and each of the latter sees at most one rich U site. Denote the whole discarded set by E. Thus \(|E|\le22|D|\).

Every remaining u has two S neighbors, both in I. For the proof take a rich U neighbor v. If an S neighbor a of u is not shared with v, any S neighbor w of a would form the path \(w,a,u,v,c\) for **every** S neighbor c of v. The equality \(w=c\) is already impossible by the square. The paths would force all those c to have the same mark, impossible. If a is shared, take other S neighbors b at u and c at v. They are distinct by the square. An S neighbor w of a would force w, b and c to have the same mark by using \(w,a,u,v,c\) and \(w,a,v,u,b\). Again the sites are distinct by the square, and a mark has degree at most two.

Use the bipartite incidence forest between S and U from [the previous proof](served_radius_two.md#2-short-chains-among-the-served-sites). Restrict first to I and \(U-E\). Every remaining U site has degree two in this forest. Suppress those degree-two sites, leaving a forest on I. There is no path of three edges, since it would expand to a six-edge path alternating between the parts and the two separated two-steps would give the earlier octagon. A star with three edges would give three different leaves in I with the same mark, by bare four-edge paths. Thus each component accounts for at most two sites of \(U-E\).

Each such component also sees E by at least two different edges of the unsuppressed incidence forest. Indeed its leaves lie in I and have at least two U neighbors originally. An isolated I site also needs two such edges. Upon contracting the components in the original forest this allows at most \(|E|\) components. We obtain \(|U|\le3|E|\), proving (1).

## 4. A finite bound around many high sites

Take a finite simple dyadic-free graph G on n sites with d sites below degree three, and suppose every site of degree above three has only neighbors of degree at most three. For a set Y of y sites of degree above three let f count the sites at distance greater than three from Y, with infinity allowed. As in [the simultaneous projection](served_radius_two.md#4-an-arbitrary-radius-two-boundary), let A be a hereditary edge-to-order bound for the power projections at 2, 4 and 8, for instance an absolute bound by the cited theorem, or two at either true minimum order. Put
\[
    C=5000,\quad r=10000,\quad
    L=(1+4A)(1+11A)+300000A,\quad B=1+44A .
\]
Then
\[
                n\le 2C(d+f)+(2C(1+A)+2L)B^r y .               \tag{3}
\]
These are coarse explicit numbers once A is given. No order-minimality assumption enters except when choosing the particular A by minimum order.

Repeat the hitting operation of the radius-two note. At each step \(Y_i\) contains only high sites. Let \(T_i\) be the union of open interiors of a maximal family at each of lengths two, four and eight between distinct \(Y_i\) labels, disjoint off the whole label set within each price. We have \(|T_i|\le11A|Y_i|\), and \(T_i\) misses \(Y_i\). Keep \(F_i=G-(Y_i\cup T_i)\), marking exactly the remaining sites originally adjacent to \(Y_i\). The marks have degree at most two inside \(F_i\) by the degree hypothesis. The same maximality test as before excludes the two marked path lengths.

This time enlarge \(Y_i\) by a set \(Q_i\) consisting of all high sites in \(T_i\) and all further high neighbors of the sites of \(T_i\) of degree at most three, omitting any sites already in \(Y_i\). Thus \(|Q_i|\le4|T_i|\) and \(Y_{i+1}=Y_i\cup Q_i\) has size at most \(B|Y_i|\). The sets \(T_i\) may overlap. The sets \(Q_i\) are disjoint.

Here is the full cost of lost incidences in (1). Write \(q_i=|N_G(Q_i)|\), where a neighborhood counts every site seeing the indicated set. At most
\[
                          d+A(|Y_i|+|T_i|)
\]
marks have degree below two, since every such originally full site must have two or more neighbors among the deleted sites. The unmarked sites of degree below three in \(F_i\) form a set Z of size at most \(d+q_i+3|T_i|\), charging all neighbors of \(T_i\). Their closed neighborhood in \(F_i\) has at most \(3|Z|\) sites.

Outside that closed neighborhood and the f far sites, consider an unmarked site in D and an original shortest path of length at most three from \(Y_i\) to it. A length-one path would give a mark. If all internal sites survived, a length-two path would give a marked neighbor, and a length-three path would give either a marked neighbor or a full unmarked neighbor seeing a mark. Both possibilities contradict membership in D off Z. Thus a lost internal site was in \(T_i\). A lost last internal site puts this endpoint among the neighbors of \(T_i\). The only further possibility is a lost first internal site on a length-three path. It has degree at most three by adjacency to \(Y_i\). Its next site either has degree at most three, costing at most \(9|T_i|\) endpoints altogether, or is high and outside \(Y_i\), hence belongs to \(Q_i\). Combining those cases uses at most \(q_i+12|T_i|\) endpoints beyond \(f+3|Z|\). In all,
\[
                             |D|\le f+3d+4q_i+21|T_i| .
\]
Together with the count of low marks and the size of the removed set, (1) now gives \(n\le C(d+f+q_i)+L|Y_i|\).

The union of the \(Q_i\) lies in \(Y_r\). At most \(A|Y_r|\) sites off \(Y_r\) have two different neighbors in that set. Thus
\[
                 \sum_{i<r} q_i\le n+r(1+A)|Y_r|.
\]
Summing the bound, dividing by r and absorbing \(Cn/r\) proves (3). No inference of bounded degree from a small boundary set is used.

## 5. Arbitrary boundary sites in the same degree regime

If the initial boundary \(Y'\) is arbitrary, collect as Y all high sites that can be the first high site on a path from \(Y'\) by step two, counting step zero. At most \(10|Y'|\) high sites are collected, since before the first such site the degrees are at most three. An original path of length through three either reaches such a site or has no high site prior to its endpoint. The latter paths cover at most \(22|Y'|\) endpoints by the same branching count. Thus (3) applies with \(y\le10|Y'|\) and f at most the original far count plus \(22|Y'|\).

The degree hypothesis holds at the two order minima when minimizing edge count second. The statement here does not authorize arbitrary edge deletions preserving the original distances.

## 6. Finite control

The [shared checks](check_served.py) test the structural counts for marks of degree at most two, including the single paths and the residual sites selected by the rich-neighbor test. The [receipt](check_served.txt) records 138,200 cases in that class, of which only a few exercise a nonempty last forest. These are controls on finite cases, separate from the written proof and the use of the density bound.
