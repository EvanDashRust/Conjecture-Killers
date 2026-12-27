# A strict detour margin in a cubic four-edge shore

**Theorem.** Let K be a finite simple graph with exactly four vertices of degree two, called ports, and all other vertices of degree three. For a set S of sites let
\[
             c(S)=3|S|-2|E(K[S])|.
\]
Assume \(c(S)\ge4\) whenever \(|S|\ge2\), and that K has no cycle of length 4, 8 or 16. For **every prescribed pair** s,t of ports, let d and B be the least and greatest lengths of simple s,t paths. Then
\[
 B\ \ge\ \max\{13,\ 2d+2,\ 9d/4,\ (33d-33)/13\}.
 \tag{1}
\]
In particular \(B+1\ge(19/9)(d+1)\), including a unit connecting edge. The other two ports may be used internally.

This is a written argument with a small computer-assisted path calculation. It does not use a comparison minimum, a size hypothesis or a graph-order census. The cut hypothesis is automatic on a cyclic four-edge shore in a cyclically four-edge-connected cubic graph. It also holds for the eligible four-shores in [Vivian's Pass 250, §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/23b66f38ba98925a542cf486609db957cef715ff/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-250.md), since a nonsingleton set of cut at most three there would contain an excluded lower shore. Applications to [chains and coverings](bounded_four_assembly.md) use separate results about simultaneous passages and small price differences.

## Basic cut facts

Any induced set S with \(c(S)=4\) and \(|S|>2\) gives another graph of this same degree and cut type. It is connected since every component costs at least three. A leaf could be removed to leave a set of size at least two and cost three. Thus all degrees are at least two and there are four different ports. A bridge would split it into two parts with combined cost six, each of order at least two. This is impossible. A bridgeless subcubic connected graph with minimum degree two has no cut vertex since every off-component would need two incident edges there. In particular K is 2-connected. Triangles have cost three, so the girth is at least five.

Every site in a 2-connected graph is on a simple path between any prescribed pair of different sites, by a fan from that site to the pair. We also use that for such a pair in a graph of girth at least five some path has length at least three, by the two arcs of a cycle through the pair.

## Short-path calculation

Here we prove \(B\ge13\). Suppose otherwise and choose a counterexample with the fewest sites. Take a longest s,t path P with sites numbered \(0,\ldots,B\). Its length is at least two. Besides s,t there are just two further bivalents, called spares. A connection off P is either a chord or a component F off P with all its edges to P. Every site of P has exactly one incidence to supply except the internal spares on P, which have none. The feet of different connections are therefore disjoint.

An ear between positions i and j in one connection has length h satisfying
\[
       h\le j-i,\qquad h+j-i\ge5,\qquad h+j-i\notin\{8,16\}
       \quad (i<j).
       \tag{2}
\]
The first inequality is by maximality and the others use the cycle with the path interval. An off-path component has at least two different feet by 2-connectivity. Every two of its feet have an ear of length at least two. By (2) they are separated by at least three positions, so there are at most five feet.

### What a component can contain

Suppose F contains a cycle. In F delete all bridges and take any nonsingleton remaining component C. It is induced and 2-connected, since all its edges belong to cycles and the maximum degree is three. Each foot on P determines an entrance site in C. Follow its incidence into F, and if necessary the unique approach branch in the tree of components obtained by deleting the bridges. The last edge to C determines the entrance. Each bridge leaving C leads to at least one foot, since otherwise it would be a bridge of K. Different incident edges arriving from outside C have different ends there, since C has minimum degree two.

Write a for the number of different entrances and k for the number of spares in C. Then \(c(C)=a+k\), with \(k\le2\), so \(a\ge2\). Paths to different entrances can be taken disjointly off C, since different approach branches are disjoint and direct contacts use no such branch. Hence **every** simple path between different entrances in C extends to a P-ear, with at least two additional edges. If \(c(C)=4\) this gives a smaller counterexample using two entrance ports of C, impossible.

We must therefore have \(a\ge3\). List the feet along P. Each change of entrance between consecutive feet costs a gap of at least five by (2), since two distinct entrances have a path of length at least three in C. Every other gap costs at least three. As \(B\le12\), there are exactly three feet and three entrances. Necessarily \(k=2\). Any branch outside C in F would have just one edge to C, one to P and no spares, contradicting the cut bound even for a singleton. Thus F equals C.

One of the two foot gaps is at most six. The corresponding two bivalent entrances in C have all their path lengths at most four. In a 2-connected graph of girth at least five with five bivalents and other degrees three, this forces a pentagon. Indeed take a longest path between these entrances. Every component outside it has just two feet, again by (2) and the length bound four. The two contacts in the component have all internal path lengths at most two. Their path is unique by girth, allowing a constant path for coincident contacts. Every site of the component belongs to such a path by 2-connectivity, since a branch off the unique path would either reconnect in another place or be separated by one vertex. All sites off the chosen path are therefore bivalent. The cubic vertices lie among at most three internal path sites, and their number is even. With none the graph is a pentagon. With two it is a theta with eight edges, whose arm lengths must be 2, 3, 3 by girth. Every two bivalents in this theta have a path of length at least five. In one arm go around the other length-three arm. In different arms use the unused arm and choose the longer of the two orientations. This proves the claim.

If F is a tree with r feet and k spares, degree summation gives \(|F|=r+k-2\le5\). The only possible trees are a path, a claw or a claw with one arm subdivided once. This completes the local reduction. It allows two feet and two spares, which give an ear of length three.

### Testing just the ear prices

Use the [short-path checker](check_four_shore_margin.py) with Python assertions. Each record stores its set of feet, its spare cost, and for every two feet its possible ear lengths. Try all assignments of the feet to the small trees with the required degrees, the pentagon with three different entrances, and a chord of cost zero in spares. At an internal path site also allow spending one spare without any connection. The program compares the local tree table to a second generation by connected sets of edges on at most five sites. It applies (2), then partitions the path sites by the surviving records with total spare count two.

From any chosen records take one ear each, at most one per connection. Their interiors and tips are disjoint. Write the sorted tips as \(x_1,\ldots,x_{2j}\), let p be the sum of the chosen ear lengths and let \(q=\sum_i(x_{2i}-x_{2i-1})\). Pair consecutive tips along P starting at the first. If that matching with the ear matching gives one circuit, there is a simple cycle of length \(p+q\). Reject lengths 3, 4, 8 and 16. Instead pair consecutive tips starting at the second and include the wrap from last to first. If that union gives one circuit, removing the virtual wrap and extending to the ends gives a simple s,t path of length \(B+p-q\). Reject \(p>q\).

The two-record test uses the same rule, with the formulas checked against the matching traversal. The 871 partitions surviving the one- and two-record tests all fail a many-ear test. For each the program also expands one representative per connection and directly verifies the asserted kind of obstruction. The price tests apply regardless of the choice of representative, since only one ear is used per connection. See [the receipt](check_four_shore_margin.txt). This proves the short-path claim.

## A matched crossing estimate

We use the [four-port chart lemma](chart_ports.md). In a graph with two disjoint left sites and two disjoint right sites, suppose only a whole side can meet every left-right path by a deletion of at most two sites. Then there are two charts, each consisting of three paths of three different left-right types with disjoint interiors, no marked site internal. The two omitted types form a matching.

For each type take the shortest length among paths avoiding the other marks internally. Write \(p\le q\) for the two matching sums of these lengths. Let M be the greater matching sum of **unrestricted** longest lengths, chosen separately. A chart gives a simple route for its omitted type along its three channels, crossing alternately. Adding these two routes gives
\[
                         M\ge2p+q.                     \tag{3}
\]
Indeed, in the sum over the two charts the omitted matching occurs once and the other matching twice. No simultaneous disjointness is claimed between the two charts.

A useful way to verify the separator condition is to put the two surviving sides of a proposed separation on opposite sides of a cut. Components meeting neither side can go anywhere. Assign each removed vertex to its majority side, including its actual neighbors in any fixed left and right parts. For two adjacent removed vertices assign them together to the majority among their remaining incidences. In a subcubic graph this creates at most two crossing edges when all other edges are already on their respective sides. Each side retains any specified surviving vertex.

## Nested cuts

For the prescribed s,t consider cuts of two edges in K with s and t separated and at least two sites on each side. Each side must contain two ports because its cost is the two cut edges plus its port count. The sides containing s are nested. Otherwise the four nonempty corners of two such sets all have edge boundary two in K, by applying submodularity to intersections and unions, and to the two differences. The lower bound two here follows from bridgelessness. Thus each corner contains a port, hence just one. Each corner must be a singleton by the cost bound. This would give a four-site graph, necessarily a square.

If there is no such cut, and \(d\ge3\), take the two neighbor sets of s and t in \(K-\{s,t\}\) as left and right sites. They are disjoint. A separator other than the two whole sides would give the excluded cut by the majority assignment, since each side keeps its terminal and a surviving neighbor. Hence a three-channel route as in (3) gives
\[
                            B\ge 3(d-2)+2=3d-4.
\]
Together with \(B\ge13\), which also handles \(d<3\), this implies (1).

Otherwise arrange the cuts in increasing order of the s-side. The first and last outside layers each have cost four. The inner layers are differences of successive s-sides and contain no original ports. No edge skips such a layer. In fact its cost is four minus twice the number of skipping edges, and even a singleton has cost three. Consequently each inner layer has cost four as well. The two joining edges at each interface are called a seam.

A two-site layer is an edge. At a terminal layer its sites are the two original ports there and each has a seam incidence. At an inner two-site layer each seam must meet both sites, since two incidences at one site would give a cut of size one on moving that site across the seam. Call these layers bare. Two consecutive bare layers would give a square.

### Inner layers

A nonbare inner layer has four distinct boundary sites. Take the two ends of the entering seam against the two of the exiting seam. A separator other than the two whole sides would give an intermediate cut by the majority assignment, keeping the earlier and later parts of K fixed and at least one surviving site of this layer on each side. This contradicts consecutiveness. Apply (3) and set
\[
             \eta=M-2p-2.
\]
All four individual maxima are at least 13 by the short-path result within this layer. Hence
\[
             \eta\ge q-2\ge p-2,\qquad \eta\ge24-2p,
             \qquad \eta\ge7.                          \tag{4}
\]
For a bare inner layer use \(p=0,M=2,\eta=0\). One matching then uses two trivial passages and the other uses the edge in opposite directions on the two separate tracks.

### Terminal layers

For the first terminal layer A let x,y be its seam tips. Use \(D_A\) for the sum of the two distances from s to x and y and \(M_A\) for the sum of the two separate maximum lengths. Set \(E_A=M_A-2D_A\). In a bare layer one tip is s itself, and \(D_A=M_A=1, E_A=-1\).

In a nonbare layer the tips and the original ports are four different bivalents. Suppose first neither x nor y is adjacent to s. In \(A-s\) take the two neighbors of s against x,y. The majority assignment, fixing s and the part after the seam on their respective sides, would give a strictly earlier nontrivial cut from any separator other than the two sides. Thus (3) applies. We have
\[
 D_A\le p+2,\quad M_A\ge2p+q+2,\quad
 E_A\ge q-2\ge D_A-4,\quad E_A\ge26-2D_A .
\]
In particular \(E_A\ge6\).

If s is adjacent to x, delete s and x in A. The remaining induced graph has cost four and at least three sites, since A has even order at least six. It is therefore 2-connected and has minimum degree two. The two further neighbors u,v of s,x are distinct and different from y. Equality to y would leave y with degree at most one after the deletion. Let L be the longest u,v path there, and let \(d_y,B_y\) be the original s,y extrema in A. A u,v path through y gives
\[
                 L\ge(d_y-1)+(d_y-2).
\]
Restoring the two end edges gives \(E_A\ge L+B_y-2d_y\ge B_y-3\). This is at least 10, and at least \(D_A-4\), as needed. The last terminal layer Z obeys the reflected estimates.

## Summing the tracks

Let k count nonbare inner layers, r bare inner layers, e nonbare terminal layers, and \(m=k+e\). We have \(m\ge1\) and \(r+2-e\le m+1\) by absence of adjacent bare layers. At each inner layer choose either matching and continue the two tracks across the seam. Each track visits every layer once and is simple. The two tracks need not be disjoint from each other. Choose minimizing matchings for the short comparison and maximizing ones separately for the long comparison. Then
\[
\begin{aligned}
 2d&\le D_A+D_Z+\sum p_i+2(k+r+1),\\
 2B&\ge M_A+M_Z+\sum M_i+2(k+r+1).
\end{aligned}
\]
Write \(R=E_A+E_Z+\sum\eta_i\) and \(q_*=B-2d\). Subtracting and using (4) yields
\[
                7m-2\le R\le2q_*+2 .
\]
Use \(D_A\le E_A+4\), saving two on each bare end, and \(p_i\le\eta_i+2\), saving two per bare inner layer. Thus
\[
               2d\le R+6+2e+4k+2r\le R+4+6m .
\]
Consequently \(q_*\ge2\), \(d\le q_*+3+3m\), and \(7d\le13q_*+33\). This proves the last bound in (1). For \(m=1\), \(d\le q_*+6\le4q_*\). For \(m\ge2\) use \(q_*\ge(7m-4)/2\ge m+1\), again obtaining \(d\le4q_*\). This finishes (1). In particular \(q_*-1\ge(d+1)/9\) by using \(q_*\ge2\) up to d = 8 and \(q_*\ge d/4\) thereafter.

Run `python -B check_four_shore_margin.py` with assertions on. The finite check concerns the short path only. The remaining argument uses the stated chart lemma. No Lean certification of these deductions is claimed.
