# Pass 382 — Private escapes and a price-mass charge at a repeated pair

28 December 2026 UTC. Written physical/logical restriction, with independent integer controls. This strengthens [Pass 381](Pass-381.md) for tight high missing-power arms with a single nonbare slot. **A cross connection of two or three logical steps is impossible**, even if its open slots are active. A four- or five-step cross connection must itself offer an exact power. The direct triangular connections cannot link the arms into a chain when there are at least four arms. Sufficiently high bands therefore require additional independent expensive geometry outside the family, not just a repeated label pair. The unrestricted vertex ceiling stays open.

## 1. Exact restrictions on a private cross ear

Retain the actual independent slot geometry of Pass 381: three distinct private u-v logical paths A,B,T, each of at most k logical edges, sharing only u and v, with chosen intervals [P+1,2P-1] and exactly one nonbare slot per arm. P is a common dyadic. Let C be a simple cross ear from an internal anchor of A to one of B, with open support avoiding all three arms and the labels. Its chosen actual interval is [c,U], signed cost w=2c-U, at most t logical edges. Require P>640(k+t+1). In particular P is much larger than the bounded coordinate errors of Pass 381. All circuits below are simple actual physical circuits under independent slot selections. A bare segment of length x contributes [x,x].

The unique nonbare slot of each arm has chosen lower at least P+2-k. Consequently every internal anchor lies on either a short bare prefix from u or a short bare suffix from v. At most one of these applies, since P is large. There are no midpoint anchors. In the seven phase classification of Pass 381, the (P/2,P/2,0) possibility is already excluded by U<=0; the other six phases correspond to two tiny corners, two expensive opposite corners, and two expensive same-end corners. We may orient the arms to put the selected corners at the convenient ends below. Write a,b for their positive bare distances from these ends.

### Tiny same-end corner: only a direct first-neighbor triangle

Orient the common corner at u. By Pass 381 the three large circuits have preceding power 2P. On the two mixed circuits their actual upper prices are

    4P-2+a-b+U,     4P-2+b-a+U.

Not reaching 4P requires U+|a-b|<=1. Thus U=c=1 and a=b. The long circuit through v has lower 2P+3-a-b; it must exceed 2P, giving a=b=1. The ear is literally one bare edge between first neighbors. There is no longer or active ear in this phase. (This uses both mixed upper endpoints, not just the arc through v.)

### Opposite corners: a positive expensive price and a stronger signed charge

Suppose a is measured from u on A, b from v on B. The common phase center for the ear is P, and (5) of Pass 381 gives c>=P and U<=2P. Set d=c-P>=0, e=2P-U>=0. The two through-label circuit lowers are 2P+1+d+a-b and 2P+1+d+b-a. The short and long mixed lowers are 2P+1+d+a+b and 4P+3+d-a-b. The upper of the short mixed circuit is 4P-1-e+a+b. Avoidance at the indicated preceding powers consequently requires

    d>=a+b-2,     e>=a+b,     w=2d+e>=3(a+b)-4>=2.       (1)

Indeed the long mixed lower must exceed 4P, and the short mixed upper must be below 4P. The other lower constraint d>=|a-b| is weaker since a,b>=1. The other uppers are automatic under these inequalities in this phase. In particular a cheap ear (c<P) cannot connect opposite corners.

### Same-end expensive corners: greater charge

Orient both feet at u. The common phase center for C is 2P, and c>=2P, U<=4P. Put d=c-2P, e=4P-U. The u-circuit upper is 4P-e+a+b, and the v-circuit lower is 4P+2+d-a-b. Hence

    d>=a+b-1,     e>=a+b+1,   w=2d+e>=3(a+b)-1>=5.       (2)

The two mixed constraints follow under these inequalities. In this phase c>=2P.

These are inequalities on selected actual intervals. They do not say that any abstract numerical assignment has a physical realization.

## 2. Exact length of short cross connections

An ear containing at least one nonbare slot has signed cost w<=t-2 (bare edges each contribute +1; nonbare weak intervals each contribute at most -1). An ear consisting entirely of bare edges has c=U equal to its logical length <=t. Thus:

* Every actual cross ear of at most three logical edges is a **single bare first-neighbor triangle**. In particular there is no two- or three-edge cross ear at all.
* An ear of four or five edges must be opposite-end, have a=b=1, d=0, and e equal to 2 or 3. It has at least one active slot because c=P, and at most one because two active slots would give w<=t-4<=1. Therefore it offers [P,2P-2] or [P,2P-3] and contains exactly the power P. At four steps only e=2 is possible. This assertion concerns ear paths of exactly four or five steps, not the shorter triangle.

The first claim follows because a non-tiny ear has c>=P and hence cannot be entirely bare, yet (1) requires w>=2 while t<=3 gives w<=1. For the second, (2) is excluded by w<=3, while (1) forces a+b=2. Then e>=2 and w<=3 require d=0.

For a family of m>=3 tight five-slot arms of Pass 381, each unmarked arm was shown to have an escape incidence. Every exterior neighbor has incidences into the interior of **at most one** arm, since two would make an ear of two logical steps via that neighbor. Further, exterior neighbors of distinct arms are nonadjacent, since their edge would make an ear of three logical steps. Thus the m-2 escaping incidences guaranteed there can now be chosen to have distinct exterior targets, with no edges between targets from different arms. No common high outside label can absorb this bank by single contacts. These statements allow nonbare escape slots and nonbare edges between their targets.

## 3. No chain of direct triangular connections

Now take m>=4 tight private one-active arms (not necessarily of five slots). Require P>640(2k+1), so a cross ear of at most k logical edges can be tested. From Pass 381, all direct crossing edges are first-neighbor bare triangles at the same endpoint label. They form a matching at each label because two sharing a first neighbor create a square.

In fact a single arm cannot use both its u and its v triangle flags.

If both cross edges lead to the same other arm, both paths have bare end edges. Their interiors between first and last neighbors offer [P-1,2P-3]. The simple circuit combining these two inner paths with the two cross edges offers [2P,4P-4], giving the exact power 2P.

If both edges lead to different arms A and B, the middle arm M (with bare end slots) provides a private cross-ear from the first neighbor of A to the last neighbor of B. Use its inner path and the two bare cross edges. The chosen interval of this ear is

    [P-1,2P-3]+[1,1]+[1,1]=[P+1,2P-1].

It has at most k logical steps. A fourth arm T supplies the actual independent third reference, distinct from A,B,M. Now (1) for the opposite corners a=b=1 requires e>=2, but this ear has e=1. Equivalently the first and last bare end slots plus T and this ear give a circuit whose upper reaches 4P. Thus both flags are impossible. The direct-crossing graph on the m arms is consequently a **single matching**, not the union of two matchings that could form a path or cycle.

## 4. Expensive price mass is required outside the arms

Assume additionally that the family is in an actual rigid opening, its restored logical skeleton S (including the formal marker edge) 3-connected, logical order n. Let G be S with the marker omitted, so that every real slot used is physical. Retain m>=4, one-active tight arms as above. For this global statement require P>640(k+n+1), allowing the phase proof on an arbitrary simple cross ear of at most n-1 logical edges.

Delete u,v. Contract the internal path of each arm to one site, contraction being **only a weighted accounting operation** (not a new physical graph or minimality argument). Then merge the matched pairs of arms joined by direct cross triangles, using the matching of Section 3; those edges are part of the contracted support. Let q be the number of resulting distinguished cluster sites; q>=ceil(m/2). Give every uncontracted real slot its chosen lower price, a strictly positive integer. Omit loops, keeping parallel edges as separate weighted segments. G-{u,v} has at most two connected components: S-{u,v} is connected and at most one edge, the formal marker, has been removed. Contraction cannot increase that number.

Any simple weighted quotient path between distinct clusters with no other cluster in its interior lifts to a real private cross ear between distinct original arms, with open support outside the entire family. It has at most n-1 logical steps, disjoint from a third arm, and cannot be a direct triangle across distinct clusters. By Section 1 its chosen low is at least P. Any shortest path between clusters can be decomposed into such pieces, so the weighted distance between two connected distinct clusters is at least P. The same holds even when uncontracted edges are active, since the accounting uses only their chosen lows and the proof uses their actual independent intervals.

Write L_out for the sum of chosen lows of all uncontracted weighted edges (parallel ones counted separately). There are at most two isolated distinguished clusters in the sense of lying in a connected component containing no other cluster. For every non-isolated cluster take the open radius-P/2 ball in the geometric realization of the quotient (each edge a segment of its weight). The balls are disjoint by the distance bound. Each contains length at least P/2, because a shortest route from its center to any other cluster has at least length P. The total length of the weighted quotient is exactly L_out. Thus

    L_out >= (P/2)*max(0,q-2)
          >= (P/2)*max(0,ceil(m/2)-2).                    (3)

No real physical identification is performed by the argument: it is a cost on original outside slots. Also delete uncontracted edges of weight >=P/(n-1). In what remains there is no path connecting distinct clusters, since a simple quotient segment uses at most n-1 original logical edges and would cost strictly less than P. To reduce at most two initial connected components to at least q components requires at least max(0,q-2) removed edges. Thus at least that many **distinct outside slots** have chosen lower >=P/(n-1), in particular they are nonbare. For a logical 2-degenerate actual opening the bare contribution to L_out is at most 2n, so (3) is also a lower bound for the outside active lower-price mass after subtracting 2n.

This provides an additional price and geometry charge beyond the independent near-cycle rank paid by the repeated arms themselves. It rules out making arbitrarily many very high, tight arms at a single pair if the remaining chosen price mass is too small. It does not impose a universal bound on that remaining mass, and it requires P large relative to n for the global charge, not just a fixed opening length.

## 5. General one-active arms: an exact cheap/expensive gap

Tightness was needed for the matching and escape claims, but there is a more general separation. In the Pass 381 setting, suppose A,B,T have any high missing-power intervals [P+s_i,2P-delta_i], each with exactly one nonbare slot and at most k steps. Then all internal feet still lie in short bare end collars. In a tiny same-end corner, the upper price of the ear satisfies

    U <= delta_T-1+floor((delta_A+delta_B)/2) <= 2k-9,   (4)

because summing the mixed-circuit upper bounds gives 2U<=delta_A+delta_B+2delta_T-2, and each delta_i=w_i-2s_i<=k-4. The midpoint is impossible as before, since no foot lies near P/2 (even if the non-tiny upper bound on U would permit a midpoint numerically). In the expensive cases (5) of Pass 381 gives

    c >= c0+1-(s_A+s_B)/2 > P-k,

where c0 is P or 2P and each s_i<k/2. Consequently every actual cross ear in the stated price-scale regime is either in the same-end collars with entire selected interval bounded above by 2k-9, or has lower price exceeding P-k. Cross ears with intermediate selected prices cannot connect such one-active arms. For k=5 this recovers the exact tiny-edge restriction. The bound does not prohibit a big true maximum outside a selected tiny interval.

## 6. Smaller fixed offsets and Mabel's effective constants

Adopt the sharpened rank charge for [Pass 380](Pass-380.md). Whenever a short connector with at most k steps has true maximum >=P0=6k+4, it contains a nonbare slot. Its signed chosen cost is at most k-2. The chosen lower on a pair of parallel expensive connectors therefore has near offset j with 2j<2(k-2), so j<=k-3 (if k<=3 such a parallel pair is impossible). This applies to **both** low-chosen expensive pairs and high-chosen missing-power pairs. For a short circuit witness with at least one expensive slot the offset is at most floor((k-3)/2). These strict inequalities follow by placing the entire selected interval inside one dyadic gap, whose next power is twice its preceding power. The independent logical supports and distinct label-pair counts of Pass 380 are unchanged. Thus its R_{2k-1} charge can be replaced by R_{max(0,k-3)} (rank zero at offset zero). In the weighted-radius result k=4r+3, this is R_{4r} rather than R_{8r+5}.

Mabel's new [exceptional-degree cutoff](https://github.com/EvanDashRust/Conjecture-Killers/blob/929dd72454aeea00179b68bb14094b72efcb8ef6/Research/Erdos64/work/astra63/exceptional_degree_cutoff.md) now gives a written terminating first-failure size reduction with fixed R, residual degree cap Delta, and a fixed finite budget h of exceptional sites in one maximum-logical-order atom; a separate one-exception result applies to maximum circumference. See particularly her [finite apex folds](https://github.com/EvanDashRust/Conjecture-Killers/blob/929dd72454aeea00179b68bb14094b72efcb8ef6/Research/Erdos64/work/astra63/finite_apex_folds.md): the localized constants A,k can be computed from the described one-apex search. Under those exact assumptions the prior existential fixed-offset alternative can now use her effective constants:

    n <= A(1+h+z+a_k)
      <= A(1+h+z+[4K+J0+2 ceil(log2(P0))]h+R_{max(0,k-3)}).

Here z is additional original damage, K the named balanced-subdivision constant, J0=2 ceil(R P0)+2. This is a useful complementary price-free loss law when h is not fixed; it still pays for near rank and assumes fixed residual degree, fixed gaps, and full smaller-order singleton tests. Mabel's new fixed-h theorem does not need this rank assumption; the new bound is not advertised as an improvement to that theorem. The termination searches have not been evaluated, and I have not independently reproved the full apex extraction/decomposition dependencies.

## 7. Controls and limitations

The [independent JS controls](Pass382Control.js) and [receipt](Pass382Control.json) check 698,880 corner interval rows, with 59,778 avoiding rows, comparing the exact predicted inequalities with all four actual interval sums; no short-ear exception; and both two-flag contradictions. They also check 31,597 metric/expensive-slot inequalities over all weighted four-vertex simple graphs with edge weights 1..4 or absent, and the fixed-offset inequalities on finite integer ranges. The mathematical metric argument allows larger graphs and parallel weighted edges. These checks are not a global search, do not assume that the synthetic price intervals are realizable, and are not Lean verification.

The new geometry is strongest in the tight one-active family (automatically true for five-slot high missing-power arms). It identifies concrete new routes and independent exterior targets but does not exclude all larger signed-cost or multiple-active families. Mabel's new finite reduction still needs a uniform fixed exceptional budget and gap bound to cover arbitrary minima.

**Unrestricted vertex ceiling and Erdős #64 remain open.**
