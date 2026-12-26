# Hyperplanes on the two sides of a balanced cut

Work in the remaining case of [the five-edge analysis](five_profiles.md). A dyadic-free crossing graph has u vertices on each side, exactly six bivalents on each side, and all other sites cubic. Throughout \(u\le57\) and \(2u\le3m-4\), where \(m=M_3\ge36\). In either orientation, the padded column triples are independent, and no nonempty sum has weight one or two. The two sets of row labels live in binary spaces of dimension six.

**Local result.** In a projection by a linear functional on one label space, let k count selected deficient labels on the two sides as defined below. At \(k=4\), a projected graph on at most 24 sites has at most **14** sites. In particular this holds without an order hypothesis on the projection when \(u=25\). The estimate uses a separate four-port search and an exterior count.

## The boundary codes

Label the u real rows and the six virtual rows from the column construction. At a bivalent column, the sum of the two real row labels is its virtual label. At a cubic column the three real row labels sum to zero. Choose any nonzero linear functional on the six-dimensional label space. Say a site is selected if its label evaluates to one. Let a of the six virtual rows and b of the six bivalent real rows be selected. Set \(k=a+b\) and let s be the total number of selected real rows.

There is at least one selected real row. Otherwise all virtual labels also evaluate to zero and the labels span. A cubic physical column meets the selected rows zero or twice. A bivalent physical column meets them once if its virtual label is selected, otherwise zero or twice. Join the two selected rows at each column with a pair. This gives a simple dyadic-free graph Q on the s real sites by the usual square exclusion and doubling. Its total degree deficit from three is k, and the number of edges is
\[
                         E=(3s-k)/2\le u-a .
\]
Here the a positions with just one selected incidence were omitted. If \(k\le2\), then \(3s\le 2u+2\le3m-2\), so the projection yields a comparison below m, pruning a leaf if necessary. Thus \(k\ge3\). This bound is on s even when u itself is at least m. At \(k=3\) we likewise have \(3s\le2u+3\le3m-1\). For \(k=4\) we use \(s\le30<36\le m\) wherever a strict comparison is needed.

The evaluations on the twelve boundary positions form a binary linear code of length twelve, dimension six and minimum distance at least three. Index positions by the original twelve deficient sites, using either their real or their virtual label as appropriate. The analogous code obtained by exchanging the parts is its orthogonal complement. Indeed choose a functional in each orientation and sum over the crossing edges the product of the two evaluations at the endpoints. Summing first at one part gives the dot product on its six deficient positions. Reversing the summation gives the dot product on the other six positions. These two numbers agree modulo two, proving orthogonality, and the dimensions add to twelve.

An equivalent interpretation of Q is as the projection of a real column subset in the **opposite** orientation after padding. There are exactly k odd rows, all singletons, since each selected real bivalent brings one private leaf and each singleton in the crossing graph contributes one. Any subset of the selected sites still hits each padded row at most twice. Thus an induced subgraph of Q of total deficit three is a three-loss representation in the sense of [the local count](five_profiles.md). When it has at most 31 sites, it has order 1, 3 or 7 by [the apex search](apex_order.md). The fifteen-site shape is impossible by its exterior count.

## Four losses

Suppose \(k=4\) and \(16\le s\le30\). Q has no component of deficit at most two by the order comparison just used. It is connected. Deleting a leaf would give a three-loss induced subgraph of order \(s-1\), impossible by the previous paragraph. At a bridge, cutting it raises the combined deficit to six, so both shores have deficit three. Each would have order at most seven, again impossible. As a connected subcubic graph with no bridge, Q is 2-connected. Its four losses are at four distinct bivalents.

Add a temporary apex at those four bivalents. This graph is 3-connected by the same off-component argument as for [the three-port apex](apex_order.md). Any cut of size two containing the apex would contradict 2-connectivity of Q. A cut avoiding it would give a component free of deficient sites with at most two boundary vertices, contradicting m after pruning. The search is exactly the longest marked cycle procedure there, except that the apex needs four incident edges. Every insertion still uses distinct feet and a tripod requires three positive arms.

The [search](apex_many.cpp) through marked length and completed order 21 emitted [316 histories](p4_20.txt). For every 2-connected Q of order at least 16 in the receipt the following exterior estimate exceeds 57. No conclusion about the order of an arbitrary four-port graph follows without its use as a projection.

## Exterior count

Think of Q as the graph on selected columns after exchanging the roles of the parts. There are E distinct edge rows. For \(d=1,2,3\) let \(P_d\) count the unordered pairs of distinct edge rows still possible for an outside return of length \(2d\) by the following test. Delete the two corresponding edges from Q. If any endpoint of one edge can reach any endpoint of the other by a simple path of **order** j with \(j+d\in\{2,4,8,16\}\), discard the pair. The constant path is permitted. Its lifted path between the two rows has length \(2j\). Hence any return through sites off the edge subdivision would close a physical dyadic. The test deliberately uses only paths of order at most fifteen.

Let f of the E edge rows be physically bivalent. Since the a rows with just one selected incidence are also bivalent, \(f\le6-a\). Each of the \(t=E-f\) remaining edge rows has one exterior column neighbor. Let X be the set of those neighbors. Put \(x=|X|\). We have \(x\ge t-P_1\). Indeed each repeated use of a column accounts for at least that many different compatible pairs.

Let J be the number of incidences from X to rows other than the E edge rows. Let Y consist of the rows reached by those incidences, with \(y=|Y|\). Since b bivalent columns were already selected,
\[
                 J\ge3x-(6-b)-t,\qquad y\ge J-P_2 .
\]
For the second inequality choose a fixed incident edge row for each X column. Different X columns have different such rows. Each pair sharing a Y gives a possible four-edge return between the chosen rows, and a pair cannot share two Y by square exclusion. The new rows are counted even if one also touches a port of Q.

The rows Y have at least \(3y-(6-f)-J-a\) incidences to columns Z outside both the selected columns and X. At most a incidences of Y go to the selected columns. Two Y sharing a Z have different chosen parents in X, by square exclusion. They therefore give a possible six-edge return between the fixed edge rows of those two parents. An X column has at most two Y neighbors. Thus each compatible pair of edge rows can be charged at most four times, since a pair of Y cannot share two Z. This gives
\[
               |Z|\ge3y-(6-f)-J-a-4P_3 .
\]
Use \(u\ge s+x\), \(u\ge E+y\) and \(u\ge s+x+|Z|\). Substitution with \(a+b=4\) and \(f\le6-a\), dropping nonnegative multiples of a, gives
\[
 u\ge\max\{s+E-6-P_1,\ 3E-14-3P_1-P_2,\ s+5E-34-7P_1-3P_2-4P_3\}.
\]
The [checker](four_support_check.cpp) evaluates the bound independently on the stored graphs. Its [receipt](p4_20_check.txt) gives minima 62 and 86 at orders 16 and 18. There is no completed history at order 20. Hence a four-loss projection with order at most 20 has order at most 14. If \(u=25\), the edge bound alone gives \(3s\le54\), sufficient for the application in [the hexagon count](hexagon_budget.md).

## The larger calculation and its scope

The [degree-parameter version](apex_degree.cpp) uses the two faster stopping rules from [the apex calculation](apex_order.md#faster-price-rows) and the same sampled price-mask control. Initially put the marked vertex in the degree-two mask precisely at degree two, regardless of its demand. It is the only site which can have degree four. When a neighbor is removed and the marked vertex still has degree above two, the update therefore leaves it out of the degree-two mask. The marked vertex itself can be a candidate foot at degree two or three.

The [closed prefix](p4_prefix.txt) uses completed order cap 31 and all marked lengths 4 through 26. It covers every target with physical order at most 25, hence 24 by parity here. Its [check](p4_prefix_check.txt) has 14,829,375 calls and 362 complete histories. At physical order 22 the minimum exterior bound among 2-connected histories is 137. No 2-connected history occurs at physical order 24. The prefix alone gives no exclusion at physical order 26 or higher.

Suppose the balanced cut is in the remaining large range \(48\le u\le57\). Every nonzero functional selects at least \(u+6-31=u-25\) labels, since at most 31 nonzero labels are in its kernel. It selects at most 32. A word of weight three would have \(s\ge u-28\ge20\) and \(s\le31\) by odd parity. This contradicts the three-loss result. Thus the boundary code has minimum distance at least four.

There is a weight-four word selecting at least one of the six virtual positions. Use the generator of the opposite boundary code as a parity-check matrix. The twelve coordinate labels are distinct and nonzero. A pair sum cannot be zero or one of those labels, since any such coincidence would yield a word of weight at most three. Only 51 sums are available. The 51 pairs using at least one of the six designated virtual positions already use every possible sum if all different. Any of the fifteen further pairs then repeats a sum. In either case a repeated sum uses a designated position, and the two different pairs are disjoint by distinctness. Their four positions give the desired word.

For this word, \(a\ge1\), so
\[
                      u-29\le s\le32-a\le31 .
\]
As s is even, the verified prefix leaves only **26, 28 and 30**. The argument at four losses above shows that any such Q must be 2-connected and its apex completion 3-connected. The precise remaining finite test is therefore through completed order 31. If the five further marked lengths 27 through 31 all close with the stated exterior check, the large range is impossible and the [hexagon count](hexagon_budget.md) leaves only \(u\le24\). No such conclusion follows from the prefix alone. The extension was suspended during marked length 27 under Operation Vise. Only the 4–26 prefix and smaller complete cap enter this record. Independent fresh builds matched all 385 prefix rows, all 334 rows of the smaller search and both local checker outputs.

## Replay

Run with a C++20 compiler. The degree parameter follows the order cap, and each T line begins with that degree before the cap and marked length. All subsequent fields are as in the three-port receipt.

~~~sh
g++ -std=c++20 -O3 apex_many.cpp -o apex_many
g++ -std=c++20 -O3 four_support_check.cpp -o four_support_check
./apex_many 4 21 21 4 > repeated.txt
diff -u p4_20.txt repeated.txt
./four_support_check repeated.txt
g++ -std=c++20 -O3 apex_degree.cpp -o apex_degree
./apex_degree 4 26 31 4 > prefix.txt
diff -u p4_prefix.txt prefix.txt
./four_support_check prefix.txt 26
~~~

The computations used Zig 0.14.1 as C++ driver. The second program checks graph formatting, counting identities and the exterior obstruction. It does not establish search completeness independently. These arguments are written and computer-assisted, with no Lean certification.
