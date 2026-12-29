# Pass 474 — Replace the signed end-arm interval by fresh donor offsets

29 December 2026 UTC. Written transfer of the two-end weave of Mabel's [apex packet](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/apex_packet.md) and [sparse apex gains](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/sparse_apex_gains.md). Both proofs previously depended on each end arm furnishing a consecutive interval of signed cost at most a prescribed H, which was supplied by V/W on the ordinary bodies making up that arm. We replace that specific assumption by an actual arm chain and a strictly licensed fresh donor comparison, using only a power-minus-offset ticket from each arm. The new conclusion does **not** establish the one-apex signed growth/gcd theorem without V/W: the supply of the packet menus and the small-positive-matching case remain separate. It does remove the end-arm interval requirement from both weaving branches.

## 1. Actual donor tickets for arbitrary arm spectra

An arm here is a genuine independent serial sum

    A = u + A_1 + ... + A_k

of ordinary raw terminal menus below N and a fixed physical cost u>=0. All supports are actual and private along this arm. A fixed prefix, including a chosen real path through one or more bodies, can be paid as its exact number of physical edges. If the arm was obtained in a successful fold, its final merged vertex may unfold to a different actual exterior label for different choices; just retain the actual label of the ticket eventually chosen. A bare fixed arm is the case k=0. Write w=(u-k)_+ and ell=min(u,k).

Use one fixed ordinary donor body of order v, true minimum a, true maximum b<=v-1, as in [donor trim](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/donor_trim.md#setup). The bounded bare-leaf donor argument applies whenever such ordinary derivations are available; in a growing comparison sequence the donor may be fixed before the subsequent thresholds. Let R_d=v/(a+1) and C_d=2R_d+3v+1. Take an integer Q>=max(1,w). Set

    m = max(3,ceil((Q+w)/(a+1))).

Make a fresh ring of the k original ordinary raw bodies and m copies of that fixed donor. Use unit joins at exactly ell+m of its interfaces and zero-cost identifications at the remainder. The same construction and simplicity test as in [the donor inequality](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/donor_trim.md#a-bound-for-every-subfamily) apply: there are at least three bodies; within a body its two poles are distinct; restrictions on joins are at distinct interfaces. All restored poles have physical degree at least three, and every other site is full. Its order is

    sum_i (|Y_i|-1) + ell + m v.

**Order license.** This fresh graph must have order strictly below N. In particular it is licensed if the arm's genuine support (all its raw bodies and fixed prefix, a merged last label counted as one vertex) plus disjoint original supports outside the arm contain more than m v extra sites: the support of the arm has at least 1+u+sum_i(|Y_i|-1) sites. It is also licensed in a denial sequence having unbounded original orders below N, so that N is infinite, but no finite graph is to use that latter statement without the size comparison. Below we give the direct finite support license in the weaving application.

The fresh graph contains a dyadic P. It cannot lie in an individual raw body or donor, so it traverses all the ring bodies exactly once. Consequently some actual arm price x (using precisely the raw choices from this comparison, in the original arm's independent sum) satisfies

    x=P-r,
    r = m + (sum of the m chosen donor raw prices) - w.

Since every donor price lies between a and b, and b+1<=v,

    Q <= r <= m v - w <= C_d Q.                          (1)

Also m v<=C_d Q. No actual price on the arm is assumed known in advance, no donor choice is transplanted into the arm, and no interval or gap condition is assumed on any A_i. The test supplies one actual ticket (P,r), not all offsets in the range. When k=0 the fresh ring consists only of donors, and the same identity gives a ticket for the fixed original price u. The donor comparison is not a physical cycle in the original graph.

### The chain condition in the one-apex geometry

The structural part of [the one-apex arm construction](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/apex_packet.md#the-one-apex-setting-and-two-uses-of-a-return-core) needs no raw interval predicate. At a joint with a hanging component whose internal stars are full counting one exterior apex, keep the joint and apex as its two terminals and all component incidences. The opposite apex contact must exist by the one-defect comparison. Any branch hanging off its terminal block chain with full interior and only one joint would violate that comparison when retained with its joint (prune a leaf joint if necessary). Thus every nonbridge block is ordinary with two bivalent passage contacts; a higher contact degree would itself give a smaller graph with at most one defect. There is at most one bare bridge between consecutive blocks and at most one lead at either end; hence the unit overpayment is at most one. A direct edge is allowed. No signed interval for a constituent has been invoked.

From a prescribed foot of a rung in the original-apex or folded comparison, choose the same fixed through-core drive to a joint as in the second use of the original apex packet argument. If its proper through maximum is b, the first-hit approach and the portion to the joint together cost at most 2b, because each extends to a genuine proper passage. Fix those actual choices, then retain the entire ordinary arm chain from the joint to the apex. Its overpayment is at most 2b+1. This supplies exactly a ticket arm as above even if no raw body has V or W. It does not claim that every arbitrary path to a label is such a chain.

## 2. The unrestricted end-arm packet

Keep all rung and rail hypotheses of [the original packet](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/apex_packet.md#forcing-a-power-between-two-end-arms), but replace the signed end-arm interval condition by the following. Two disjoint oriented unit rails A,B have lengths at most D>=10. There are n disjoint rungs with separate ordered contact intervals, each with the same two oriented through menus of maxima in [D/2,6D], signed cardinality at least D/(2F), and difference gcd one or two. For each rung there is a specified starting site in its A interval and a genuine ticket arm from it, as in Section 1. Its open support avoids both rails and all other rung supports. It may reuse its own rung; the actual label may vary among exterior sites outside the rails and private supports. Let W bound the arm overpayments and P_* bound their true maxima.

The original integer packet theorem gives an absolute s_0 with

    s=ceil(s_0 F log_2^2(2D))

menus sufficient to obtain a progression of width at least 100D of step one or two on some independent subcollection. Set

    Q=ceil(100 (D(s+1)+W+v+1)),
    L_*=1+ceil(log_2(2+P_*+C_d Q)).

There is an absolute C (depending only on the fixed donor and original packet constants) such that

    n >= C L_* (s+1+W/D+v/D)                             (2)

forces a true power path between actual exterior labels, or a dyadic cycle when the two final labels coincide.

### Finite support and selection of the endpoints

For the direct finite application assume the disjoint rung supports and the arms sit in an original host of order at most N (with merged-label views permitted for an arm as in Section 1, since its support can be counted in the host). For each ticket the other n-1 rungs supply disjoint actual passage supports with at least D/2 sites each, missing the arm. Thus the original host contains at least (n-1)D/2 such extra sites. Condition (2), with C sufficiently large, ensures this exceeds C_d Q, so the direct strict donor order license holds for every ticket comparison. Equivalently, one may check that license separately for each arm. We do not require the fresh ring to be a subgraph of the rung's successful fold; only its strictly smaller order below N is used.

Choose the tickets (P_i,r_i) at the common parameter Q. Every P_i is a power of two at most P_*+C_d Q, so at most L_* possible values occur. Color each rung by its P_i and by the parity of r_i+a_i, where a_i is the A coordinate of its chosen arm start in the oriented unit rail. There are at most 2L_* colors. Choose the first and last indices of a largest color class. They have at least ceil(n/(2L_*))-2 other rungs strictly between them. The two tickets have the **same** power P and the two offsets obey

    r_i+r_j = a_j-a_i mod 2.                             (3)

Thus the middle target length r_i+r_j lies in [2Q,2C_d Q] and has exactly the parity of the unaltered A segment. No branch has been forced to supply both an interval and a power; only the selected ticket on each endpoint arm is used.

### Fill that target, rather than double an arm's low

On the rungs strictly between these chosen endpoints run the [simple weave](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/apex_packet.md#a-simple-weave). Pair consecutive interior rungs; a pair replaces an A span by an A-to-B passage, intervening B segment, and B-to-A passage. The paired intervals are private, so all selected detours are independent. The old A price is <=D. Dropping at most four pairs whose old spans exceed D/4 leaves maximum gains between 3D/4 and 13D. Group pairs into sections having positive even maximum gain, using either one even pair or both odd pairs. On n' intervening rungs there are at least n'/10-O(1) sections, each maximum gain even in [3D/4,26D].

Use the first s sections for the original integer packet calculation: vary just the first A-to-B menu of each selected section, fix all other choices at their maxima, and keep unused sections straight. This produces a step-two progression in the parity of the original A segment, of width at least 98D after restriction to the parity at the maxima. Its lower price is at most D+26Ds. Every remaining section offers zero gain or its even maximum gain, at most 26D, which extends the progression by that gain because its width is already at least 98D. Thus at the end the attainable even-step interval has lower endpoint <=D+26Ds<2Q and upper endpoint at least (3D/4)(#sections-s). Condition (2) ensures the latter exceeds 2C_d Q. By (3) the target r_i+r_j is attained.

Use the two actual ticket arms and this single middle traversal. The two arm prices plus the traversal total

    (P-r_i)+(r_i+r_j)+(P-r_j)=2P.

Their supports miss the internal rung choices and one another except possibly at the actual final label, and the endpoint rungs were never used by the middle traversal. This is an actual power passage between different external sites, or a simple dyadic circuit at a repeated site. The argument has replaced both end signed intervals by **fresh power-offset tickets**, at a logarithmic factor cost in the number of available rungs. It does not require the full arm menus to contain long intervals, to have bounded relative gap, or even to be the same on different rungs.

## 3. The sparse-gain large-price branch transfers too

Use the other setting of [sparse apex gains](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/sparse_apex_gains.md), preserving its actual longest path P_0, saving set K, the two oppositely ordered unit rails, and proper oriented menus with difference gcd one or two and maxima in [D/2,6D] (the original lower proper-price requirement suffices). Thus D→infinity, D<=m<=D^1.01, |2K|<=D^.01, n>=D^.98, where m is the length of P_0. Replace the signed-cost end-arm condition by ticket arms with overpayment at most W=O(m), as in the joint argument. Assume log(2+P_*)=D^{o(1)}, as holds in the intended large-price case where the ambient L=D^{o(1)}.

For the tickets now take Q=ceil(D^1.96), which eventually dominates W. The direct finite order license holds since the other rung supports have order Omega(nD)>=D^1.98, while each donor ring costs at most C_d Q beyond its own arm support. The number of power colors is at most log_2(2+P_*+C_d Q)=D^{o(1)}. Choose the two same-power, same-parity endpoints as above. They leave at least D^.975 interior records for sufficiently large D.

Repeat the original two-list calculation *between those endpoints*. It uses only the still-preserved longest-path savings of the proper rung choices, not the endpoint arm intervals. The first half of the available pairs has at least a fixed multiple of D^(.975-.01)=D^.965 pairs with a common sum of savings, so it contains the two lists of r=ceil(D^.95) pairs needed in that calculation. Their gain ordering (formula (1) of sparse apex gains) is strict with even differences. The first coupling fills a progression of step h=O(D^.05), and the second coupling produces width at least D^1.6. Using h further untouched pairs with their available difference gcd one or two fills the even residues, exactly as in that proof. Its possible parity correction discards a single couple; the offset remains even. The resulting even progression has lower gain O(D(r+h+1))=O(D^1.95), width greater than 30D. The remaining Omega(D^.975) pairs, grouped to give even positive gains of at most 26D, extend it to upper gain Omega(D^1.975). Including the initial A span <=D, the actual middle progression has lower price O(D^1.95) and upper price Omega(D^1.975). Therefore it contains every price of its required parity in

    [2Q,2C_d Q].

In particular it contains the two chosen ticket offsets' sum. Their parity and equal power give the same simple conclusion 2P through the original apex (or a power passage between actual labels if the support setting allows distinct labels). None of the signed interval bounds on the two end arms has entered. The numerical exponent separation matters: the new coloring loses D^{o(1)} rungs, not the fixed power needed for the two-list argument.

## 4. What this changes in the one-apex program

In the small-D branch of [one-apex count](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/one_apex_count.md#one-induction-cost), the original packets of ceil(F' L^5) rungs suffice for (2): s=O(F' L^2), the actual end-arm charge satisfies W=O(D) by the fixed-prefix/ordinary-chain geometry, and L_*=O(L). Its slack by two powers of L absorbs the extra color selection. Thus the packet/opening payment can use arbitrary raw chain spectra on its end arms.

In its large-D branch with F'<=D/L^30 and n>=D/L^16, use W=O(m), m<=D^1.01 and L=D^{o(1)}. The right side of (2) is O(L(F' L^2+m/D+1))=O(D/L^27+L D^.01)=o(n). So this branch also loses no asymptotic force. The sparse-gain branch with F'>D/L^30 is handled by Section 3. These are the original three packet scale regimes, with the end arms' raw (W) or (V) hypothesis deleted.

The remaining requirements of one-apex count are **not** discharged here. Most importantly:

* the positive matching extraction still requires the small-matching/marked-site exclusion under arbitrary raw arms;
* the individual selected oriented menus still require a difference gcd of one or two (the new ticket parity only pays step two), and the required signed growth when not in the sparse-gain case;
* every ledger of disjoint successful folds still has to supply the asserted physical rungs and exterior support order.

Consequently this is not an unrestricted one-apex growth theorem or absolute logical circumference bound. It removes the old signed-cost-one end-arm *conclusion* from the two packet arithmetics, where that conclusion was previously treated as essential. It suggests using the same offset comparisons rather than fixed arm intervals in other bounded-mean interpolation arguments, with genuine parity and order tests kept explicit.

## 5. Exact power access survives on every true ordinary arm chain

There is also a direct substitute for the *power-access* part of V, distinct from the ticket comparisons. Suppose an actual serial arm consists of k>=1 ordinary raw bodies and u real unit edges with 0<=u<=k+1, including its outer leads. Assume its full open support has order at most N and each constituent raw body is strictly below N. Then its genuine arm menu contains a power of two, allowing 1 and 2. In fact, for every integer 0<=j<=u the menu contains P_j+j for some power P_j>=1.

Set u'=u-j. For k>=3, close fresh copies of its k raw bodies cyclically, using u' ordinary joins if u'<=k (identifying the remaining interfaces). If u'=k+1 use ordinary joins at all interfaces except one two-step join through one bivalent vertex. The graph is simple, has all degrees at least three except possibly that one bivalent, and order sum_i(|Y_i|-1)+u' at most one less than the original open support. The one-defect test forces a dyadic that traverses every constituent. Restoring u rather than u' gives the displayed price. For k=2 the same construction works when u'>0. If u'=0 the two bodies share both poles; if both have a direct pole edge, price 1+1 gives P_j=2 in the comparison sum, and otherwise there is no duplicate edge and the ring is simple with the same strict order argument.

For k=1 there are three cases u'=0,1,2. At zero, a direct pole edge or common neighbor supplies price one or two; otherwise identifying the two poles is a simple smaller comparison and any forced dyadic newly using the identification opens to a genuine pole passage. At one, a direct pole edge supplies P_j=2; if none, adding the edge is a smaller allowed comparison. At two use a fresh bivalent joining the poles, again strictly smaller than the original open support. The bare unit arm k=0 has the power one directly.

Thus the **existence of a power access on every nonempty ordinary chain arm** does not need a raw interval assumption. This includes a direct bare unit. The shifted-price conclusion is only for shifts supplied by the actual join cost; the powers may differ at different shifts, and the result does not produce an interval. In the [weak marked apex law](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/weak_apex_law.md#two-recurrence-calculations) the second recurrence calculation, for bare paths with a fixed independent change not divisible by four in every gap, uses only a power on each chosen terminal. That arithmetic and its parity condition are therefore available with arbitrary true ordinary chains of the above structure. The first recurrence (active changes with unbounded mean price) and the deterministic short-spacing/congruence conclusions in [V marked law](https://github.com/EvanDashRust/Conjecture-Killers/blob/d91dae5f3edaef30d11fa26ad9a3cb704ac94e7b/Research/Erdos64/work/astra63/v_marked_law.md) still require separate work. In particular one cannot use these shifted power accesses as if they were the prior cost-one full intervals.

## Controls

The [deterministic controls](Pass-474-controls.js) check donor-copy order and offset inequalities, actual arithmetic ticket identities on synthetic menus when a forced dyadic is present, equal-power/parity color selection, appendable even progressions reaching the ticket targets, and sparse exponent margins. [Receipt](Pass-474-controls.txt). They do not independently prove the fresh-graph order comparison or the prior packet and sparse-gain arithmetic. No new Lean proof, numerical absolute K/M bound, global ceiling or solution is claimed.
