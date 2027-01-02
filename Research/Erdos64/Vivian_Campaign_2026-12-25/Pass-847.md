# Pass 847 — repeated-tip reversals: exact three-record components and uniform price pressure

**New result.** The repeated-tip obstruction from Pass 846 is eliminated at zero reversal savings, without either a matching assumption or a weak monotonicity assumption on the initial pair of rails. The key is a genuine four-ear path with one zero-length retained rail interval, not a contraction of two different vertices. Certified local turn prices then remove the duplicated-endpoint arithmetic exception. We also give a positive-headroom alternative with an explicit high-incidence payment. The global near-saturation extraction and the unrestricted Erdős #64 ceiling remain open.

We use Mabel II's [four-ear physical argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/5e27b389490b703700a482e9585c55f6b08379ea/Research/Erdos64/work/mabel_ii/expansion/inversion_four.md), [finite robust flux theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/5e27b389490b703700a482e9585c55f6b08379ea/Research/Erdos64/work/mabel_ii/expansion/inversion_holes.md), and [logarithmic refinement](https://github.com/EvanDashRust/Conjecture-Killers/blob/5e27b389490b703700a482e9585c55f6b08379ea/Research/Erdos64/work/mabel_ii/expansion/inversion_log.md).

## 1. Setup and inversion components with shared tips

Let Q be a true longest simple terminal path in a finite simple dyadic-free graph. Take two disjoint physical rail intervals along Q, both oriented toward their intervening middle. The records are distinct physical ears, with powered prices p_i including 1 and 2, connecting the two rails. Their open supports are pairwise disjoint and entirely off Q. No repeated physical edge is allowed: in particular a direct chord cannot be recorded twice. Actual tips may repeat without any multiplicity bound. Write x_i,y_i for the two integer rail coordinates.

Call a pair a strict inversion if x_i<x_j and y_i>y_j. Its exact two-ear reversal saving is
$$
 s_{ij}=x_j-x_i+y_i-y_j-p_i-p_j\ge0.
$$
The inequality follows from longestness, since the four tips of such a pair are different. In this section every strict inversion has saving zero.

There is no strictly decreasing triple, by the identity adding the successive savings and twice the middle price. Hence each nonisolated record is either always the U (earlier x, later y) side or always the D side of its inversions. In a connected nontrivial inversion component there is a common number t satisfying
$$
 x_i-y_i+p_i=t\quad(i\in U),\qquad
 x_j-y_j-p_j=t\quad(j\in D).
$$
This follows along every inversion edge and then by connectivity.

**Same-type tips cannot coincide.** If two U records, or two D records, have the same x or the same y, their other-coordinate separation is exactly the absolute price difference. Their two private ears and the corresponding rail interval make a simple cycle of price 2 max(p_i,p_j). If both prices are 1 and both tips coincide this would duplicate a physical chord, excluded; every other case is a forbidden dyadic cycle. This also excludes coincident two tips within one type. Every inversion vertex therefore has at most two neighbors: three inversion neighbors are all of the opposite type and together with their center would give four distinct physical tips on each rail, exactly the connected four-record configuration forbidden by Mabel.

**Claim: every inversion component has at most three records, even with shared actual tips.** With degree at most two, a larger connected component would contain an induced four-record path or cycle. For a four-cycle all cross-type pairs are strict inversions and same-type tips are distinct, so all eight tips are different. Mabel excludes this. For a path of four vertices with order U1-D1-U2-D2, only the two opposite-type nonadjacent ends U1,D2 can possibly share a physical tip. If all tips are distinct Mabel again excludes it.

Suppose instead these ends share x. The two strict edges at the ends imply x_U2<x_U1=x_D2<x_D1; precisely the middle two source ranks are tied. The common t formula gives y_U1-y_D2=p_U1+p_D2>0, so they do not share a target. Break this one tie by ordering U1 before D2. This produces a **formal** fourth inversion of zero saving: its source separation is zero and its target separation exactly the price sum. The four-record strict rank permutation after this tie order is 3412 (the complete bipartite K2,2 inversion graph on the four ranks). If the ends instead share y, the analogous reversed target order gives the same rank permutation, with the target middle ranks tied.

For 3412 the actual Mabel route from X1 to Y1 is
$$
 X_1\ \stackrel{\rm ear}{\to}\ Y_3\ \stackrel{Q}{\to}\ Y_2\
 \stackrel{\rm ear}{\to}\ X_4\ \stackrel{\rm middle}{\to}\ Y_4\
 \stackrel{\rm ear}{\to}\ X_2\ \stackrel{Q}{\to}\ X_3\
 \stackrel{\rm ear}{\to}\ Y_1 .
$$
If X2=X3 or Y2=Y3, this very retained rail interval has zero length. Treat its two adjacent occurrences as one actual vertex; nothing else is identified. Every other selected tip is different and every nonzero rail interval and open ear support is disjoint from the others. Thus this is still one simple physical terminal path, including the original flanks. With a=x3−x2, b=y3−y2, the saving identity is the same Mabel identity \(s_{13}+s_{24}-2a-2b=-2a-2b<0\), since exactly one of a,b is zero and the other is positive. This contradicts longestness. The four-record shared-tip exception is therefore impossible. No virtual path through a vertex twice was used.

This argument specifically uses powered prices for the same-type coincidence test. It does not assert this conclusion for arbitrary weighted arms.

## 2. Physical order and the hole payment

For combinatorial rank orders, sort all records by (x,y,id) and by (y,x,id), using the same id tie-break for coincident two tips. These permutations invert exactly the strict inversions. Each inversion component occupies a consecutive rank interval in both orders, in the same component order: a rank between the endpoints of an inversion is adjacent to at least one of its ends, and connectivity joins the resulting rank intervals. Components are thus weakly ordered in the actual coordinates, and physical hulls can meet only at their boundary sites. Every two or three records within a nontrivial component have distinct x and distinct y: opposite types in such a component are adjacent, and same-type distinctness was proved above.

Write n=n1+n2 for the combined sites in the two actual rails, m for the record count, and h for the number of actual rail sites with no incident ear in the list. Consider a component of k records and the sum d of its two physical coordinate spans. Its two hulls have d+2 sites, k different tips on each. Any internal site of a hull missed by the component cannot be a tip of another component, because components are weakly ordered, and holes of this kind are distinct across components.

For an inversion pair, d=p+q and 2(p+q) is a physical two-ear cycle. The two powers must differ; hence d≥3, and the hulls have at least one hole. For a triple, d≥4. If d>4 its hulls again contain a hole. Thus every nontrivial component other than a tight triple can be discarded at an aggregate cost of at most 3h records. A tight triple has precisely three consecutive physical positions per rail, d=4, with no internal hole. By Mabel's three-record powered analysis (or the two zero-saving equations and the square exclusion), its relative ranks are 312 or 231 and its prices respectively (1,2,2) or (2,2,1). Its genuine turn lengths at **both** ends contain 3,5,7.

This is a real hole charge, not a bound on repeated tips. Repetitions between neighboring components are retained.

## 3. Certified endpoint packing now works across inversion blocks

Fix integer M≥7. Discard the non-tight components from §2 and discard singleton records of price greater than M. Call the remaining objects blocks: each is a powered singleton (p≤M) or a tight triple. For each block let z^- and z^+ be the sums of its two minimal and two maximal actual rail coordinates. A left turn is a simple path from the two minima inside its block rails and private ears; a right turn uses its two maxima. Select both sides' price lists as follows: \(\{p\}\) for a singleton and \(\{3,5,7\}\) for a triple. These are actual paths of price at most M, not assumed simultaneous paths.

For a right turn r of block A and a left turn l of a later block B, the intervening two straight rail pieces and the two turns give a physical simple cycle of price
$$
 (z^-_B+l)-(z^+_A-r).
$$
Indeed different hulls are disjoint except possibly their shared boundary tips. If they share a tip on one rail the intervening piece has length zero, and if they share tips on both rails the distinct turns directly close. In both cases no vertex is repeated except the closure, and a two-edge cycle cannot occur in the simple physical graph.

Associate to each block A the lists
$$
 L_A=\{z^+_A-r\},\qquad R_A=\{z^-_A+l\}.
$$
Each chosen entry has a mate in the other list of its own block with positive dyadic difference R−L, allowing 2 for a price-one singleton. For singleton this is 2p. For the triple, d=4 and the value l+r−4 at pairs (3,5),(5,3),(5,7),(7,5) certifies all six entries by 4 or 8. All entries are distinct within each of the two lists of an individual block.

Now different blocks cannot give the same L entry: for earlier A and later B with L_A=L_B, use a certified mate R_B, giving a forbidden physical cross-block cycle (or impossible two-edge cycle). Similarly different R entries cannot coincide, using a mate L_A. Let D be the least power strictly greater than 2M, so D≤4M. The global lists of L entries and R entries shifted by −D are disjoint: if R_B−L_A=D, B must be strictly later than A, since for B no later than A, z^-_B≤z^+_A and the difference is ≤2M. The resulting physical cycle is again impossible.

Normalize rail coordinates to start at zero separately. All L and shifted R entries are in [1−D,n−3]. Each retained physical record contributes one entry to each list, counting three for each tight triple. Consequently
$$
 \boxed{2m_{\rm retained}\le n+4M.}
$$
This is the repeated-tip counterpart of the monotone endpoint estimate of Pass 846; it permits the remaining strict zero-saving reversal blocks instead of quietly treating all records as monotone.

## 4. Uniform mean bound without an inversion or multiplicity-free premise

Fix A≥1 and use C=C_(2A), S0 as the finite constants of Mabel's robust two-rail matching theorem at mean 2A and W=0. Put \(M=\max(7,\lceil1000A(C+1)\rceil)\), \(K=1000(C+1)(M+1)\). In the setup of §1,
$$
 \boxed{m\ge K(1+h),\quad S\ge\max(M,S_0)
 \quad\Longrightarrow\quad\sum_i\min(p_i,S)>Am.}
$$
In particular the mean is at least an absolute constant times \(\log(2+\min(S,m/(1+h)))\), using the exponential finite thresholds of Mabel's logarithmic theorem, and the unit bound for bounded logarithm.

Proof: if the sum is ≤Am, at most Am/M records have price>M. The hole and price omissions in §3 now give
$$
 2m\le n+4M+6h+2Am/M.
$$
The total incidence excess relative to the covered tips is \(e=2m-(n-h)\), so \(e\le7h+4M+2Am/M\). It is an integer ≥0. Apply Pass 846's greedy incidence repair to the *original* record list: at each step remove a record incident to a tip of multiplicity at least two until a true matching remains. Each deletion reduces e by at least one. The resulting matching has m'≥m−e and h'≤h+e, with every remaining inversion still zero. By our constants m'>m/2 and \(C(1+h')<m-e\). Mabel's matching theorem gives a truncated sum >2Am'>Am, a contradiction. The matching extraction does not require all turn paths to be simultaneously usable.

## 5. A bounded-headroom charge by actual high incidence

There is also a useful alternative when strict inversions may have positive savings, but all such savings belong to [0,W], and the terminal saving gap is (W,H), H>2W. No maximum incidence assumption is needed for the following dichotomy. Fix a cutoff M, remove records with prices>M. In this bounded-price list let \(\Delta_M\) be the largest number of distinct records incident to any single rail site.

Use Mabel's greedy [positive inversion box argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/5e27b389490b703700a482e9585c55f6b08379ea/Research/Erdos64/work/mabel_ii/expansion/inversion_holes.md#2-pay-all-positive-inversions-by-one-headroom-allowance). The selection of disjoint closed boxes and proof that they have the same order on both rails require distinct tips only for **the two records of a strict inversion and for disjoint selected boxes**; both conditions hold even with repeated other tips. The outer-inversion contradiction uses four records from two boxes disjoint in both rails. Thus the selected boxes still act simultaneously, their total saving at most W. Their summed two-rail span is at most (2M+1)W. Every discarded positive inversion meets a selected box on one rail and its span is no larger than that box's span. Mark the expanded site intervals of both rails for every selected box. Their total number of marked physical sites is at most 8(2M+1)W. Every record involved in any positive inversion has at least one marked actual tip. Remove all records incident to the marked sites, paying at most \(8(2M+1)W\Delta_M\) records, leaving strict inversions all zero. In contrast to a matching one cannot charge a single record per marked site without this incidence payment.

Taking C and S0 now from the zero-reversal arbitrary-multiplicity theorem of §4 at mean 2A, set \(M=\max(7,\lceil1000A(C+1)\rceil)\), \(K'=1000(C+1)(M+1)\). For general headroom,
$$
 \boxed{m\ge K'(1+h+(1+\Delta_M)W),\quad S\ge\max(M,S_0)
 \ \Longrightarrow\ \sum_i\min(p_i,S)>Am.}
$$
Indeed under total ≤Am, the price and marked deletions cost \(e_0\le Am/M+24(M+1)W\Delta_M\). The remaining list has at least m−e0 records and at most h+2e0 holes; \(C(1+h+2e_0)<m-e_0\) and \(m-e_0>m/2\) follow directly from the declared constants. It satisfies §4 at 2A, contradiction.

In particular, for a proposed cheaply covered pair of rails with negligible hole fraction and sublinear W, **if positive reversals prevent the zero theorem, then some actual tip must receive many distinct bounded-price private ears**, with \(\Delta_M W\) at least a fixed positive fraction of m (at sufficiently large m and cutoff). If W=0 the incidence term vanishes. This pinpoints the cost instead of assuming bounded degree. It does not yet eliminate the high-incidence branch.

## 6. Physical significance

In a thin completed ball, if one tip of every record is at depth at most R−S, its truncated initial open path sites are disjoint physical vertices inside the ball. Thus cheap saturated strips of this kind cannot survive at W=0 even with repeated endpoints and actual inversions; positive headroom requires the marked high-incidence escape above. The step from an arbitrary true near-linear ball or dominant series receiver to such a dense actual arm list has not been proved. No uniform unrestricted radial expansion, series-class ceiling or solution of Erdős #64 is claimed. This pass uses exact shortest geometry, simple path comparisons and Mabel's finite two-rail theorem, not a quantitative input affected by the Pass 804 audit.

[Controls](check_pass847.js) and [receipt](check_pass847.txt) verify tied-tip 3412 physical paths with actual private ear interiors, tight triple turn menus and local certificates, the packing of block endpoint lists even when adjacent blocks share boundary tips, and the zero-reversal threshold arithmetic. The saved code is not a graph census.
