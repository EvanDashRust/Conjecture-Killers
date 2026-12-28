# Pass 384 — Bounded logical path span through general high-arm contact banks

28 December 2026 UTC. Written geometric restriction with independent numerical checks and an exact finite automaton. Pass 383 treated tight one-active repeated arms. This pass allows non-tight missing-power intervals and multiple active slots, provided the two collars outside one distinguished slot have bounded chosen price. It gives a uniform bound on the logical path span of two types of real contact banks, independent of the number of parallel arms, maximum degree, or full relative gaps. Unlike a size estimate on just one price, this is a genuine conditional **circumference/long-path restriction** in the projected region. It does not yet bound the global largest logical circumference M.

## 1. Parallel arms with bounded chosen collars

Use actual private logical paths between the same distinct labels u,v, with open supports mutually disjoint, as in [Pass 381](Pass-381.md). Each of the m arms uses at most k logical slots; its chosen independent interval misses powers with a common preceding power P:

    [P+s_i, 2P-delta_i],   s_i>=1, delta_i>=1.

The signed cost is 2s_i+delta_i<=k. As in the first ordinary singleton failure geometry, the chosen intervals are units for bare slots and weak intervals [l,2l+1] for nonbare slots. For each arm choose one distinguished slot so that the total chosen **upper** price of the other slots is at most H. Do not assume their true maxima are bounded by H. There may be nonbare slots in the collars themselves. In the one-active case of Passes 381–383, H<=k-1 automatically.

An internal foot has an end designation given by which side of the distinguished slot it lies on. The section of that collar between the end label and the foot offers a chosen interval [a,A], with 0<a<=A<=H. The remainder of the arm offers [P+s_i-a, 2P-delta_i-A]. If a foot were on both sides the distinguished slot would have no two distinct ends; here all logical slots have distinct ends and every foot is on exactly one side. Two feet in the same arm's same collar connect via a real segment of chosen lower price at most H (zero if identical). Two feet in opposite collars connect through the actual internal part of the arm; its selected lower is P+s_i-a-b and its selected upper 2P-delta_i-A-B', where [b,B'] is the other collar prefix. Thus the opposite turn offers an interval with lower in [P-2H,P+k] and upper at least 2P-k-2H.

Fix an integer B>=max(k,H,1) and P>1000B^2. For the short-interval-bank application below B will instead be a specified larger integer depending on the short logical length cutoff. The scale inequality is with B, **not** with the logical order n.

## 2. Full actual price windows without a gap hypothesis

Let two feet on different arms be joined by a simple physical logical ear avoiding those two arms, the labels, and some third reference arm T. The ear may use intermediate arms' physical anchors or slots, if it avoids these three specified arms and has a genuinely simple lift. At any actual ear price q hold its realization fixed, and apply the four independent circuits of Pass 381. We need only the following central portions of the forbidden bands; precise endpoints can be sharper depending on the six arm defect parameters.

**Same end.** Write [a,A] and [b,B'] for the prefixes to the feet. The mixed circuit using the first prefix, the second long suffix, and reference T has lower and upper (before adding q)

    2P+s_B+s_T+a-b,       4P-delta_B-delta_T+A-B'.

Here s_B and delta_B refer to the second arm, not the constant B. Each residual has absolute value at most 3B. In particular q in [3B,2P-3B] forces the interval to contain 4P. Thus

    same-end ear: no true price in [3B, 2P-3B].         (1)

**Opposite ends.** Measure [a,A] from u on the first arm and [b,B'] from v on the second arm. The short and long mixed circuits have respective bases

    [P+s_T+a+b, 2P-delta_T+A+B'],
    [3P+s_A+s_B+s_T-a-b, 6P-delta_A-delta_B-delta_T-A-B'].

The long circuit reaches 4P whenever q is a positive integer at most P-3B. The short circuit reaches 4P on [2P+B,3P-3B], and the long one reaches 8P on [2P+5B,5P-3B]. These last two ranges overlap for the stated P. Consequently

    opposite-end ear: no true price <=P-3B,
                       nor in [2P+5B,5P-3B].            (2)

All inequalities here use actual physical intervals supplied by separately private arms and a fixed actual realization of the ear. No gap bound, no bound on the logical length of the ear, and no weak interval requirement on the ear itself is needed. In particular any ear of actual price <=B is same-end, and any ear of actual price in [P-B,P+B] is opposite-end. This extends the full-price idea of Pass 383 past tight, entirely bare collars.

## 3. The contact projection and exact lifts

Take a bank of genuine simple logical ears between feet of different arms, whose open supports are outside the whole family and mutually disjoint, avoiding u,v. More than one ear may join the same pair. Define a multigraph on the arms, each ear recording an edge and the two actual foot sites. It is an accounting projection, not a physical graph on which minimum-order comparison is asserted.

A simple path of this projection uses distinct arm vertices, so its ears can be joined at intermediate arms by the actual segments between their feet. These joins are private and mutually disjoint because each arm is visited only once. The resulting route is a simple real cross ear of the physical graph between its two endpoint arms. It misses those endpoint arms except at its feet; intermediate arms may be traversed, but the route misses every other arm. If a spare arm exists outside this projected path, it supplies the independent reference required in (1)–(2). The selected prices of the ears and joins can be used independently in this one lifted route.

Call a projection edge cheap whenever its chosen fixed actual price is <=B. Then it is same-end by (2). A same-collar turn has a chosen actual price <=B. A run of 6B consecutive cheap edges with only same-collar turns therefore lifts to a same-end ear with actual price between 6B and 12B^2. This lies in the forbidden band (1), provided there is one spare arm. Hence such a run is impossible whenever m>6B+1. In all results below, if m<=36B+2 the simple-path length bound follows directly from the vertex count; otherwise there is always a spare arm for this run and the bounded subpaths used in the proofs.

## 4. Fixed-price bank: at most four flips on any arm-simple path

For this first bank each ear offers a designated actual price, either cheap <=B or near P in [P-B,P+B]. We use these prices without requiring intervals around them. A near-P ear is opposite-end by (1); let h_j in {0,1} mark whether the j-th ear flips end designation. Set t_j in {0,1} to mark whether the turn at the next intermediate arm flips end designation. Count h_j and t_j as genuine flips, even when t_j comes from passing through the distinguished slot within an arm. A contiguous subpath made of ears j through l has flip count

    h_j+t_j+h_{j+1}+...+t_{l-1}+h_l.

We first rule out every subpath with exactly three flips and with distinct arms. Such a subpath has at most three high ears and at most four runs of cheap ears joined without a flip. Since there is no 6B cheap same-collar run, it has length at most 4(6B-1)+3=24B-1 edges. There is a spare reference. It lifts to a route between opposite ends. Its designated price Q satisfies

    3P-6B <= Q <= 3P+6B+2B*(24B-1).

Indeed each high ear is within B of P, each opposite turn within 2B of P, and every cheap ear and same-collar turn costs at most B. This entire range lies in the forbidden opposite band [2P+5B,5P-3B] of (2). Therefore no such three-flip subpath exists.

### Exact finite-state step

The following elementary binary-word statement is useful because an arm can be traversed end-to-end, so simply counting high ears would miss genuine turns.

If a word of ear bits h_j and intervening turn bits t_j has no contiguous **whole-ear** subword of flip count exactly three, then the total flip count is at most four.

Here is a complete eight-state check. Let p be total flips up to the previous ear end and keep a four-bit mask b whose bit i records the existence of an ear start at count p-i, i=0..3. Before the first ear p=0,b=0 and the initial turn is forced zero. For the next turn t and ear h insert its start and shift to its endpoint:

    p' = p+t+h,
    b' = ((((b << t) & 15) | 1) << h) & 15.

If bit three of b' is set, a contiguous whole-ear subword of count three ends here and the word is excluded. Larger offsets can be dropped because sums are nondecreasing. The reachable (p,b) pairs after at least one accepted ear are precisely

    (0,1);
    (1,2), (1,3);
    (2,5), (2,6), (2,7);
    (4,6), (4,7).

The set is closed under all allowed transitions (each t,h is zero or one). Initial possibilities are (0,1),(1,2); none of the eight states has an accepting transition with p'>4. This proves the claim for arbitrarily long words, not just a finite-prefix search. The supplied control independently performs closure and checks the explicit state list.

Consequently the projected path has at most four high ears and at most five cheap runs (opposite turns can also split these runs but use up the same total flip budget). It has at most 5(6B-1)+4=30B-1 edges. Taking account of the trivial small-family case, we obtain the uniform bound

    every simple path in the fixed-price projection has <=36B+1 edges.       (3)

This conclusion permits arbitrary logical ear lengths. The restriction is on their selected actual prices and private supports, not on their full menus. It uses neither the tight exact-P matching nor the relative-gap price control.

## 5. Wide-interval bank: both high phases and internal turns

There is a stronger version whenever each ear supplies a chosen interval. It handles the same-end expensive phase near 2P as well. Use these types:

* A cheap ear of chosen lower price <=B, used at that fixed price. It is same-end.
* A high ear of mass r=1 or 2, with a chosen actual interval [c,U] satisfying |c-rP|<=B and U>=2rP-3B. Its ends are opposite for r=1 and the same end for r=2.

An opposite turn along an arm is itself of mass 1 by Section 1 (its selected lower differs from P by at most 2B and its upper is at least 2P-3B). A same-collar turn is used at a fixed actual cost <=B. Endpoint orientation changes precisely when the high mass is odd.

Suppose any arm-simple projected path accumulates high mass at least three (summing both high ears and opposite turns). Truncate at the end of the **first ear** for which accumulated mass is at least three. The preceding ear endpoint has mass at most two, and appending one ear and turn adds at most three, so the truncated path has mass r in {3,4,5}. It has at most five high ears, and at most six cheap runs with only same-collar turns. Each such run is bounded as in Section 3, so total length is at most 6(6B-1)+5=36B-1 edges. If m>36B+2 this path has a spare reference arm.

The independently summed actual interval of the lifted route has lower at most rP+10B+2B*(36B-1), and upper at least 2rP-15B. The "10B" and "15B" pay respectively for up to five positive-mass terms, allowing two B lower error and three B upper error per term. All other terms are fixed cheap costs, each at most B, which can only increase the upper endpoint. There is no computation of a true maximum here: these are actual selected intervals.

Now use one mixed circuit, choosing the reference and the indicated long/short endpoint arms:
* r=3, opposite ends: the long mixed base is [3P+O(B),6P-O(B)].
* r=4, same ends: either mixed base is [2P+O(B),4P-O(B)].
* r=5, opposite ends: the short mixed base is [P+O(B),2P-O(B)].

In each case the combined circuit lower is at most 6P+72B^2+13B and its upper at least 12P-20B. With P>1000B^2 these bounds straddle 8P strictly. The actual interval on this real simple circuit therefore contains exactly 8P. Contradiction.

Thus every arm-simple path in this wide-interval projection has high mass at most two when the family is large enough. It has at most two high ears and at most three cheap runs, hence length at most 18B-1. Globally, including the small-family case, the same uniform bound (3) holds. Unlike the fixed-price proof, this handles near-2P same-end wide contacts; using the **whole** intervals on the high terms, rather than their lower prices alone, is essential for the 8P conclusion.

### Every short cross ear can be placed in this bank

Return to the actual weak-arm setting of Section 1 and fix a logical ear length bound t. Set

    B=100(k+t+H+1),      P>1000B^2.

For an actual exterior cross ear of at most t logical steps, sum the chosen weak intervals of its private slots. By the seven-phase theorem of [Pass 381](Pass-381.md) (with E=10(k+t+1) and P>64E), its chosen low c is either in a tiny corner, within E of one of P and 2P, or in the midpoint phase. Midpoint feet cannot appear: the lower coordinate on an arm is either <=H or >=P+s_i-H, by the distinguished-slot collar assumption and P much larger than H and E. The tiny corners have c<2E<=B and both feet at the same end. In the other phases c differs by at most E<=B from rP, with opposite-end orientation for r=1 and same-end orientation for r=2. The sum's signed cost 2c-U<=t, so its upper is at least 2rP-2B-t>=2rP-3B. These are exactly the wide-bank types. All phase classification is used only for the short chosen intervals; the full-price exclusion (1)–(2) remains valid on long ears and on arbitrary true prices.

Therefore every bank of mutually private exterior ears of at most t logical steps between these arms, regardless of which short ears are active, has a projection with maximum simple path length <=36B+1 and maximum simple cycle length <=36B+2 (the latter follows by deleting one edge of a simple cycle). This is a new upper restriction on a logical contact region without a fixed relative-gap hypothesis.

## 6. Consequence for an actual long logical cycle traversing the arm family

The path bound also controls repeated arm visits if the contacts come from a **single actual simple logical path** Q avoiding the two labels. Suppose every excursion of Q between distinct arms has at most t logical steps. Decompose Q into successive contacts with the arm family and the open exterior paths between them; ignore excursions returning to the same arm for this count. A visit to a distinct arm uses a distinct internal anchor on that arm, because Q is simple. The cross-arm excursions have pairwise disjoint open supports and avoid all family anchors except their ends, by the decomposition. They are exactly a bank of the preceding paragraph.

The resulting trace multigraph of Q on its visited arms is connected. Its maximum degree (counting incidences with multiplicity) is at most 2(k-1), since each internal anchor is visited only once and contributes at most two crossing incidences. Any simple path in that trace can be lifted by choosing the canonical collar/internal turns, even if Q itself used a different way of moving inside an arm. Hence the simple-path bound of Section 5 applies to the trace itself, not just to subpaths of Q.

Let D=2k, L=36B+1. A connected graph of maximum degree at most D and diameter at most L has at most

    1 + D * sum_{i=0}^{L-1}(D-1)^i

vertices, by a breadth-first tree. Thus Q visits no more than this explicit number of distinct arms, without any bound on the degrees of sites outside the trace; in particular it visits at most k-1 times this many internal arm anchors. A simple logical circuit can be split at u,v (or cut once if it avoids them) into at most three such paths. This gives a conditional finite family-coverage bound on a long logical cycle. If a growing longest logical cycle really passes through more distinct arms than this bound, either its intervening excursions cannot all be short, or this bounded-collar arm model is not applicable. The argument does not assume the full cycle consists of family anchors or that all large slots fit the model.

This is precisely the scope of a new **longest-logical-cycle** attack in the repeated high-price setting. It excludes a long succession of bounded-radius cross contacts and arbitrary opposite turns, rather than simply bounding the number of parallel routes with two fixed endpoints. Unbounded exterior excursions, large collars with several comparably large slots, and circuits not substantially supported by a repeated pair remain unaddressed.

## 7. Current circumference dependency and independent controls

Mabel's [absolute price reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/c5d0079d7135bb9556fd05e9cd2fba85272168cb/Research/Erdos64/work/astra63/absolute_prices.md) remains the current principal handoff: an independent cap on the largest logical circumference M throughout an actual least singleton failure would give a numerical physical size bound without fixed relative gaps. Her conditional width bound and absolute gap/height proof are named inputs, not reproved here. The projection circumference result above does not imply such an independent bound on M; the distinction matters.

The [JS controls](Pass384Control.js) and [receipt](Pass384Control.json) exercise 1,260,000 interval/price rows with bounded nontrivial collar intervals, including 809,643 forbidden-price tests. The exact flip automaton closes on nine states including its initial state; all 174,762 ear/turn words up to nine ears were separately checked, and the closed automaton proves the unbounded bitword result. Seventy-two wide-path arithmetic corner rows, eighteen fixed-price corner rows and six cheap-run corners check the strict band margins. These are synthetic independent controls plus a complete finite-state proof, not a global graph enumeration or Lean certification.

**Unrestricted vertex/circumference ceiling remains open.**
