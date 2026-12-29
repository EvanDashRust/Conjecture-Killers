# Pass 406 — common-phase cycle incidence, short supports, and large-child localization

29 December 2026 UTC. Written gap-free restrictions on the disjoint low-cycle bank of [Pass 405](Pass-405.md), with a separate full-menu conclusion under the previously licensed charged margin. A common-phase bank cannot have a dense network of cheap mutually private connectors, even when the connector endpoints are not common high labels. A five-sector comparison forbids short circuits of the connector projection, and the close-or-antipodal alternative bounds parallel multiplicity. The high-label incidence version gives a phase-independent contact charge when the common phase exceeds a specified logarithmic threshold. Consequently many of the low cycles have short **logical** supports; if their actual physical phase is nevertheless large, one extracts many separate true large-gap bodies or dominant slots with cheap external returns. This narrows the large-low-rank escape without yet bounding its phase, rank, or the unrestricted order.

## 1. Actual low cycles and genuine connecting paths

Use the notation and actual geometry of Pass 405, Sections 6–7. Let C_1,...,C_q be vertex-disjoint low logical cycles in an opened atom, each with at most X marked sites, X>=1. The marks are the original nonterminal low sites, charged exceptions, and omitted terminal path ends. Choose weak intervals [l,2l+1] on active slots and [1,1] on bare slots, as in that pass. All chosen prices are actual independently available physical path lengths. Suppose the cycles have one common preceding dyadic D>=4 and chosen lower prices

    A_i = D+j_i,   1<=j_i<=floor((3X-1)/2).

An individual arc of C_i, with distinct endpoints, has signed cost (twice its lower minus its upper) <=3X+1: there are at most X+1 unmarked alternating stretches, and at most 2X slots touching marked sites. The whole cycle sign is <=3X. At each logical vertex on a low cycle there is at most one incidence outside that cycle, since nonmarker low vertices are cubic and marker vertices have degree at most two.

Use genuine connecting paths between distinct C_i. Their open interiors miss all the cycles and one another, the paths are edge-disjoint, and all chosen private through-slot supports are intact. At each particular C_i the ends of distinct connectors are distinct; in the actual cubic complement this also follows from the one-spare-incidence observation if the connectors are edge-disjoint. Give each connector an actual chosen full integer interval with lower w between one and P, P>=1. Its sign is at most w<=P, even if only a singleton is selected. No relative gap or upper price bound on the entire menu is assumed here.

A simple circuit of k>=3 cycle nodes in the connector projection, or a parallel pair k=2, lifts to real simple physical cycles: use the k distinct connectors and one of the two arcs between their contacts on each of the k distinct low cycles. All choices of these arcs are geometrically independent, and the interiors of actual slots are private. In particular, a projected cycle never stands for a route that visits one original cycle vertex twice. Define

    Z = 3X+1+P,   J_k=floor((kZ-1)/2).

Each such assembled cycle has signed cost <=kZ. If its physical lower L>=4 avoids all dyadics, it must lie in a band

    L in [E+1,E+J_k]

for a preceding power E>=4. This follows from the actual available interval [L,U] with U>=2L-kZ; it is not a numerical replacement of the full graph.

## 2. Sector restriction forbids short circuits

Let K>=4 be an integer and assume

    D > 16 K Z.                                           (1)

Parameterize each individual cycle by its integer cumulative chosen lower coordinate in [0,A_i). Partition this coordinate into half-open sectors of length D/4 (integer because D is dyadic). Since A_i<D+D/4 under (1), there are at most five sectors, indexed 0 through 4. Fix a sector independently at every cycle node and retain only connectors whose endpoints both belong to the respective chosen sectors.

**Claim.** The retained projection has no simple circuit with 3<=k<=K distinct cycle nodes. If, in addition, any two retained contacts on a given cycle are at least Q=4X+2P+4 apart in its sector coordinate, there is no parallel pair either.

For each pair of contacts on such a circuit the arc contained in their coordinate span has chosen lower a_i<=D/4. It is the shorter chosen-lower arc, as A_i>=D. The complementary, long arc has lower A_i-a_i>=3D/4. Let W be the sum of connector lower prices on the circuit; W<=kP. All arc choices have the same external supports.

* For k=2 with the extra separation, use the two long arcs. Their lower is L=2D+j_1+j_2-a_1-a_2+W. Since a_i>=Q, W<=2P and j_1+j_2<=3X-1, this is strictly below 2D, but it is at least 3D/2, hence >D+J_2 by (1). That is outside the only allowable band in this range.
* For k=3 use all long arcs. Their lower lies between 9D/4 and 3D+3 floor((3X-1)/2)+3P. This is strictly between 2D+J_3 and 4D, again impossible.
* For k>=4 retain the long arc on all cycles except one. Compare its long and short options. Both resulting lower prices are at least (k-1)3D/4>=9D/4, hence both preceding powers are at least 2D. Their difference is
      delta_i=A_i-2a_i in [D/2,D+floor((3X-1)/2)].
  It is >J_k, so the two lowers cannot be in one allowable band. It is also less than 2D+1-J_k, the least possible distance between different allowable bands at powers >=2D. The inequalities follow directly from (1). Thus one of the choices is a dyadic contradiction.

This proves the claim. It requires neither even logical rail spans nor small physical prices on individual private slots of the low cycles. It is the **sum of the real connectors' chosen lowers** and the actual common phase that govern the comparison. For a simple projection only the sector condition is needed.

## 3. A price-independent distinct-pair count at a large common phase

For q>=2 let t be the least positive integer with 2^t>=q+1 and take K=2 max(2,t). Keep (1). From a bank of private connectors as in Section 1 retain one actual representative for each unordered pair of distinct low cycles connected by the bank. Independently choose a uniformly random sector from the five possible sector numbers at every cycle. Each representative is retained with probability 1/25.

The retained simple graph has no cycle of length <=K by Section 2, so it is 2-degenerate. Indeed if some subgraph had minimum degree three, breadth-first branching to level t with no collision (a collision makes a circuit of length <=2t<=K) produces at least 3*2^(t-1)>q sites at that level alone. Hence each sector selection has at most 2q-3 edges, and expectation gives

    number of distinct cycle pairs <=25(2q-3).            (2)

The argument only chooses among true existing connector paths. It makes no assertion that an arbitrary path in the complement can be charged as one of these private cheap connectors.

For clarity, the full connector multiplicity also has a finite price-independent factor. Take two different connectors between one fixed pair C_1,C_2; their endpoints are distinct on each cycle. Put W=w_1+w_2<=2P. As in Pass 405, take the shorter chosen low arcs a,b on the two cycles. The four real circuit lowers are

    a+b+W, a+A_2-b+W, A_1-a+b+W, A_1-a+A_2-b+W.

Opposite sums equal 2D+T with T=j_1+j_2+2W. Let T_0=3X+4P+2, so T<=T_0. All four have sign <=2Z, offset <=J_2. By (1) we have D>4(T_0+J_2+1). If any lower is <=D, it is at most D/2+J_2; its opposite is >D+J_2 and hence at least 2D+1. Consequently this first lower is at most T-1. A lower in (D,2D) must lie in [D+1,D+J_2]. The smallest lower a+b+W<=D+T/2<2D therefore implies either

    a,b<=T_0,

or

    a>=A_1/2-T_0 and b>=A_2/2-T_0.

Fix one connector on this pair. Every other connector endpoint on C_1 must be within distance T_0 of its contact or within T_0 of its antipodal coordinate. Both arcs have total width at most 4T_0, and distinct contacts have distinct integer coordinates. Thus the multiplicity on a pair is at most 4T_0+2. Combining with (2),

    #private connectors <=25(2q-3)(4T_0+2).                (3)

This estimate is linear in q, with factor O(X+P), and depends on the physical phase only through the explicit large-phase threshold D>16KZ. At small phase the individual cycles already have actual chosen lower bounded by that threshold plus 3X/2. Neither (2) nor (3) permits repeatedly using a shared off-cycle path as several private connectors.

## 4. High-label incidences: logarithmic phase threshold but no logarithmic color load

Let S be any nonempty set of s high labels and use the same q disjoint low cycles. Retain just one bare exclusive-terminal spoke per common (label,cycle) pair; the contact choices are fixed. A simple bipartite incidence circuit of length 2k alternates k distinct high labels and k distinct low cycles. Every high label on the circuit joins its two actual spokes into a connector of lower and sign two. The connectors are private and all endpoints on each cycle distinct, so Section 2 applies with P=2.

Take t least positive with 2^(2t)>=s+1, K=2 max(2,t), Z=3X+3 and Q=4X+8. If D>16KZ, color a contact by its sector number and its cumulative coordinate modulo Q. There are at most 5Q colors. Two different contacts in one color on a cycle lie in the same sector and have positive separation at least Q. Thus in each color the simple bipartite incidence graph has no circuit of length <=2K (the parallel-pair case of Section 2 corresponds to a four-cycle of this incidence graph). The label-side breadth-first branching through distance 2t, as in Pass 405, proves 2-degeneracy without a bound on q.

Orient by peeling, charging each incidence to its tail. Every high label and every cycle receives at most 10Q charges, over all colors. Write d_i(S) for the number of distinct retained labels at C_i. Then

    sum_i max(0,d_i(S)-10Q) <=10Q*s,
    sum_i d_i(S) <=10Q(s+q).                               (4)

The per-node load depends on the number of marks on an individual cycle but not on the phase or s. The dependence on s is only in the large-phase prerequisite. As in Pass 405, labels with at least 10Q(k+1) distinct contacted cycles have k mutually private cycles each, across the whole selected label bank, by orienting at least 10Qk charges to cycles and applying Hall. Actual selected spokes connect to the private cycles; no return beyond them has yet been provided.

For the full set of h high labels in an atom, a cycle with x<=X marks has at most x entirely unmarked stretches, each lying on a clean terminal run. Each unmarked terminal has a bare exclusive high spoke and any label occurs at most twice on one stretch (Pass 404). Therefore its number of logical sites is at most x+2x*d_i(H), even if some of its marked sites have no high spoke. For the large-phase branch, (4) yields

    sum_i |C_i|_logical <= X q +20 X Q(h+q).
 
In particular at least q/2 of the cycles have logical length at most

    2X+40 X Q(1+h/q).                                     (5)

If D<=16KZ for the full label set instead, every cycle has logical length at most its chosen lower price, at most (48K+2)(X+1). This gives an effective short-logical-support alternative at every common phase. When h=O(q), the large-phase branch has a positive fraction of cycles of length O(X^2), although their **physical** prices can be arbitrarily large. In the bank from Pass 405, the selected mark cap X can be logarithmic in low cycle rank when mu>=h. We do not infer h=O(q) or bounded X for every minimum. The physical price-to-order translation is deferred; this bound concerns actual logical anchors only.

## 5. True slot menus: a wide forbidden annulus on each near-cycle support

This section uses the actual full slot price sets, not just chosen weak intervals. It applies to any one of the selected nontriangle low cycles, not requiring a connector. Let its chosen total be [L,U], write L=D+j and U=2D-v, with j,v positive integers. Put

    c=2L-U=2j+v,   W=U-L=D-j-v.

Here c<=3X by Pass 405. Let e be an active slot with chosen [l,2l+1], width w=l+1; W_o=W-w is the sum of the other chosen widths. For a full true price l-t below its chosen lower, it is forbidden to have

    j<=t<=j+W_o,

because using that price and the whole chosen interval on the other slots would give D. Likewise for a full true price 2l+1+t above its chosen upper,

    v<=t<=v+W_o

is forbidden, by 2D. Both statements follow by adding the independent intervals; the real cycle uses exactly the same physical slots.

Call a slot escaping if its full menu contains a value outside the extended fringe

    [l-j+1, 2l+v].

Such an escaping option cannot be within the just-forbidden annulus. Hence the successive full menu prices immediately straddling the missing band below or above have a gap of at least W_o+2. This holds without a relative gap assumption. In the lower case the missing integer block runs from l-j-W_o through l-j; in the upper case from 2l+1+v through 2l+1+v+W_o. Each block is entirely unavailable, and there are true prices on both sides (at least the chosen interval on one side). A bare slot is never classified as escaping.

For a nonescaping active slot write d_e,p_e for actual full minimum and maximum. The extended fringe implies

    p_e-2d_e <= 2j+v-2 = c-2.

Now use the earlier licensed charged slot margin p_e-2d_e>=gamma p_e-(1+gamma), 0<gamma<=1, as in [Mabel's first-body pressure](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/first_body_pressure.md), equation (2). It follows that all nonescaping slots, including units, have actual maximum at most

    B_0 = (3X-1)/gamma +1.                                (6)

This conclusion has no fixed relative gap hypothesis; it does retain the named charged margin.

There is a further conditional sharpening in the R-bounded full-menu regime (consecutive gap <= R times its earlier positive price). The earlier price of the escaping gap is at most 2l+v<=2w+c. Hence

    (2R+1)w >= W+2-Rc.

If W>=2Rc, every escaping slot has width greater than W/[2(2R+1)], so there are strictly fewer than 2(2R+1) escaping slots on the entire cycle. The constants do not depend on D. In the absence of the ratio bound retain the forbidden annulus and true gap, not this multiplicity estimate.

## 6. A simultaneous large-gap / dominant-slot alternative on short logical supports

Take any family of our pairwise disjoint same-phase low cycles each with at most B logical edges and at most X marks; use (6). Suppose D>B B_0. Every such cycle has at least one escaping slot: otherwise its chosen lower is at most B B_0, contradiction. Since W=D-j-v>=D-c+1, there are two explicit alternatives.

* If an escaping slot e has chosen width w<=W/2, its **actual full menu** has a successive gap >=W/2+2 >=(D-3X+1)/2+2. This gap comes from a genuine proper ordinary constituent in its slot chain. Indeed the full slot menu is a sum of the true constituent menus and fixed unit joins. The maximum successive gap of a finite independent sum is at most the maximum successive gap of one factor: from any sum below its maximum, in an actual representation some coordinate can be increased to its next price, giving an available increase at most that maximum factor gap. Fixed joins do not change gaps. So at least one true proper child has a raw successive gap at least the stated lower bound.
* Otherwise all escaping slots have w>W/2; there is just one such slot e. Every other slot has actual price <=B_0. Along the rest of the cycle there is thus a genuine external return from the two logical ends of e of chosen lower S<= (B-1)B_0 and even actual maximum at most the same bound (the full menu of each rest slot is bounded). The dominant slot's chosen lower is l=D+j-S>=D+1-(B-1)B_0. This is a physical single-slot concentration, not just an arithmetic high price. If e is on a clean terminal rail, Pass 404 says it is exactly one ordinary proper child with two unit leads; the genuine external return between the raw child ports then has actual price <=(B-1)B_0+2 along this chosen cycle.

For a general dominant active slot, let k be its count of genuine ordinary children. Smaller-child weak coverage gives a slot interval of excess >=2k-1 (raw excess three each, at most k+1 actual unit joins). The other chosen cycle slots have sign c+1 since the chosen active slot has sign minus one. Substituting the full chain interval therefore gives a real cycle of signed cost at most c+2-2k. Dyadic avoidance requires sign >=3, so

    k <= floor((c-1)/2) <=floor((3X-1)/2).                (7)

In particular at least one actual constituent of the dominant slot has raw maximum >=(2l-k)/k by adding the k raw maxima and at most k+1 joins. This is a large actual child occurrence, and all the other children in the slot must be accounted for before invoking an exterior comparison on any individual one. The cheap return assertion is unconditional on the other child count only for the logical endpoints of the slot; the raw-port version above uses the true one-child geometry.

The cycles in the bank are vertex-disjoint in the atom, and their slots and private children have independent actual interiors. Thus these alternatives hold **simultaneously** on every selected short logical cycle. A large common-phase bank at D>B B_0 produces many distinct actual occurrences of large-gap proper bodies or concentrated dominant slots. It cannot hide every price increase in uniformly bounded-price ordinary material. In particular the short logical support count (5), when the label side is not much larger than the bank, gives a quantitative way to expose that obstruction in the low-rank branch. This statement does not assume the proper bodies fail the singleton test themselves.

For comparison, the large-slot external return is the geometry used in [Mabel's complementary contraction](https://github.com/EvanDashRust/Conjecture-Killers/blob/109dba464184e0fd5e8f71c8ccc4e1301ee9707e/Research/Erdos64/work/astra63/complementary_blocker.md). That result forces exterior near cycles if a small quotient repairs the stars; not every short external return here contains the two root markers or licenses those contractions. Treat the six-edge return case there as conditional. The new bulk alternative offers separate real child locations for those tests, without assuming common root markers can occur in all their disjoint returns.

## 7. Integration and remaining upper-vise obstacle

Mabel's latest [dense-vacated-band theorem and witness extractor](https://github.com/EvanDashRust/Conjecture-Killers/blob/109dba464184e0fd5e8f71c8ccc4e1301ee9707e/Research/Erdos64/work/astra63/dense_vacated_band.md) now selects the largest witness layout low before the price trimming, removing the previous affordability assumption in a dense independent band. Her [local degree theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/109dba464184e0fd5e8f71c8ccc4e1301ee9707e/Research/Erdos64/work/astra63/vacated_degree.md) supplies actual step-two/unit switches for clean vacated sites of degree at least 163 under its layout hypotheses. The dense-short-resource regime is therefore closed asymptotically, without a relative gap hypothesis, but the needed density of independent closable modules is not forced in arbitrary failures. Pass 406 addresses a different, low-cycle-bank branch: common-phase connections have finite local congestion and a sparse cheap private projection; all remaining large actual prices localize to real large-gap constituents or short-return dominant slots. A repeated near-cycle is not itself a dyadic.

The relevant next task is to exploit the simultaneous disjoint locations: either force enough genuine cheap inter-cycle connectors for the sparse-projection contradiction, or use the many separated substantial proper bodies for a strict exterior comparison. Large prices on connectors, shared off-cycle contacts, and a large rank of near-cycle obstructions remain possible. No bound on h, low rank mu, common phase D, or largest logical circumference M has been deduced.

The [standalone controls](Pass406Control.js) and [receipt](Pass406Control.json) replay sector circuit comparisons, common-phase pair arithmetic, sector-residue contacts, high-girth peeling, true-menu forbidden annulus and escaped gap calculations, and maximum gap transfer through constituent sums. These verify finite arithmetic and graph identities, not a physical counterexample census or Lean certification. **Unrestricted vertex ceiling remains open.**
