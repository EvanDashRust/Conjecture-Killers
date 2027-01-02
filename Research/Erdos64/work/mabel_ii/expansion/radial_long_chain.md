# A long chain of short pieces at one deleted vertex

2 January 2027 UTC. We change one charge in the [one-apex argument](../../astra63/apex_end_banks.md). An alternating path across the ordered rungs controls the price of building the correcting menu. We may pay for the **entire** path in a single private piece because there are many pieces on a much longer rail. This avoids any hypothesis of order below a prescribed power of the terminal price of a piece.

## 1. Chain statement

Let h tend to infinity. Fix constants \(C\ge1,\ \kappa>0,\ 0<\eta<1/4\). Write \(L=\lceil\log_2(4+h)\rceil\). Take a simple dyadic-free graph with one distinguished vertex y. Assume the numerical one-defect comparison strictly below N and the written inputs of the [relative-saving matching](../../astra63/strong_apex_matching.md), [end corrections](../../astra63/apex_end_banks.md) and [grid join](../../astra63/apex_grid_join.md). All orders used in comparisons below are strictly below N. No order bound for the whole chain occurs in those comparisons.

Off y take a serial list of connected graphs \(F_i\), each with two distinct poles and lying in its own position on a simple path, with fixed connecting portions between them. Thus all choices of simple pole-to-pole transits, concatenated in order with the fixed portions, give simple paths. More precisely different pieces and the fixed portions meet only at consecutive joining poles, allowing a shared end and a trivial connection. Include in the test at \(F_i\) the specified real edges from its **nonpoles** to y.

Write \(a_i,b_i\) for the minimum and maximum transit prices in edges, \(K_i\) for the savings \(b_i\) minus all individual transit prices in \(F_i\). Let T bound the length of **any simple path** in each \(F_i\), allowing arbitrary ends. Require
\[
 \begin{gathered}
        |F_i|+1<N,\qquad h^\kappa\le a_i\le b_i\le T,\qquad
        D=\sum_i a_i\ge h^\kappa T,\\
        T,\quad\#\{i\},\quad\max_i |F_i|\ \le h^C .
 \end{gathered}
\]
The fixed portions have total cost \(o(D)\). In each \(F_i\) count \(z_i\) vertices of degree below three **before** deleting y, omitting y itself. Assume \(z_i=o(a_i)\) uniformly. Counting both poles as losses is permitted.

Then at some position i,
\[
                     \boxed{|3K_i-K_i|-1>b_i^{1-\eta}.}          \tag{1}
\]
This is a cardinality assertion. No signed combination of distinct traversals in the same piece is interpreted as a physical path.

## 2. Offers along a rail or many rungs

Suppose all (1) fail. We describe a traversal of each piece. For this local step omit the index i, put \(a=a_i,b=b_i,K=K_i,\ V=|F_i|+1\), use \(L_b=\lceil\log_2(4+V)\rceil\) and write \(q=|3K-K|-1\). Thus \(q\le b^{1-\eta}\) and \(L_b\asymp L\asymp\ln(2b)\), uniformly. All preliminary comparisons are in this one test of order V or smaller. There are two possible outcomes.

* A transit of length \(w\ge a\) with at least \(0.92 w\) offers. Each offer is an arm from an actual station on the transit to y, otherwise missing the transit, of power price at most \(T+1\), allowing 1 and 2. The arms are private off the transit and y apart from groups of at most two possible conflicts. Within a group a repeated position has different prices.
* An ordered matching as in [the matching claim](../../astra63/strong_apex_matching.md#1-setting), of size at least \(b/L_b^{30}\). We use the longest transit of length \(w=b\) as baseline. Its true difference gcd g satisfies \(1\le g<2000\).

Here is why this alternative needs **no** relation \(V=o(b^2)\).

If the through prices are exact or have difference gcd at least 2000, take the through core between the poles after deleting y. Off-core components have a single joint by the block chain. At a bivalent needing a third incidence there is a direct edge to y or a private decoration to y unless charged to a low site or a hanging part with such a site. A hanging part without y and without losses violates strict comparison after restoring its joint and pruning a leaf if needed. The number of unserved bare bivalents at this stage is therefore \(O(z_i+1)\). Apply [damaged large-modulus service](../../astra63/damaged_gcd_service.md#large-modulus). The unserved count on its chosen route is at most \(110w/2000+O(z_i+1)\). The off-route arms have at most \(T+1\) edges by the path cap after omitting y. We use only \(w\ge a\), with no lower bound on \(w/b\).

Otherwise apply [the relative-saving proof §§1–4](../../astra63/strong_apex_matching.md#1-setting) up to the construction of its offers, stopping **before** the final short-arm count. We recall the size uses.

1. Discarding chords, components with a low star and components giving powered passages between different positions costs \(O((1+q)L_b+z_i)=o(b)\) positions, by [the powered-pair and tripod count](../../astra63/apex_positive_ladders.md#2-first-exclude-powered-contacts-without-a-fold-involving-y). Keeping at most four fresh feet uses the same tree bound. The order is used for strict full-star tests and for \(O(L_b)\) power classes.
2. If the relative-saving matching falls short, its matched feet and the preliminary labels give \(O(1+q+b/L_b^{30})\) initial labels. Each of four rounds of failed folds and tripods to stale positions costs \(O(|J|L_b+q L_b^2)\) additional labels at current set J, by [the tripod proof](../../astra63/strong_apex_matching.md#2-extra-labels-and-a-tripod-test). Thus \(o(b)\) positions suffice. Neither the foot matching nor that projection requires a cap on the order relative to b.
3. For short hulls the exact test gives one or two powers according to the assignment count, possibly both at one position with different prices. For long hulls the spread and loss are \(O(1+L_b^{-100}s)\) on a hull of length s, so [near-total service](../../astra63/narrow_decorations.md#2-a-path-with-near-total-service) applies. These offers unroll to y by the actual powered-pair and tripod exclusions. The installation with bounded overlap in [§4 of the matching proof](../../astra63/strong_apex_matching.md#4-installing-long-alternatives-simultaneously) gives \(w=b-o(b)\) and at least \(39b/40-o(b)\) offers, with the stated privacy. The only following use of \(V=o(b^2)\) there is to discard expensive arms. Here all their prices are at most \(T+1\).

All o terms are uniform by taking a violating subsequence of individual pieces if necessary. An offer from a terminal position in this construction is legitimate. It has nonempty open part since no direct pole-to-y edge is present. At such a position different groups have distinct power prices by doubling, so we could discard all terminal offers at cost \(O(L)\) per piece. No arm can visit another pole of its own piece in its open part, since both poles are on the transit.

## 3. A common count of the offers

Concatenate the chosen baseline transits and the prescribed connections. Write W for the total edge length. Then \(W\ge D\) and \(W\le h^{O_C(1)}\). Different groups of offers from §2 have disjoint open parts, also across pieces. Take a power \(U>4(T+1)\) with \(U\le8(T+1)\). At a position x with a power p put the two integers
\[
                              x+p,\quad x-p+U .
\]
A collision across distinct groups at different positions gives a real dyadic cycle. Like signs give twice the larger power, and mixed signs give U using \(U>2(T+1)\). At equal positions and prices from different groups, doubling works unless both are the same direct edge, which is impossible by the construction. Within one group of two offers there are at least three different images, since their unordered pair of images determines both the position and the price. Thus the offer count is at most \(2(W+U+1)/3\).

As \(U=o(W)\), the matching pieces account for at least \(W/8\) in summed b for large h. Otherwise the remaining pieces give at least \(0.92(7/8-o(1))W\) offers. From now on only the matching pieces are varied. All other pieces are fixed at the choices used in W.

## 4. A correction in a matching piece

At a matching piece use [the ordered list](../../astra63/apex_end_banks.md#2-a-large-ordered-list-at-a-strong-scale), with two changes.

* Omit its third discard, the order bound on each individual rung.
* Use [the small-minimum calculation](../../astra63/apex_end_banks.md#4-paired-crossings-before-the-station) for **all** the minimum-price scales. Its endpoint estimate now fits T, as verified below.

We give the details of these substitutions. The ordering, stale labels, same-side return and failed-fold counts precede the discarded order bound. They use only \(L_b\), the actual matching, strict order and \(q\le b^{1-\eta}\). In particular removing prices below \(b^{\eta/2}\) costs \(O(q b^{\eta/2})\). Choose the joint dyadic class of spans \([S,2S)\) and minimum prices \([J,2J)\) as there. It has \(b/L_b^{37}\) or more members and
\[
                     b^{\eta/3}\le J\le S\le b.
\]
Their positive savings \(s_i=z_i'-x_i'-p_i\) on matched pairs \(x_i'<z_i'\) at proper minimum \(p_i\) are at least \(S/L_b^{100}\). Disjoint intervals by the same greedy selection give simultaneous savings bounded individually by \(2S\), totaling at least \(b/L_b^{180}\). The set X of zero and all the individual negative savings lies in \([-2S,0]\), and belongs to the true through increments from b. This X is a price list, not a graph.

The local count on bin pairs of width at most \(S/64\) still sums to \(O(q)\), as those witnesses have disjoint components and intervals of bounded multiplicity. One ordered group therefore has at least \(S/L_b^{40}\) rows, with multiplicity of each minimum price at most \(S b^{-\eta/3}\), exactly as in (2) of that proof. The \(x_i'\) increase strictly while the \(z_i'\) decrease strictly, with the two rails disjoint. The open passages are private between rows.

Use [the compatible middle station](../../astra63/apex_end_banks.md#3-getting-the-right-station-on-this-same-list). The proof at \(2^{\nu_2(g)}\le2\) uses a successful label fold and a power between fresh and stale labels. At higher two-part it uses bounded-modulus service on the actual restricted piece with \(O(1+L_b^{40})\) marks and minimum at least J. The possible extra fresh contacts are on the same two short foot hulls and cost only those marks by the same-side return test. All supplied paths unroll to y by the earlier exclusions. In particular the test uses neither the previous third discard nor a bound on the size of the selected interior here. We have a reference traversal through a station with a genuine powered arm of cost c to y. Its two end accesses have prices l and r, with
\[
              l,r\le T+1,\qquad
                   l+r-b\equiv 2c\pmod g ,
\]
the latter a residue of arbitrarily high powers. Orient the chain so the variable access is on the left. This orientation will be selected in common on a sublist later.

Here is the length calculation eliminating the order test on each rung. The **one path** that traverses all the group's rungs alternately, joining consecutive ones by the intervening rail on their common side, is simple in \(F_i\). Its open rung portions are disjoint off the longest path. Its left-rail intervals are disjoint, its right-rail intervals are disjoint, and the two rails do not meet. In particular
\[
                     J^2\le JS\le T L_b^{40}.                    \tag{2}
\]
The same bound also follows at the level of the actual increments below, since any subset used to lengthen an end access still has to fit into a single path in the piece. No through hypothesis on the ends of the alternating path was required.

Before the middle station take the two separate parts of the earlier rows as in [the paired crossings](../../astra63/apex_end_banks.md#4-paired-crossings-before-the-station). Between rows \(i<j\) a paired detour gains
\[
                G_{ij}=p_i+p_j+z_i'-z_j'+x_i'-x_j'
                      =2(z_i'-x_j')-s_i-s_j .
\]
It replaces the left-rail portion from \(x_i'\) to \(x_j'\), crossing twice through private rungs and using the right rail between their tips. The part of the original path beyond that middle station is **not** used simultaneously. In disjoint triples in the first part discard those with sum of coordinate gaps above \(J/8\), at most \(O(S/J)\). Gains in a remaining triple are in \([J,5J]\), and \(G_{12}+G_{23}-G_{13}=2p_2\). Greedily choose one optional gain per triple, with maximum multiplicity \(O(S b^{-\eta/20})\). Indeed each missed triple would have three saturated gains from \(O(b^{\eta/20})\) values, so its middle price is among \(O(b^{3\eta/20})\) choices with multiplicity at most \(S b^{-\eta/3}\). This loses a negligible fraction of the \(\gtrsim S/L_b^{40}\) triples.

The [positive multiset result in the small-minimum calculation](../../astra63/apex_end_banks.md#4-paired-crossings-before-the-station) now applies. Its density condition follows from
\[
   \frac{\#\{\text{chosen triples}\}^2}
        {5J\,\max\{\text{multiplicity}\}}
                \gtrsim b^{\eta/20}/L_b^{80}.
\]
As there it gives a progression of multiples of an integer \(d\le J b^{-\eta/30}\), beginning by \(J^2 b^{-\eta/30}\) and extending to \(\gtrsim SJ/L_b^{40}\), with absolute constants absorbed for large b. The last endpoint exceeds the first by more than \(S L^{500}\). The old condition \(J^2\le b\) was for the initial cost only. By (2) that cost is now \(o(T)\). In fact the whole progression of realizable increments lies in \([0,T]\), since the changed end access is a path of cost at most \(T+1\) including the last edge to y, and starts from a positive price.

Use the remaining rows on that side for \(R=\lceil L^{80}\rceil\) separate menus \(U_a\subset[-10S,10S]\) of end increments with zero included. As in [the correction proof](../../astra63/apex_end_banks.md#5-correcting-menus-on-the-same-side), take successive sublists of comparable counts and retain those with left span \(O(S/R)\). At the first row i of each sublist allow detours via any later row j in it. The identity
\[
                        -s_j-G_{ij}=s_i-2z_i'+2x_j'
\]
gives \(|(X-U_a)\bmod d|\ge d/L^{60}\). Indeed there are \(\gtrsim S/(R L_b^{40})\) different \(x_j'\), with multiplicity \(O(1+S/(Rd))\) after doubling modulo d, and \(d=o(S/R)\). All end menus and the progression are on disjoint sublists and usable together. This last calculation compares two price lists. It makes no change on a through passage simultaneously with one on an access of this piece.

## 5. Joining the grid at a scale much larger than one piece

Choose a sublist of the matching pieces with a common dyadic \(B\le b_i<2B\), dyadic S, orientation, g, recurring residue of \(2c_i\bmod g\), and residue of \(F_i'+l_i\bmod g\) where \(F_i'\) is the starting position in W in the chosen orientation. Only \(O(L^2)\) classes were needed. The selected positions have spacing at least B, and number at least \(M/L^{100}\) where \(M=W/B\). Here \(M\ge W/T\ge h^\kappa\) and \(W\le h^{O_C(1)}\). Throughout §4 and this joining step any two of \(L_b,L,\ln(2W)\) are comparable with fixed constants. The slack between the fixed logarithmic powers absorbs all corresponding constant factors.

Use [the positive grid join](../../astra63/apex_grid_join.md#1-ordered-setup) with these data. For every earlier selected i and later selected j a genuine simple cycle is available at all prices of the form
\[
    F_j'-F_i'+r_i-b_i+l_j
        +\sum_{i<k<j,\ k\text{ selected}}(-K_k)
        +\text{left access increments at j}.                     \tag{3}
\]
Start at y on the reverse of the right access of i. Follow all the intervening prescribed or through segments to the left pole of j, finish on that left access and return to y. The two different end pieces only use their own sides, the labels are absent everywhere else, and the pieces are disjoint except for consecutive poles. We will use well-separated end pieces. In particular the two edges to y are distinct.

Here are the adjustments for the larger endpoint prices. The helper scan of [the residue growth calculation](../../astra63/apex_grid_join.md#2-the-residue-growth-test) uses just the \(X_i,U_{i,a}\) and d of §4. They have the original cardinality and size bounds. In each successive block of \(\lceil L^{90}\rceil\) selected pieces choose the end j supplied by that scan with its helpers in earlier pieces of the same block. Increments at j and those helpers together realize every multiple of some \(e\le4L^{60}\) in an interval of width \(S L^{499}\), within \([-O(S L^{90}),T+O(S L^{90})]\). Indeed the initial grid is in \([0,T]\) and the helpers and extra representatives require an \(O(S L^{90})\) margin. They visit strictly different pieces from the other retained ends.

For two retained ends at retained rank gap \(u\ge L^{1000}\), use the [grid extension](../../astra63/apex_grid_join.md#3-the-resulting-progression-and-its-extension). Reserve e intermediate ends to cover all multiples of g modulo e in the actual menus. Each menu contains zero and generates that subgroup, so before saturation its addition increases the residue count. This costs at most \(2Be\). Elsewhere group the negative independent savings in sets of at most e items of total price divisible by e, leaving fewer than e unused. Each group extends the e-grid since it costs at most \(2Se\). Altogether the extension downward is at least
\[
                           (u-e-1)B/L^{180}-2Se .
\]
Replacing \(L_b\) by L here can cost a fixed positive factor, still absorbed by the next two log powers. Since \(|r_i-b_i+l_j|\le3T+2\), (3) realizes every member in the common recurring residue modulo g within
\[
                  [F_j'-F_i'-uB/L^{182},\
                            F_j'-F_i'-T L^{511}] .               \tag{4}
\]
An empty interval is harmless. One may equally use an end grid of length \(S L^{499}\) selected within the larger available interval. This step uses no lower bound on the through prices relative to T.

Finally use [the dyadic spacing calculation](../../astra63/apex_grid_join.md#4-spacing-on-the-original-axis), starting at total size comparable to W. Split a cell of length \(4P\) with P an eligible dyadic into \(K\in[L^{500},2L^{500}]\) equal cells, K a power of two. Write \(t=4P/K\). From each quarter remove its last \(\lceil5tL^{182}/B\rceil\) retained ends, or all if fewer. A point left in a first-quarter cell and a point left \(K/4+2\) cells later have distance in \([P+t,P+3t]\), and retained rank gap at least \(5tL^{182}/B\) before removal. Thus (4) supplies P whenever \(t\ge T L^{1200}\), impossible. At least a quarter of the occupied length is lost at each round.

Use \(C'\log L\) descending eligible rounds for a sufficiently large fixed \(C'\). Eligible exponents have bounded gaps depending on \(g<2000\). Subdivide exactly at each such round, starting with a dyadic interval covering the path, using divisibility. Even at the last round \(t\ge W\exp(-O((\log L)^2))\ge T L^{1200}\) for large h, by \(W/T\ge h^\kappa\). The total discarded count is \(O((\log L)M L^{182}/K)=o(M/L^{192})\). The surviving count by spacing is also \(o(M/L^{192})\), contradicting the \(\ge M/L^{192}\) retained ends from disjoint blocks. This proves (1).

## 6. A real set of deleted labels

Replace y by a set Y disjoint from the chain and keep all specified incidences to those labels. Require the graph with them to be simple and dyadic-free. Suppose now that at the current parameters
\[
                      D\ge (1+|Y|) h^{3\kappa}T ,
\]
and that simple dyadic-free graphs on Y have \(O(1+|Y|)\) edges under the known comparison. For instance \(|Y|<N\) suffices since a graph of minimum degree three would contradict the numerical comparison. Then (1) still holds with the same other assumptions.

Indeed cut the list at the first cumulative minimum bill reaching \(h^\kappa T\), and repeat, discarding the final remainder. There are \(\gtrsim D/(h^\kappa T)\) complete blocks by \(a_i\le T\). Use a nonadjacent half of these in order so ordinary vertices of different blocks are disjoint, dropping connections across block boundaries. All but a vanishing fraction of these blocks have summed fixed cost negligible relative to their own minimum bill, with tolerance tending to zero slowly enough. In each such block identify the last vertices Y of its incidences to a single y. A duplicate gives a path of cost two between different actual labels. Any new dyadic cycle gives a physical path of that power between distinct labels, since a return to one label was already impossible. Their open interiors are disjoint, one path per failed block, and all powers are at most polynomial in h by the order and fixed cost bounds. At any one power these project to a simple dyadic-free graph on Y, by doubling and the lift of a cycle using the private ordinary interiors. Thus \(O((1+|Y|)L)\) failures are possible. Some block folds successfully. The single-apex proof applies there, as a comparison needs the strict order only on an **individual** piece together with y. The ordinary menu in each such piece never uses y, so the conclusion holds for the real paths as stated.

For the application to expansion and to disjoint paths see [the two-scale proof](radial_path_rate.md). The [finite geometric controls](radial_path_rate_check.py) and [receipt](radial_path_rate_check.txt) include the end-access, through-choice and price-image tests. They do not reprove the underlying service and multiset theorems.
