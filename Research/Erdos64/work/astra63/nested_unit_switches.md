# A longest path with a bounded unit switch at almost every site

For arbitrarily large \(m\), there is a finite 2-connected dyadic-free graph of maximum degree three and order \(O(m)\) with a vertex \(q\) of degree two, whose two neighbors are joined in \(G-q\) by a longest path of length \(m+O(1)\). All but \(O(1)\) sites of that longest path are the distinct tips of pairwise private bounded-order returns off the path. Each contains an 18-vertex physical \(K_4\) subdivision with a choice of transit lengths differing by one. The entire return, including both stems, has bounded order.

This is a control for the conclusion of [the two-ended switch theorem](terminal_switch_access.md). Many vertices inside its stems and switches have degree two. The true minimum-degree and leastness hypotheses used to obtain that theorem can still supply more information. The two neighbors of \(q\) are at bounded distance, and the exhibited longest paths do not give long geodesics.

## Construction

Write \(M=2047\) and take \(m\) to be any positive odd multiple of \(M\). Begin with the unit path \(0,1,\ldots,m\) and the two edges \(0q,qm\) at a fresh vertex. For each \(0\le i<(m+1)/2\), install a fresh switch between \(i\) and \(m-i\). Within each switch replace edge 01 of \(K_4\), with branch vertices named locally \(0,1,2,3\), by a path of length five. Replace each other edge by a path of length three, all with distinct internal vertices. Use as the two sockets the first internal site from branch vertex 0 on segments 01 and 02. The four triangles and three quadrilaterals of \(K_4\) give internal lengths in \(\{9,11,12,14\}\). Direct physical enumeration gives the exact simple socket transit menu

\[
                   S=\{2,9,11,12,14\}.
\]

Join \(i\) to one socket by a single edge and join the other socket to \(m-i\) by a fresh path of length \(t_i-1\), with \(2\le t_i\le2048\) chosen below. All installations are mutually disjoint except for their designated incidences with the spine. All spine sites now have degree three. Each socket becomes cubic, every other site has degree two or three, and the graph is simple. A switch together with its two stems is an ear expanded by a 2-connected piece. Deleting any one site outside the initial cycle leaves its surviving portions attached to that cycle. Deleting a single site on the initial cycle leaves a path, and each switch still attaches to it. This proves 2-connectivity. The number of installations and the size of every one give the asserted order bound.

## All physical cycles

Use the [nested physical-cycle classification](nested_power_rungs.md#all-physical-cycles-and-terminal-paths) with \(S_i=t_i+S\). A cycle confined to the 18-vertex piece has one of its four displayed lengths. The bare cycle has length \(m+2\), which is odd. All other cycle lengths are of the following forms, with \(s,s'\in S\).

* A return and the central spine closure give \(m-2i+t_i+s\).
* A return and the outside closure through \(q\) give \(2i+t_i+s+2\).
* Two returns at \(i<j\) give \(2(j-i)+t_i+s+t_j+s'\).

Indeed each cut between two successive columns of this folded ladder has just two rail edges. Any cycle crossing the cut uses both. Between its extreme columns both vertices are saturated by rail edges and every switch is bypassed. At its extreme columns it uses a genuine socket passage or the central or outside closure. This also covers a switch and closure in the same extreme column.

Work in \(\mathbb Z/M\). Let \(T=\{2^j:0\le j\le 10\}\). These are exactly the possible dyadic residues since \(2^{11}\equiv1\pmod M\). Put

\[
\begin{split}
A&=\{64,182,484,536,584,621,661,883,929,988,1172,1435,1963\},\\
B&=(\mathbb Z/M)\setminus\big((A+T-S-S)\ \cup\ (T-S-2)\big).
\end{split}
\]

The finite certificate gives \(|B|=945\), \(A+B=\mathbb Z/M\), and \(A\cap(S-T)=\varnothing\). For each \(i\) choose the least representative \(x_i\in A\) with \(y_i=4i-x_i\in B\). Use the unique \(t_i\in[2,2048]\) congruent to \(2i-x_i\). The central-closure price is \(-x_i+s\) modulo \(M\) and misses \(T\). The outside-closure price is \(y_i+s+2\) and misses \(T\). The two-return price is \(y_j-x_i+s+s'\) and misses \(T\). This excludes every physical dyadic, independent of the order and the exponent.

## Keeping the longest path requirement

Terminal paths in \(G-q\) have exactly the lengths \(m\) and \(2i+t_i+s\). If the bare path is longest, all its sites serve switches. Otherwise choose a maximizing \(i,s\). Since \(2i+t_i+s\ge m\), we have \(m-2i\le2062\). The resulting path follows the two outer spine portions, joined by its selected switch at \(i\). Every switch at \(j<i\) remains entirely private and outside that path except at its two original contacts. Only the chosen switch transit and its tips may lack a private switch, costing at most a constant number of sites. Each retained \(j\) has the physical consecutive choices \(t_j+11,t_j+12\).

This refutes the inference of a dyadic from the switch conclusion, longestness, and a uniform upper bound on all physical stem costs alone. Combining many of these particular returns into one simple cycle is impossible by their nested foot order. The construction uses the remaining bivalents to reach that order and those specific prices.

## Arbitrary fixed transit menus

The same conclusion about dyadic avoidance applies to **any** fixed finite 2-connected dyadic-free module with two distinct sockets. In particular the scheme accommodates every length in its transit menu, including long fixed progressions if the physical module supplies them. The maximum degree bound then depends on the module. For maximum degree three assume its two sockets are bivalent and its other degrees are at most three. The host still has many bivalents on the two added stems.

Let \(S\) be the finite nonempty actual simple transit menu. It is enough to obtain the three displayed additive restrictions with a modulus depending on \(S\). Take \(M=2^h-1\), and let \(T=\{2^j:0\le j<h\}\) in this group of odd order. Put \(F=T-S-S\), \(F_A=S-T\), \(F_B=T-S-2\), and \(f=|F|\). All three sizes are \(O_S(h)\). Select \(A\) on the complement of \(F_A\), independently with probability \(1/(f+1)\) at each site. Let \(B\) be the complement of \((A+F)\cup F_B\). We show there is a choice for which \(A+B\) is the entire group.

Fix a desired residue \(r\). A candidate \(x\) is eligible if \(x\notin F_A\), \(r-x\notin F_B\), and \(r-2x\notin F\). This excludes \(O_S(h)\) candidates since multiplication by two is invertible. For eligible \(x\), ask for \(x\in A\) and every site in \(r-x-F\) outside \(A\). The latter set is disjoint from \(x\). The event has probability at least
\[
         \frac1{f+1}\left(1-\frac1{f+1}\right)^f\ge\frac1{4(f+1)}.
\]
On this event \(r-x\in B\). Its dependence set has at most \(f+1\) sites. Each site appears in at most \(f+1\) such sets for this fixed \(r\), since it is either \(x\) or \(r-x-u\) for some \(u\in F\). Greedy selection gives at least \((M-O_S(h))/(f+1)^2\) disjoint dependence sets. Their events are independent. The probability that \(r\) is missing from \(A+B\) is at most \(\exp[-\Omega_S(M/h^3)]\). For sufficiently large \(h\) this is less than \(1/M\). A union bound over \(r\) proves the required cover.

Use any odd positive multiple \(m\) of this \(M\), and choose stem prices in \([2,M+1]\) as before. All three exterior cycle families miss the dyadic residues. The maximum excess of a longest terminal path over \(m\) is at most \(M+1+\max S\), and all but a constant number of its sites retain their own private switch contacts. This proof has no effective small-modulus claim beyond the explicit worked example.

## An arbitrarily long geodesic with every site served

For every \(\epsilon>0\) and every fixed physical module as above, there is another family of 2-connected dyadic-free graphs. The two neighbors \(s,t\) of one bivalent vertex \(q\) in each graph are joined in \(G-q\) by a geodesic \(P\) of unbounded length \(m\). Every site of \(P\) is the tip of a bounded-order return with this module and two private stems. The total order is \(O(m)\). Every simple \(s\)–\(t\) path has length at most \((1+\epsilon)m\) for sufficiently large \(m\). A longest such path still has disjoint bounded module returns serving all but an \(\epsilon\) fraction of its sites. The order bound per return depends on \(\epsilon\) and the fixed module and is uniform in \(m\).

Fix a sufficiently large odd multiple \(d\) of the same modulus \(M\). Make one nested chunk on the path \(0,\ldots,d\) without its outer \(q\). Using the same \(x_i,y_i\) as before, let \(u_i\in[1,M]\) represent \(y_i\). Use the new total stem length

\[
                         t_i=d-2i+u_i .
\]

It is at least two. Since \(M\mid d\), the identities \(t_i-2i\equiv -x_i\) and \(t_i+2i\equiv y_i\) still hold. The central-closure and two-return checks above exclude every cycle external to a module within this single chunk. Its **entire** terminal-path spectrum consists of \(d\) together with \(d+u_i+s\), \(s\in S\). In particular its original spine is a geodesic, and its longest path length \(b\) satisfies \(d\le b\le d+C\) for \(C=M+\max S\). The chunk is 2-connected as well: the outermost switch and the spine contain a cycle through all spine sites; the rest of that 2-connected module attaches to its socket path, and each other switch attaches at distinct spine sites. Equivalently deletion of a single site leaves each surviving piece connected to the intact portions of the spine cycle.

Take \(n\ge3\) disjoint copies of this chunk. Join the right end of each to the left end of the next cyclically by edges, subdividing one joining edge once by \(q\). The result is simple and 2-connected, since each chunk is 2-connected with distinct terminals and there is a cycle of interchunk connections. Any cycle using a joining edge must traverse each chunk once, with a simple terminal passage in each and all joining edges. Its length lies in

\[
              [n(d+1)+1,\ n(b+1)+1].
\]

Take \(d>C\). For each sufficiently large integer \(k\), the value \(n=\lfloor 2^k/(d+1)\rfloor+1\) places this whole interval strictly between \(2^k\) and \(2^{k+1}\), since \((b+1)/(d+1)<2\). All cycles in one chunk were checked already. Deleting \(q\) leaves an open chain. Concatenating bare geodesics yields terminal distance \(m=n(d+1)-1\), and independently taking longest passages gives maximum \(n(b+1)-1\). The relative excess can be made smaller than \(\epsilon\) by choosing \(d\) sufficiently large before \(k\).

The bare geodesic runs through every original spine site and all have their own disjointly paired module returns. For a longest path choose in every chunk a maximizing return with \(i\) as near as possible to the center. The maximizer of \(u_i+\max S\) recurs with period \(M\), so \(d-2i\le 2M\) once \(d\ge 2M+1\). All outer pairs at smaller indices survive on this longest path, and only the chosen transit and its two tips, costing at most \(2M+C+1\) sites, may lack a private module per chunk. Again take \(d\) large in terms of \(\epsilon\) first. In the explicit example all degrees are at most three. Numerous internal stem sites have degree two. There is no inference here about a graph with full interior minimum degree three.

Run `python nested_unit_switches.py` in this directory. It searches the actual 18-vertex graph for its terminal paths and internal cycles. It verifies the residue certificate and separately computes the complete residue footprints from the selected physical prices. The all-orders reduction to the three cycle forms is a written proof. There is no Lean verification of this construction.
