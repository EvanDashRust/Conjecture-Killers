# A polylogarithmic spread bound for a folded through core

30 December 2026 UTC. This extends [the two-rail estimate](rail_spread.md) to arbitrarily many restored bivalents of the [D/W type](unbounded_group_strands.md). The role of the donor is to place two end arms at compatible distances below **one and the same** power. The bare middle of the path can then be priced independently. No bound on the order of any W in terms of its diameter, or proportional interval assumption on W, is used.

## 1. Finite setting

Let F be a finite connected simple graph with distinct terminals s,t, consisting entirely of edges and vertices on simple s,t paths. Thus F can be an edge or the chain of its terminal blocks. Put \(b,d\) equal to the maximum and minimum numbers of edges of such a path and \(h=b-d\). Use the following data at every bivalent site of F other than the terminals, except for at most k exceptional sites.

* D is one direct edge to a common extra vertex z.
* W is a genuine private pole with terminals a,z of degree at least two and all other degrees at least three. The site itself is a or has one lead edge to a, so its prices to z are \(e+P\), \(e\in\{0,1\}\), where P is the whole a,z path menu in the pole.

Use one restoration per required site. Different restorations are private except at z and meet F only at their own bases. Assume the whole augmented graph is simple, dyadic-free and below the [one-defect minimum](terminal_comparison.md) N. Take \(M\ge\max(2,b)\) also bounding the prices of all the given arms. A bound on the maximum physical simple path in the augmented graph suffices. Put \(J=1+\lceil\log_2(2M)\rceil\).

**Claim.** For an absolute, unevaluated C,
\[
                           b\le C J^3(h+k+1).                    \tag{1}
\]
For a single nonbridge block the final 1 can be dropped. With all bivalents restored and \(b\ge4\), one has \(h\ge b/(2C J^3)\). For arbitrary connected base graphs this statement applies to their actual through core when its internal bivalents have the required restorations or are counted in k. Restricting a larger graph can create new bivalents, which must be checked.

If a W is used, let v be the order of any one ordinary dyadic-free pole available below N with distinct bivalent ends and every other site full. Such a donor exists by the presence of W, since its ends must both be bivalent by the one-defect test. For a uniform choice one may take the smallest such order whenever the class is nonempty. In the all-D case put \(v=1\) and use no donor. We give (1) with \(C=O(v^3)\) for a specified v. The tests here need the order-minimum comparison for the actual auxiliary graphs, including rings with fresh copies, not just a comparison after removing one extra vertex. All ring orders are checked below. No computer-assisted detour bound is needed. No formal verification of (1) is asserted.

## 2. The decomposition and what it costs

Decompose a through graph into its successive nonbridge blocks with the bridges between them, allowing end bridges. The nonbridge blocks are taken with the indicated entrance and exit as ordered terminals. The maximum and the spread add by concatenation, bridges contributing one to the maximum and zero to the spread. A marked site used as an intermediate joint is not also counted inside a block.

Throughout the construction, keep marks at exceptional interior vertices and any interior sites that may have lost original incidences. At unmarked interior vertices every bare incidence is still present. Write \(k_U\) for the number of current internal marks of U, \(b_U,h_U,d_U\) for its local data, and
\[
                            w_U=12h_U+k_U .
\]
A nonbridge block always has \(w_U\ge1\). Otherwise its internal bivalents have D/W restorations and its menu is exact, so [the congruent-piece theorem](unbounded_group_strands.md#a-finite-congruent-piece-is-a-short-path) would make it a path. In any through chain with \(a\) nonbridge blocks and \(k'\) marks, the number of bridges is at most \(3(a+1+k')\). Indeed the [three-consecutive prohibition](unbounded_group_strands.md#three-elementary-rules) bounds each uninterrupted run of bridges by three plus three per marked internal joint. The D/W tests used here involve only disjoint actual restorations. Their fresh tests need bounded extra order, addressed next.

Here are the small order checks. The cases \(|F|<5\) are immediate: in a square-free graph the only possible nonbridge block there is a triangle, with positive spread. For \(|F|\ge5\), using r distinct W pieces of orders \(v_i\) and leads \(e_i\) leaves available order at least
\[
                          \sum v_i+6-2r+\sum e_i
\]
in the augmented graph, including F and the shared z. This covers the one-pole triangle test with three new sites and the two-pole [spacer](folded_spacers.md) tests with at most two. The three-incident-star test needs \(\sum v_i+2+(3-r)-\sum(1-e_i)\), with \(r=2,3\). The extra theta with two W pieces uses \(\sum v_i+1+\sum e_i\), counting zero-length connectors as identifications. These are all within the displayed bound. The same comparisons in a child still use the original augmented graph's order allowance. Bare subpiece tests with just the prescribed decorations use subgraphs directly.

On a nonbridge block U stop when \(b_U\le100w_U\). Otherwise take two internally disjoint distinct terminal rails maximizing their joint length, and put \(T_U\) equal to \(2b_U\) minus that length. Neither rail is a single edge, since then \(d_U=1\) and we would have stopped. Use the two sides of [rail spread](rail_spread.md#induction-on-order). A side consists of its rail, its chords and every component off the two rails meeting that rail internally but not meeting the other internally, with all its edges to this rail. Include the terminal edge if present. Every side is smaller and is a through graph. Indeed an included component cannot have only one rail contact by 2-connectivity. On deleting any vertex its surviving parts reach surviving rail sites, since otherwise the same deletion disconnects U. The rail with an added cap edge stays connected after one deletion, so the capped side is 2-connected.

Each side maximum is the length of its own rail by joint maximality. Its minimum is at least \(d_U\). Mark all internal rung contacts and all inherited internal marks on that side. Only the two block terminals can be shared. The [rung count](rail_spread.md#counting-contacts-without-an-order-assumption) uses no outside-neighbor hypothesis, so with sides V and W we have
\[
 \begin{split}
   b_V+b_W&=2b_U-T_U,\\
   h_V+h_W&\le 2h_U-T_U,\\
   k_V+k_W&\le k_U+6T_U .
 \end{split}
\]
In particular at a site not marked or used as a terminal of its new piece, the original incidences are retained.

Choose a fair side, independently at each visited block, solely for counting. Continue on **all** its nonbridge blocks, retaining their terminal order from the original direction. Thus a realization is a forest with the nonbridge blocks of F as its roots. For the child list \(\mathcal C_U\),
\[
      \mathbf E\!\left[\sum_{V'\in\mathcal C_U} w_{V'}\mid U\right]
                     \le w_U-k_U/2-3T_U.                       \tag{2}
\]
Call a split paid if \(k_U+T_U>0\), and free otherwise. Summing (2) over the finite descent and using \(w=12h+k\) at entry gives
\[
      \mathbf E\left[\sum_{\rm stops}w_U+
                \sum_{\rm splits}(k_U/2+3T_U)\right]\le w .    \tag{3}
\]

## 3. A free split and its leads

First we give an auxiliary inequality **without decorations**, counting every bare bivalent. In any through graph U strictly below N, simple and dyadic-free, write j for the number of internal bivalents and \(w'=12h_U+j\). Then
\[
   b_U\le 8w'+1,\qquad
   b_U+1\le 8w'\quad\text{if U is one nonbridge block}.
\]
Use induction on order. In a chain of a nonbridge blocks there are at most \(a+1+j_0\) bridges, where \(j_0\) counts the junctions between successive bridges. These junctions are bivalent. All nonpole bivalents of the individual blocks are still bivalent in the chain. Summing the block assertion thus proves the chain assertion, including the path case.

In a nonbridge block the result is immediate when \(b_U\le2h_U\). Otherwise \(d_U>b_U/2\) and \(d_U\ge2\). Make the same rail split as in §2, now counting all internal bivalents on each side. Any new one is at an internal rung contact, so the same inequality (2) applies with j in place of \(k_U\). The case \(T_U=j=0\) is impossible. Each side has nonempty interior, no terminal edge and full internal stars. Each therefore supplies a power between its terminals. A common neighbor gives two. Otherwise identify the terminals, obtaining a smaller simple graph with the merged degree at least two and all other sites full. Its forced dyadic opens through the two preimages. Both powers are in \([d_U,b_U]\), so they agree by the strict factor-two bound. Their two passages close to a forbidden dyadic. Thus \(j+T_U\ge1\). Averaging the inductive chain bounds gives
\[
                b_U\le8(w'-j/2-3T_U)+1+T_U/2\le8w'-1 ,
\]
proving the auxiliary inequality.

At a free split in the main argument the two rails have length \(b_U\) and no rungs. There are at least three **actual bare** internal bivalents in U, and at least one inside each side. Otherwise the auxiliary inequality on U or on that side gives \(b_U\le96h_U+17\), impossible since \(b_U>100w_U\) and \(w_U=12h_U\ge1\). The side has maximum \(b_U\) and minimum at least \(d_U\). Internal sites of either side have their full bare incidences at this split.

Decorate just the internal bivalents of U and include z. The latter has at least three incidences. No site other than the two poles is deficient. Therefore neither pole can have degree three or higher in U, by the one-defect comparison. Both consequently have degree two. Each of the two sides starts and ends by exactly one incidence. Their interiors are private off their two poles, and no further side is needed.

Call a chosen step pure if it is free and the chosen side has exactly one nonbridge block. A free side with none would be a path of at most three edges, impossible. Thus a pure step has an initial lead of \(u_i\) edges, then its one child, then a final lead of \(v_i\) edges, with
\[
       1\le u_i,v_i\le3,\qquad b_{i+1}=b_i-u_i-v_i .           \tag{4}
\]
The lower bound follows from the pole degrees in the side. The upper bound uses no three consecutive bivalents. Each omitted side at this step has a passage of price \(b_i\), and includes a restored bare bivalent reachable from its left pole at cost at most \(b_i\) without touching its right pole. Use a passage through the bivalent in question. We will use the omitted side either as a turn or for one mark, never both.

## 4. Packets on a chain at one scale

Consider any realized descent chain in which
\[
                               B\le b_i<2B
\]
for a dyadic \(B\ge16\). When a chosen side has several child blocks a chain goes to any one of them. From the parent's left pole there is a path to that child's left pole, meeting the child only there, of price at most \(b_i-b_{i+1}\). Take a longest chosen-side passage up to the child. This includes steps at paid nodes. Empty prefixes are allowed. Concatenating these prefixes gives the straight left coordinates \(f_i\) along the chain with every coordinate difference at most B. Repeated coordinates on empty steps use the same actual vertex only once. In a pure step the coordinate increase is \(u_i\).

A packet consists of three consecutive pure steps \(i,i+1,i+2\) in this band, with **\(u_{i+1}=1\)**. It replaces the straight left route over these three steps. The first option stays straight. A second goes across the unused side at i, proceeds on the right lead, turns back across the unused side at \(i+1\), then proceeds straight down the left. A third turns back instead at \(i+2\). All crossings use full maxima. By (4) their increments over the first option are
\[
          0,\qquad 2(b_i-u_i),\qquad 2(b_i-u_i-1).              \tag{5}
\]
For example the second price minus the first is \(b_i+v_i+b_{i+1}-u_i\). The third has the additional right motion \(v_{i+1}\), the reduced next maximum and one fewer left lead to count, giving the claimed reduction by two.

These are actual simple paths. The omitted side at a level meets the chosen side just at the two poles. All child and parent poles of each pure step are different since both leads are positive. The turns in (5) leave the last child untouched except at its left pole. Thus edge-disjoint step packets (no common step), joined by the straight prefixes, have independently available increments. Even a paid prefix between packets lies inside the preceding child and outside the next child except at their required contact. The values \(b_i-u_i\) at the starts of disjoint packets are distinct. In fact after step i the next maximum is strictly below \(b_i-u_i\); no maximum increases on descent.

**Arithmetic.** Set \(A_*=4096v\) and \(k_*=\lceil 256 A_* B^{2/3}\rceil\). Suppose \(k_*\) disjoint packets are present, and put \(r=\lfloor k_*/A_*\rfloor\). They cost at least one maximum unit per packet, so \(k_*\le B\) in this case. Use exactly \(k_*\) packets. After halving (5), each offers \(\{0,w_i-1,w_i\}\) with distinct \(w_i\in[B-3,2B)\).

* Use r of them for a unit change, obtaining an interval of width r and lower end at most \(2Br\).
* Bin the values of a further r packets into intervals of r consecutive integers. At most \(3B/r\) bins suffice. In each bin pair off the outside values moving inward. Use just one of the two \(w_i\)'s per pair, choosing the zero in the other packet. Each pair has change at most r, so extends the interval without a gap. A bin of size j contributes at least \(\lfloor j^2/4\rfloor\) of width by distinctness. By Cauchy–Schwarz the total new width is at least
\[
                         \frac14\left(\frac{r^3}{3B}-r\right)>2B .
\]
  The cost at the lower end is at most \(Br\), with any unused singleton set at zero.
* Every remaining packet can add its whole \(w_i\) by overlap. The upper end is now at least \((k_*-2r)(B-3)\ge k_* B/2\).

Thus in actual prices we have every even increment in an interval with lower endpoint at most \(6Br\) and upper endpoint at least \(k_* B\). If \(k_*>B\) no such family is possible and no arithmetic conclusion is needed.

## 5. Fresh offsets matched at two different levels

Take any list of disjoint packets on this chain. Designate every \((k_*+1)\)-st packet starting with the first. Between any two designated packets are at least \(k_*\) other packets, possibly including an intermediate designation. No simultaneous use of an intermediate mark is required.

At each designated i, use one restored bivalent in the unused side of its first step, with approach from the left pole of length \(a_i\le 2B\) as in §3. For
\[
                             Q=\lfloor k_* B/(64v)\rfloor
\]
we have an actual price \(c_i\) from this bivalent to z and a power \(D_i\) such that
\[
                      Q\le D_i-c_i\le 8vQ.                     \tag{6}
\]
We need this only if there are two or more designated packets. For D use price one and the first power at least \(Q+1\). For W let e be the lead and place its pole and \(Q+2\) fresh copies of the donor cyclically, joining successive poles by one edge at each interface. Every vertex is full, the ring is simple, and no internal cycle is dyadic. A forced dyadic goes through all pieces. Its cost minus the selected W price including the actual lead equals
\[
                 1-e+\sum_{j=1}^{Q+2}(1+\ell_j)
\]
for some donor prices \(1\le\ell_j\le v-1\). This proves (6).

For the order check at a particular mark, discard the open interiors of the unused sides at the first steps of \(k_*\) intervening packets elsewhere on the chain. Each contains at least \(B-1\) distinct bare sites. They are disjoint since later steps lie in the chosen side. None of these interiors contains any site of the tested W. A designation with the needed packets on just one side of it suffices. Their aggregate order \(k_*(B-1)\) exceeds \(v(Q+2)\). Hence the comparison is below N even if the tested restoration itself is extremely large. No copies are installed in the physical activation.

The powers in (6) lie below \((2M)^2\) by \(k_*\le B\le M\). Record at each designation the power and the bit
\[
                             f_i+a_i+c_i \pmod2 .
\]
There are \(O(J)\) records of different type. Two equal types at \(i<j\) are impossible. Indeed use the two approaches, their restored arms, and the straight left route between the designated positions with the \(k_*\) packet changes strictly between them. Keep the step at i straight and leave the unused side at j for its approach only. The segment **between the two restored bivalents** has straight length
\[
                       a_i+(f_j-f_i)+a_j\le5B.
\]
Its attainable progression has lower end at most \(5B+6Br\le 2Q\) and upper end at least \(k_*B\ge16vQ\). The first inequality uses \(r\le k_*/(4096v)\) and \(k_*\ge 256\cdot4096v\). Its parity is \(c_i+c_j\bmod2\). It therefore attains \((D_i-c_i)+(D_j-c_j)\), by (6). This closes the two arms into a genuine simple cycle of length \(2D_i\). Both sets of material meet z only at their terminal point, and all chosen turns occur strictly between the two mouths. This is why neither a parity constraint on the donor nor a bound on the W price by the bare scale B is necessary.

We conclude that **every** realized chain at this scale has at most
\[
                              O(vJ B^{2/3})                    \tag{7}
\]
disjoint packets, with an absolute implied constant.

## 6. Paying the whole decomposition

In each realization count as leaves both stops and splits with no nonbridge child. The latter must be paid, and \(w_U\ge1\) at every stop. By (3) the expected numbers of leaves and of paid nodes are \(O(w)\). The sum of child counts over all nodes with at least two children is at most twice the number of leaves by the rooted forest identity. Consequently all split steps other than pure steps have total expected count and total expected child count \(O(w)\). This includes branches that have many complementary pieces in series.

A split passes maximum price to its children except for its selected-side shortfall, at most \(T_U\), and the number of bridges on that side. That bridge count is at most
\[
                         3(a+1+k_U+6T_U)
\]
for \(a\) children. Thus all nonpure splits together cost \(O(w)\) in expectation by (3). The initial chain costs at most \(3(1+k+w)\) in bridges as it has at most w nonbridge roots. Stops cost at most \(100w\) in expectation. A pure step costs at most six in maximum price.

Choose a dyadic \(B_0\ge16\) to be fixed. Stop the accounting, but not the underlying sampling, on first reaching any block with \(b_U<B_0\). These first blocks form an antichain of expected total w-weight at most w by (2) applied down to this stopping line. Their expected maximum-price sum is at most \(B_0w\). Let N′ denote the total number of pure steps at maxima at least \(B_0\). We have
\[
                  b\le O(1+B_0w)+6\,\mathbf E N'.               \tag{8}
\]

Here is the frequency calculation for the unit lead in (5). In a fixed dyadic band \([B,2B)\) the realized nodes there form chains, because a split passes to child maxima of total at most its own, so at most one child can still have maximum at least B. The chain tops are incomparable and number at most \(b/B\). Divide each chain into runs of consecutive pure steps.

Call a pure step good if \(u_i=1\) and bad otherwise. If the preceding step in the same band was pure and bad, the current left pole has an incoming bivalent neighbor, the last interior site of that initial lead. This is a restored bivalent in F. If both new outgoing alternatives could give pure steps with left lead greater than one, they would give **two further distinct** restored bivalent neighbors at this pole. The alternatives' interiors are disjoint from one another and from the previous lead, and the marks are those of the original test. This contradicts [the three-incident rule](unbounded_group_strands.md#three-elementary-rules). Conditional on reaching the current block and all earlier choices, the probability that it gives a bad pure step is thus at most one half. If the block stops or is already a paid split the probability is zero. The choice is not conditioned on which child will remain in the band.

Sum over the bands \(B\ge B_0\). Let Z be the number of good pure steps there and R the number of pure runs, breaking also at band boundaries. The expected number of bad steps preceded on their run by another bad step is at most half the expected total bad count, by revealing the fair choice only after the preceding step. All other bad steps either start a run or follow good steps. Thus
\[
                  \mathbf E N'\le3\mathbf E Z+2\mathbf E R .
\]
By the chain top count and the expected count of nonpure steps,
\[
                  \mathbf E R=O(w+b/B_0).
\]
Every good step other than the two possible end positions of a run is the middle of a packet. Selecting nonoverlapping triples greedily from left to right gives \(Z\le3P_*+2R\), where \(P_*\) is the resulting number of disjoint packets. The same realized chain can use these packets across its different runs by the prefix argument of §4. Applying (7) on each chain and summing geometrically gives
\[
           P_*\le \sum_{B\ge B_0}\frac bB\,O(vJ B^{2/3})
                        =O\!\left(\frac{vJ b}{B_0^{1/3}}\right).
\]
Consequently (8) has the form
\[
             b \le O(1+B_0w)+O\!\left(\frac{vJ b}{B_0^{1/3}}\right).
\]
Choose the least dyadic \(B_0\) above a sufficiently large absolute constant times \((vJ)^3\), absorbing the last term. This proves (1), in fact \(b\le O(1+(vJ)^3(12h+k))\).

The comparisons are all made on separate realizations of the original graph. Randomness only averages the recursion cost. There is no assertion about two prescribed orders or apex choices being jointly usable. The bound still permits unbounded b when h grows and does not exclude a finite obstruction.

[Finite controls](check_folded_spread.py) and [receipt](check_folded_spread.txt) test the double turns with variable leads, disjoint concatenations, interval arithmetic, exact large threshold examples, phase matching and the fair-choice estimate. These are independent checks on steps in the argument, not an enumeration of admissible graphs.
