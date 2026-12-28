# Proper pair intervals at arbitrarily many contacts

**Finite theorem under the cited site-deficit estimates.** Let X be an ordinary full body below the [one-defect minimum](terminal_comparison.md#exact-reduction) N. Thus X is a finite simple dyadic-free 2-connected graph with distinct bivalent sites s,t and every other degree at least three. Suppose the s,t path menu has a gap
\[
       \text{some length }\le L,\quad
       \text{some length }\ge L+G,\quad
       \text{none strictly between},\qquad G\ge2L .
\]
Use positive integer cutoffs. Let S be the union of all simple s,t paths of length at most L.

Then some component Y of \(X-V(S)\) has two distinct contacts \(i,j\in V(S)\) whose **proper** path menu contains no full integer interval \([\ell,2\ell]\). Proper means that the open interior is nonempty and lies entirely in Y. The conclusion holds **in this very body**. It requires neither a minimal choice of low cutoff nor a passage to smaller order.

This extends [Vivian 349](https://github.com/EvanDashRust/Conjecture-Killers/blob/0a6588eaf8554c1e160e403e456ed9fddaf27920/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-349.md) and [350](https://github.com/EvanDashRust/Conjecture-Killers/blob/0a6588eaf8554c1e160e403e456ed9fddaf27920/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-350.md) to any number of contacts, arbitrary price scales, possibly overlapping passages within a region, and zero excess over doubling. No triangle inequalities are imposed. We use small offsets from powers, optimize a tree of **signed** charges, and split repeated visits to the tree before any physical cycle test. At two-edge cuts a region that supplies no partner along the bridge chain can pay for a missing block credit.

## A more general covering obstruction

Let S be a finite simple connected dyadic-free graph of order below N with two distinct sites s,t. Suppose its diameter is at most L, its circumference at most \(2L\) (zero for a tree), and every bridge separates s and t. Consider a nonempty family of regions. Each region Y offers a set \(T_Y\) of \(t_Y\ge2\) distinct contacts in S. For every pair in this set require an integer interval
\[
                      [\ell_{ij},2\ell_{ij}],\qquad \ell_{ij}\ge2L ,
\]
with prices for that region alone. Use the following conditions.

1. Keeping at most one pair from each region as a new edge on S, every simple circuit avoids the dyadics for every independent choice of offered prices, with unit edges on S. This includes two parallel edges. It suffices to have actual proper paths with disjoint open interiors **across** regions in a dyadic-free host. Inside one region, different pairs can use the very same sites.
2. Every vertex of S other than s and t has degree in S plus the number of regions listing it at least three.
3. For each vertex v in S, joining all surviving contacts of each region to each other makes \(S-v\) connected. This is a test of connectivity only. No simultaneous price claim on those complete graphs is required.

**These conditions are incompatible.** In particular one may choose just a subset of contacts from each region, omit whole regions or split one region into several disjoint resources, provided these three tests hold. The order test is on S alone.

## Applying the obstruction to the actual core

We recall the core properties from [Vivian 348](https://github.com/EvanDashRust/Conjecture-Killers/blob/0a6588eaf8554c1e160e403e456ed9fddaf27920/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-348.md) to check the threshold. For two distinct sites of S there are two disjoint flanks in S from s,t to those sites in some order of total length at most L. Use a common low witness when possible. Otherwise take one low path through each site and send half a unit along each flank to its indicated site. The combined load at every vertex is at most one, since neither target is on the other path. The two sources supply one unit each. Vertex splitting and integral minimum-cost flow give the required disjoint paths. A target at a source permits a trivial flank. Consequently any missing edge of S between its vertices would extend to a low path, impossible. Any proper excursion through Y extends to a path which cannot be low, so has excursion length at least G. Also the low witnesses give \(d_S(s,v)+d_S(v,t)\le L\) for every v, hence diameter at most L.

A high path wholly in S is impossible. Otherwise choose a shortest such path \(v_0,\ldots,v_n\), \(n\ge3L\), and put
\[
              \phi(i)=\max(0,\min(i,n-i)-(L-1)).
\]
Every excursion in S between \(v_i,v_j\), \(i<j\), internally off that path, has length at least the absolute potential difference. Indeed if its length c is less than \(j-i\), substitution gives a low path, so \(i+n-j+c\le L\), and both potentials vanish. Otherwise use the unit Lipschitz bound. A low witness through the midpoint, split at successive hits, would give \(2\phi(\lfloor n/2\rfloor)\le L\), impossible for \(n\ge3L\). Thus some outside region exists.

Every bridge of S separates s,t. Completing S by st gives a 2-connected graph if S has at least three sites, by following surviving parts of low witnesses after a deletion. A cycle of S admits disjoint approaches from s,t to different cycle sites, trimmed at first hits. They can be taken in S, since first visits start at both s,t and cannot use st. Closing with the longer arc gives circumference at most \(2L\).

Every component Y outside S has at least two distinct contacts by 2-connectivity of X. Any nonterminal in S already has two incidences there from a low witness, and either its whole star is present or it meets at least one region. Projecting paths in \(X-v\) for \(v\in S\) gives test 3. Thus if every proper pair supplied an interval as in the theorem, its lower endpoint would be at least \(G\ge2L\), and the family would pass the three tests. This proves the stated application once the covering obstruction is established.

## A test using at most one pair per region

For one pair $e=ij$ in region $Y$ write $\ell_e$ for its chosen lower endpoint, and $d_e,b_e$ for the shortest and longest simple path lengths between $i,j$ in $S$. If two regions have the same contact pair, their two intervals together would contain a dyadic, since the upper sum is twice the lower sum. This is one of the two-edge tests. Nor can a contact pair be adjacent in $S$, since adding one to that interval gives signed cost one, whereas a dyadic-free integer interval of minimum at least three has signed cost at least three. Indeed it starts at least one above the preceding power and ends at least one below twice that power. Thus there are no such repetitions or adjacencies, and in particular $S$ has more than two sites.

First choose any list using at most one pair per region and represent them by single edges on $S$. Every simple circuit using listed pairs has the independent price test by hypothesis 1.

For a single pair the interval $[\ell_e+y,2\ell_e+y]$ for a simple unit return of length $y$ lies strictly between consecutive powers $D_e,2D_e$. The power $D_e$ is independent of $y$. To see this, change between two simple paths in $S$ by following the target path past their common prefix to its first further hit on the old path. The hit is ahead on the old path by simplicity, and the substitution advances the common prefix. Each flip uses two arcs of a simple cycle of length at most $2L$ and changes the return length by at most $2L-2$. In contrast, consecutive allowable bands of return lengths have endpoint difference at least $\ell_e+2$, greater than $2L-2$. Define
\[
        r_e=D_e-\ell_e .
\]
The two strict endpoint tests, using integral lengths, give
\[
     1\le r_e<d_e\le L,\qquad
     b_e\le 2r_e-1,\qquad
     D_e\ge 2L+1.                                                       \tag{1}
\]
Indeed the upper test is $2\ell_e+y<2D_e$. These statements apply to every pair separately. In particular $d_e\ge3$.

For any simple circuit using a nonempty set $I$ of the listed edges and $y$ unit edges, the lower power $D$ satisfies
\[
               0<D-\sum_{e\in I}\ell_e<y.
\]
The first inequality follows from the upper sum $2\sum\ell_e+y<2D$, the second from the lower sum. The unit edges on the circuit form a forest. Extend it to a spanning tree of $S$. Deleting one used unit edge separates the tree, and some listed edge of the circuit crosses that cut by parity. Thus each used unit edge is on a tree route of one of the listed pairs. Consequently
\[
 y\le\sum_{e\in I}b_e<2\sum_{e\in I}r_e,\qquad
 \left|D-\sum_{e\in I}D_e\right|<\sum_{e\in I}r_e<|I|L .                    \tag{2}
\]
No bound by $L$ for an arbitrary simple path in $S$ has been assumed.

When $|I|\le3$, for **each** $e\in I$ we have
\[
                   \sum_{f\in I}r_f\ \le\
                   D_e-\ell_e+2(L-1)\ < D_e .
\]
This uses $\ell_e\ge2L$, so the error in (2) is strictly below the smallest involved power even for three visits. For $|I|=2$ the two $D_e$ must coincide, since the sum of distinct powers is at distance at least the smaller from every power. Then $D$ is their sum by (2).

As in [the connected exterior calculation](connected_exterior.md#power-arithmetic-for-one-two-and-three-links), no circuit in this list uses three or more listed edges. Otherwise take the least such number $k$. Removing the listed edges gives $k$ disjoint unit paths around the circuit, counting singleton sites. Join two of these when they have a connecting path in $S$ meeting the circuit only at its ends. This auxiliary graph is connected, by splitting walks at consecutive visits. Each adjacency splits the circuit into two simple circuits with positive listed-edge counts adding to $k$. At $k=3$, two distinct adjacencies give different two-edge pairs, so all three powers are equal. Three times their common value is at distance at least that value from every power, contradicting (2). At $k\ge4$ both split parts must have at most two listed edges by minimality. Then $k=4$ and every adjacency is opposite on the four paths, contradicting connectedness.

We conclude, for **every** list with at most one pair per region, that every circuit on the list using a pair satisfies
\[
                            y>\sum_{e\in I}r_e.                               \tag{3}
\]

Because this lower inequality is strict and there are at most two visits, define the **paid offset**
\[
                       c_e=r_e+\tfrac12 .
\]
The half unit uses the integer lower-end slack. For every circuit of the list and every tested pair individually we now have
\[
                 y\ge\sum_{e\in I}c_e,\qquad 2c_e\ge b_e+2.                   \tag{4}
\]
The first inequality need not be strict. This half-unit shift is what permits using intervals with zero excess on the pairs.

## A tree of signed charges

Fix one region, write $T$ for its contact set, $t=|T|$, and write $c_{ij}$ for the paid offsets just obtained. For $t=2$ use a single edge of charge $c_{12}$ and put $x_{12}=1$. For $t=3$ a star with arm charges $(c_{ij}+c_{ik}-c_{jk})/2$ at $i$, and $x_{ij}=1/2$ on all pairs, works. The charges at leaves may be negative.

In general the following linear program supplies the tree. Work on the complete graph of its contacts, with variables $x_{ij}\ge0$ for unordered pairs. Use $x(\partial A)$ for the sum across a cut. Minimize
\[
       \sum_{i<j} c_{ij}x_{ij}
       \quad\text{subject to}\quad
       x(\partial\{i\})=1\quad(i\in T),\qquad
       x(\partial A)\ge1\quad(\varnothing\ne A\subsetneq T).                   \tag{5}
\]
The feasible set is compact and nonempty, since $x_{ij}=1/(t-1)$ is feasible. Require only one inequality per nonsingleton cut with at least two sites on both shores, represented by the shore omitting a fixed root contact $o$. The remaining inequalities follow from the equalities. For $t\ge3$ the dual has free $\rho_i$ for singleton degrees and nonnegative $\lambda_A$ on the chosen nonsingleton cuts. It maximizes
\[
 \sum_i \rho_i+\sum_A\lambda_A
       \quad\text{subject to}\quad
 \rho_i+\rho_j+\sum_{A\text{ separating }i,j}\lambda_A\le c_{ij}.              \tag{6}
\]

Among optimal dual solutions minimize $\sum_A |A|(t-|A|)\lambda_A$. This is a linear minimum on a nonempty polyhedron with objective bounded below, so attained. Positive cuts are laminar. For intersecting incomparable $A,B$, move their lesser weight from both to $A\cap B,A\cup B$, adding to the corresponding leaf variable whenever a new cut is a singleton or its complement. Both regions are nonempty and omit $o$. Feasibility follows by the coordinatewise cut inequality
\[
  \mathbf1_{\partial(A\cap B)}+\mathbf1_{\partial(A\cup B)}
       \le\mathbf1_{\partial A}+\mathbf1_{\partial B}.
\]
The dual objective is unchanged, and the secondary objective decreases strictly since the coefficient drop before omitting singleton costs is $2|A-B||B-A|$.

Make a rooted tree of the positive sets under inclusion, with top node $T-\{o\}$ and all remaining singleton leaves attached to their smallest containing set. More explicitly, every positive set has its smallest strict containing set as parent, using the top node when necessary. Add leaf $o$ at the top. An internal edge entering $A$ from above has charge $\lambda_A$, and each leaf edge at $i$ has charge $\rho_i$. Every internal node has at least two children in the inclusion hierarchy, counting its singleton children, hence degree at least three after including the upper edge or leaf $o$. The tree paths have charges $q_{ij}$ equal to the left side of (6).

By duality and complementary slackness with an optimum of (5), the tree and pair weights have all four properties
\[
\begin{split}
 &q_{ij}\le c_{ij}\quad\text{for every pair},\qquad
        q_{ij}=c_{ij}\quad\text{if }x_{ij}>0,\\
 &\text{each tree edge is covered by the pair paths with total weight one},\\
 &x(\partial A)\ge1\quad(\varnothing\ne A\subsetneq T),\\
 &\text{all tree edges except possibly the leaf edges have nonnegative charge}.
\end{split}                                                                 \tag{7}
\]
For an internal edge, unit coverage follows because its dual weight is strictly positive. This is why only positive sets are retained. These properties also hold for the single-edge and three-leaf constructions.

## Topology

Form H from S and the separate trees, identifying their leaves with the prescribed contacts. Call the tree edges links. H is simple, since the only links with both ends in S come from two-contact regions and the repetitions and adjacencies were excluded above. H is 2-connected. After deleting a site of S, use test 3, replacing the connections in each region by tree paths. They avoid the deleted site since it could only be a leaf in that tree. Every surviving internal site still reaches a contact. After deleting an internal tree vertex each surviving branch has a leaf reaching S, which is connected. By test 2 and the internal degrees of the trees, the only possible bivalents of H are s,t.

No assertion that a two-edge cut of H separates s and t is required. We use only the ordering of bridges of S.

## A repeated tree need not lift

Put $a_f$ equal to the charge of link $f$, and use cost $-a_f$ on it. All unit edges cost one. We claim every simple circuit of $H$ has nonnegative signed cost.

With at most one traversal per tree, contract each used tree path to its indicated pair and apply (4) and (7). A circuit without any tree needs no comparison. Otherwise take a tree used $k\ge2$ times by a simple circuit. Its $k$ passages are vertex-disjoint leaf-to-leaf paths with $2k$ distinct terminals. In cyclic order the intervening parts of the circuit outside that tree run from the end of one passage to the start of the next. Close **each** of these $k$ parts separately by the unique path inside the tree between its endpoints. Each new circuit is simple. Its closing path has private open interior and all the intervening part lies outside the tree edges. Visits there to other contacts of the same region cause no collision because those contacts are leaves.

The total tree charge on the new paths is at least the old total. Indeed, the endpoints of the two matchings are the same, so the multiplicity on each tree edge has the same parity before and after, by counting endpoints on one side. The old multiplicity was zero or one. Thus it cannot decrease. All leaf multiplicities stay exactly fixed, and only those charges could be negative. This proves the comparison even if different new paths overlap. No two such new paths are used in the same descendant circuit.

The sum of signed costs on the new circuits is therefore at most the old signed cost. Each new circuit meets this tree just once, and the number of visits to other trees cannot increase on any one new circuit. Induction, for example on the number of trees visited more than once, proves the claim. All actual uses of (3) are on separate simple cycles with at most one passage per region. There is no assertion of a simultaneous physical routing of the old repeated tree.

## Dual payment

Let $R=\sum_f a_f$ over all links. By the signed-cost argument of [component offsets](component_offsets.md#two-comparisons-on-the-same-sum), there are nonnegative weights of total $\Lambda\ge R$ on cuts containing exactly one link, with load at most one on each core edge. Indeed use the absolute-cost minimum parity join consisting of the links with $a_f>0$ and its odd-cut dual. Each positive dual cut crosses precisely one such link. Subtracting $\sum_{a_f<0}|a_f|$ discards the need to count cuts hitting any further link. Zero-cost links have zero dual load. This step permits arbitrary real signed charges and no order comparison on $H$.

For the upper comparison put $B=\sum_{Y}\sum_{i<j} x^Y_{ij} b^Y_{ij}$, where $b^Y_{ij}$ denotes the maximum length of a simple path in $S$ for that contact pair. By (7) and (4),
\[
     2R=2\sum_{Y,i<j}x^Y_{ij}q^Y_{ij}
        =2\sum_{Y,i<j}x^Y_{ij}c^Y_{ij}
        \ \ge\ B+\sum_Y t_Y .                                                 \tag{8}
\]
Each region contributes total pair weight $t_Y/2$. This use of the individual maxima is a numerical sum of separate tests.

Decompose the core into blocks, counting a bridge as a block. A root of a branch of $S-E(K)$ at a nonbridge block $K$ is called an exit if its branch contains a contact. Any nontrivial branch must contain a contact by 2-connectivity of $H$. Moreover each exit has **at least unit weight** of tested pairs joining its branch to the others. Indeed there must be a region whose contact set meets both sides, otherwise this branch is detached by deleting its root. For a singleton branch the assertion follows from the existence of another contact in the region at that exit. Apply the all-cuts constraint of (5) to the crossing region. This also gives at least two exits. The corresponding argument across a bridge uses that it is not a bridge in $H$, so each core bridge contributes at least one to $B$.

Now the [nonbridge calculation](component_offsets.md#loads-in-the-light-blocks) applies with these real-valued pair weights. At three or more exits the contribution $B_K$ to $B$ is at least $2\Lambda_K$, twice the retained cut weight splitting its exits. To recall the calculation, average the bound for a pair through a third exit using weights proportional to the exit loads with one subtracted at each of the two used exits. If the two sides of a split have loads $v\le w$ and crossing pair weight $c$, its coefficient is $(2vw-2c)/(v+w-2)\ge2$ since $c\le v,\ v\ge1,\ w\ge2$. A shortest distance pays all the separating weights between its ends. At two exits the genuine [site comparison](site_deficit.md) gives
\[
                    B_K\ge 2\Lambda_K+1-\lfloor3g_K/2\rfloor ,
\]
where $g_K$ counts the marks $s,t$ at nonexit sites. Every nonexit has its full star within $K$, with degree at least three there except for this possible deficiency. The graph tested here is a subgraph of the real $S$, of order below $N$.

## Exceptional bridge count

Call a bridge of $S$ exceptional if it forms a cut of size two with one link. Let $b$ count all bridges of $S$ and $b_*$ the exceptional ones. A retained cut splitting no exits of any block can be rounded by putting every nonexit site on the side of its exits. No bridge or link changes sides. At least one bridge must now cross, and if just one does it must be exceptional. Thus as in (8) of [component offsets](component_offsets.md#cuts-of-size-two-and-the-marker),
\[
                    2\Lambda\le 2\sum_K\Lambda_K+b+b_* .                       \tag{9}
\]
Here $K$ runs over the nonbridge blocks of $S$.

Order the bridges along the s,t chain of S. This contains every bridge by assumption. Call a region active in this paragraph if its contact set is split by an exceptional bridge. At an exceptional bridge exactly one region's contacts are split. Indeed its partner link splits its own tree into two parts, each containing a contact. A second split region would require another crossing link. The partner is unique because distinct edges of a tree with no bivalent internal vertex induce distinct unordered leaf splits. Conversely the unit shores determine the split, and the two components of that tree must be placed on their respective sides.

Write \(p_*\) for the number of **different** partner links. Along the ordered exceptional bridges the subsets of each region's contacts on the s side increase by inclusion. The nontrivial splits for a given region therefore occur consecutively in this list and there are at most \(t_Y-1\) distinct such splits. Each partner occurs in a single run, since two nonempty complementary subsets cannot be nested. Thus
\[
                   p_*\le\sum_{Y\ {\rm active}}(t_Y-1).
\]

There are \(b_*-p_*\) pairs of adjacent exceptional bridges with the same partner. For each such pair consider the intervening vertices of S, belonging to the later s shore but not the earlier one. These sets are nonempty, mutually disjoint and avoid both marks.

* If the intervening set has a contact, the partner region supplies none there since its s-side subset is unchanged. Any other region with a contact there must move **entirely** across these two positions, since it is unsplit at either one. All its contacts are in the intervening set, and no exceptional bridge occurs between the two. It is therefore inactive. Charge one such region. No inactive region can be used twice.
* Otherwise this set supplies an unmarked two-exit nonbridge block. Indeed it is connected, with only the two bridges leading out, and all its sites are full. A single site would be bivalent. If both bridges used the same internal attachment in a larger set, that site would be a cutvertex of H. No branch can hang off the block chain between the two attachments, since such a branch would have no contact and would be behind one site. A chain consisting only of bare bridge edges is impossible by fullness. Any nonbridge block on the chain has precisely the two exits along the chain, with both exterior directions leading to contacts of the split region. It gives an extra unit in the two-exit bound. All blocks thus used are different.

Write a for the number of inactive regions. In particular
\[
          p_*+a\le \sum_Y(t_Y-1),\qquad
          \text{extra units}\ \ge b_*-p_*-a .                            \tag{10}
\]
If no block contains both marks off its exits, (9) and (10), together with the unit load on each bridge in B, imply
\[
                 2R\le 2\Lambda\le B+p_*+a<B+\sum_Y t_Y ,
\]
contrary to (8).

If a block contains both marks off its exits, there are no bridges of S since every such bridge would have to separate these marks. The single possible block deficit gives \(2\Lambda\le B+2\), again impossible unless \(\sum_Y t_Y=2\). In this last case the one region has a single pair. In S with these two contacts as terminals, the total deficit is at most two. A contact loses one link but has terminal target two. Each of s,t pays at most one, even if it is a contact. Apply [site deficit](site_deficit.md) to S with that pair as terminals. It gives \(b_e\ge2d_e-2\), whereas (1) gives \(b_e\le2d_e-3\). This finishes the proof.

## What remains

For each outside component draw a graph on its contacts by joining just the pairs with a proper interval \([\ell,2\ell]\). Even choosing one clique per component, allowing omission, cannot both cover the nonterminal bivalents of S and connect the sides of all its articulation points after deletion. One cannot infer the requisite cliques from interval availability on ordinary two-port bodies. A proper pair test in a multi-contact component excludes other contacts and may lose their incident edges. This is the remaining issue for this particular gap test. It does not follow that every terminal gap in an arbitrary finite minimum occurs at the required scale.

## Finite adversarial controls

Run `python -B check_proper_pair_trees.py` and compare the [receipt](check_proper_pair_trees.txt). The code solves (5)–(6) by rational simplex with a lexicographic secondary objective, independently checks primal and dual feasibility and equality, and realizes the support as a tree. The 76 sampled matrices include 55 with negative leaf weights and 75 with fractional pair weights. Every legal disjoint matching and every re-pairing on its used leaves were compared on these samples. A separate test splits 3,840 oriented repeated-region words and checks conservation of their intervening pieces. In a four-leaf control the optimizing cut-constrained value is 31 versus 25 without the cut inequalities. Reversing the disjoint-to-overlapping replacement in that example decreases the total charge, showing why the original disjointness check matters.

For 1,800 synthetic lists on path cores the script tests 28,504 actual simple circuit masks. Among them 186 attain equality in the half-unit lower test on a passing one- or two-pair circuit. Eleven longer circuits pass considered separately. None belongs to a list in which every circuit passes. The nontriangular control uses three contacts at positions $8,0,16$ with $r_{01}=r_{02}=5,\ r_{12}=12$, and powers $128,128,512$. Both the large-price triangle test and nonnegativity of the first leaf fail despite the three individual band tests.

These are controls of specific proof steps. The path and tree examples are not claimed as genuine low cores of full physical bodies. The [two-terminal loss estimates](site_deficit.md) have their own earlier computer-assisted dependencies.

The [independent bridge and scale check](check_pair_bridge_gaps.py) with its [receipt](check_pair_bridge_gaps.txt) covers 298,136 ordered lists, including 12,522 for which simply counting the distinct partners would leave an unpaid gap. It allows arbitrary sublists of bridges splitting just one region. The other test uses the largest admissible offset at each individual power in 17,554 two- and three-power lists. Of these, 2,873 have a power at most \(3L\), testing the \(2L\) threshold beyond the immediate three-term error bound. The controls do not test the general linear programming or limiting theorems.
