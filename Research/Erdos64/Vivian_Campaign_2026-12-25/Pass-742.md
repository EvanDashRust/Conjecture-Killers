# Pass 742 — bounded-body compression of a slow-growing region

1 January 2027 UTC. **OPEN.** This is a conditional analytic advance, not a new radius exclusion or an end-to-end verified proof of #64. We use Mabel's written bounded-body theorem and weighted-expander theorem, which have not been independently fully replayed. The main gain is that a linear number of small two-contact bodies can be converted into a genuine expander of independently variable physical path lengths. This avoids trying to route through an arbitrary bank of cycles with four or more contacts.

Relation to earlier work: [Pass 448](Pass-448.md) already gives a written conditional bound for the minimum qualifying core used there, at arbitrary degree, by a different clean-ball assembly argument. [Passes 449](Pass-449.md)–[450](Pass-450.md) already use the bounded shores globally, retaining actual contact labels. Here the separate contribution is the local ball/region count, complete-chain contraction with exact physical menus and expansion, and an alternative weighted-expander obstruction for the tunably low-deficit region of Pass 740; it should not be advertised as the first qualifying-core ceiling.

## 1. Scope and exact inputs

Let N be the least order of a nonempty simple graph avoiding all simple cycles of length $$2^j,\ j\ge2$$, of minimum degree at least two and with at most one bivalent vertex. The host H is such a graph, of order N (or an ordinary minimum satisfying the same comparison licenses); all actual graphs below are induced unless stated otherwise. Let U be a proper nonempty region, W its closed neighborhood in H, and write
$$
u=|U|,\quad b=|W\setminus U|,\quad c=e_H(U,H\setminus U),\quad
X(U)=\sum_{v\in U}(d_H(v)-3)_+.
$$
We require |W|≤N throughout the local comparison. We use these results, all pinned at Mabel/Astra commit **4f1a319211d98f46e67c367a7af6d2ab3ade29e9**:

* [embedded_loss.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/embedded_loss.md): under its written fixed-base argument, an absolute unevaluated C≥1 gives |Y|≤C(1+|Z|) for a dyadic-free graph Y of order at most N with marked sites Z, whenever each nonempty unmarked set with at least three sites outside has at least three distinct exterior neighbors. Its finite localization supplies the exact two-contact bodies below.
* [terminal_comparison.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/terminal_comparison.md#no-fixed-congruence-for-terminal-lengths): in a smaller ordinary two-terminal graph the differences of all simple terminal path lengths have gcd one.
* [full_third.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/full_third.md): computer-assisted written three-edge margin B≥2d+3 for the maximum and minimum terminal lengths in such a connected graph through order N+1.
* [weighted_core_cut.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/weighted_core_cut.md) and [bare_expander_core.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/bare_expander_core.md): the weighted-expander reduction, used only in §5 with all its hypotheses checked.

The local counting argument is a specialization of the first input, not a new proof of that input. Sections 3–5 develop the physical contraction and contradiction. The conclusion is conditional on the cited inputs even when its deductions themselves are elementary.

## 2. Slow growth pays for linearly many bounded bodies

Mark W\U, the possible genuine defect, and enough extra sites to have three marks. Assume |W|≥4 (smaller regions are trivial). The number of marks is at most b+3, and unmarked sites have complete ambient stars in H[W]. A shore V is a minimal nonempty subset of unmarked sites having at most two neighbors outside itself in H[W].

The finite localization in embedded_loss gives the following geometry (we repeat the argument to retain actual incidences):

* There are exactly two outside neighbors x,y. A set with at most one permits a smaller one-defect comparison, restoring the sole neighbor and pruning it if it is a leaf. The set misses at least three marks; its unmarked vertices originally have degree at least three. Minimal shores are connected.
* Distinct minimal shores are disjoint: outside-neighbor cardinality is submodular (closed-neighborhood union size minus cardinality), and both nonempty intersection and union have outside-neighbor size at least two. Intersection of distinct intersecting minimal shores would therefore be another shore or contain a smaller one.
* Each x,y has exactly two edges into V. If one had just one neighbor a there, V\{a} would be a smaller nonempty set with at most two neighbors; a singleton V is impossible by degree. Three contacts at one end or the edge xy would give a smaller witness with at most one bivalent, using the complete stars in V. In particular xy is absent.
* A terminal of one shore cannot lie in another open shore: its two neighbors in the first shore would be precisely the outside labels of the second, and those labels must each have two contacts into the second. The only possible such destinations are the two terminals of the first, giving a real square.
* The complete body P=H[V∪{x,y}] has exactly two bivalent sites x,y and ordinary interior degrees. Adding xy makes P 3-connected: a component after at most two deletions missing all surviving terminals must be a proper nonempty subset of V with at most two outside neighbors (each surviving terminal has two contacts); if both terminals were deleted, V is connected. The marked-boundary input directly applies to P with its two terminals marked, because every proper nonempty unmarked set has at least three outside neighbors by minimality, whereas all V has only two outside sites. Thus |P|≤3C.

If there are t minimal shores, mark one extra site in each. Any surviving violation would contain an entire original minimal shore. It follows that
$$
                         u\le |W|\le C(b+4+t).                 \tag{1}
$$
For u≥16C and b≤u/(4C), t≥u/(2C). Thus a slow-growing closed ball or other region cannot save its volume using merely a bounded number of such bodies, each of constant order.

For a 3-connected host there are no violations before extra marking. Then u≤C(b+4) gives b≥u/(8C) for all proper U satisfying the order guard (use b≥1 for u≤8C). This fixed-factor radial consequence is already implicit in Mabel's input and is unevaluated numerically. The important new task is to deal with the bodies in the general 2-connected case.

### Cubic-host private bank

In a host of maximum degree three, distinct complete bodies do not overlap: a terminal common to two would have four distinct edges into the disjoint open shores. If u≥100C and b≤u/(100C), begin with t≥u/(2C). Discard bodies with a terminal in W\U (at most b), a genuine defect terminal (at most one), an exterior label outside U (at most c), or a genuine defect label (at most two). Discard also those whose degree-three exterior label in U loses an edge at the boundary of U (at most 3c, counting possible selected incidences). Since c≤3b, the total loss is at most 13b+3 and at least u/(4C) bodies remain.

Each body now has two terminals of ambient degree three with their unique exterior edges ending at degree-three sites of U whose full stars are in U. The two exterior labels of an individual body are distinct: otherwise restoring their common label gives a graph with just one bivalent site of order at most 3C+1<N. No label has two edges into its own body. Form a conflict graph on retained bodies, joining if labels coincide or one label lies in or has an edge into another body. At a label lying on another body, it is that body's terminal, with both remaining edges into that body; otherwise it has at most two other-body neighbors. Coincident labels are already covered by adjacency. The number of directed conflict charges is at most four per body, so the simple conflict graph has average degree at most eight. The standard random-local-minimum independent-set argument gives at least one ninth of the retained bodies, hence at least
$$
                             u/(36C)                           \tag{2}
$$
independent private bodies. Their distinct exterior labels retain two physical neighbors outside the chosen body union and inside U.

Every retained body has actual terminal length menu A with difference gcd one and two lengths differing by one or two (terminal_comparison), maximum B≥2d+3 (full_third), and when u≥100C it also has a terminal length D−2 for some dyadic D: add a new bivalent site attached to the two terminals to get a strictly smaller one-defect comparison, whose forced dyadic must cross the new site. Paying the two exterior leads gives maximum−2minimum≥1 and a genuine dyadic through length. There is no claim that the dyadic prices of different bodies agree or that the independent bank can already be jointly routed.

## 3. Instead of discarding conflicts, compress all complete chains

We give a somewhat more general version than the cubic bank. Assume U itself is 2-connected, has vertex expansion α up to half its order, and consider a sequence of such regions with
$$
 u\longrightarrow\infty,\quad c+X(U)=o(u),\quad
 \alpha^{-1}\le (\log u)^{O(1)},\quad
 \Delta(H[U])\le(\log u)^{O(1)}.                              \tag{3}
$$
Cubic ambient graphs automatically satisfy the surplus and degree conditions; the cut condition is separate. All estimates are asymptotic for fixed exponents and constants.

From §2 we have t≥u/(2C) for large u. We now retain **all** bodies except those with a terminal outside U, a high ambient degree terminal, a defect terminal, or a terminal whose exterior edge exits U. Here a terminal outside U accounts for two distinct cut edges into an open shore, and the number of high terminal incidences inside U is at most half the sum of high degrees, ≤2X(U). So the total discarded count is at most c/2+2X(U)+1+c=o(u). At least Ω(u) complete bodies remain. Open interiors can contain high vertices, but each retained port is an actual ambient cubic site. These bodies are disjoint and all their actual incidences into the remainder are precisely their two exterior edges. This is why we can contract bodies without deleting or inventing an access.

The body adjacency multigraph (one edge for each actual terminal-to-terminal edge between bodies) has maximum degree two. Its components are chains or rings. A ring uses all exterior leads of its bodies, and so fills connected U. Otherwise every maximal chain of k≥1 bodies runs between two residual labels in R=U minus all retained complete bodies. It uses k+1 actual connecting edges, counting the two exterior leads. With A_i the genuine terminal length menu of body i its exact through-menu is
$$
      A_e=1+\sum_{i=1}^k(1+A_i),\qquad
      p_e-2d_e\ge 2k-1,\qquad |A_e|-1\ge k,\qquad
      p_e\le1+kM,                                           \tag{4}
$$
where addition is a Minkowski sum, d_e and p_e are its extrema, and M=ceil(3C)+1. The margin follows from B_i−2d_i≥3, and the cardinality follows by ordering finite integer sets (|A+B|≥|A|+|B|−1). The difference gcd is one because varying any individual body while all others are fixed includes all its differences. All choices within a chain concatenate into an actual simple path; different chains have disjoint interiors.

Contract each maximal chain to one virtual edge and keep each residual-residual original edge as bare cost one. This gives a multigraph Q on R. Its degree at every residual vertex is its actual U-degree, including edge multiplicities. If |R|≥2 there is no loop: an actual chain beginning and ending at the same residual label would be separated from the other residual vertex by deleting its sole label, contrary to 2-connectivity of U. For |R|≥3 the graph is 2-connected, since paths between residual vertices after any single residual deletion still exist in U and project to paths in Q. Every simple logical cycle, including a pair of parallel edges, lifts to actual simple physical cycles with **all** independently chosen menu sums. A ring or the loop when |R|=1 also has the actual cycle interpretation directly.

Let Δ=max(3,Δ(H[U])). Vertex expansion survives the compression, with loss at most Δ. Indeed let S⊂R, |S|≤|R|/2, and T=R\S. Lift the partition by putting internal chains on their own side and all chains crossing the partition on S's side. The lifted sets are S',T'. The exterior boundary of S' is exactly the Q-neighborhood of S in T. If |S'|≤u/2, U expansion immediately gives ≥α|S| exterior neighbors. Otherwise |T'|<u/2, and each exterior neighbor of T' is accounted for by a crossing Q edge, so there are at most Δ|N_Q(S)\S|. Since |T'|≥|T|≥|S|, we obtain
$$
                         |N_Q(S)\setminus S|\ge(\alpha/\Delta)|S|.       \tag{5}
$$
This proof counts actual cut incidences with multiplicity; expanding a subdivision is not being assumed in the reverse direction.

## 4. A bounded menu cannot hide arbitrarily many bodies inside one edge

Here is a self-contained interval estimate, independent of the deeper inputs. Normalize each bounded individual charged menu to contain 0 and its width w, where 1≤w≤M and its gcd is one. Every residue mod w is attainable by a sum of at most w−1 entries from the menu: in the directed Cayley graph of residues the generators give a strongly connected finite graph, so a shortest route has no repeated vertex. Its represented value is at most w(w−1).

Consequently the sum of k identical copies contains every integer in [w(w−1),kw−w(w−1)]: choose the representative of the desired residue, add enough copies of w to reach the desired integer, and fill remaining places with 0. The count of entries used is at most (w−1)+x/w≤k. Group an arbitrary sum of bounded gcd-one menus by their normalized shapes, at most 2^(M+1) types. Types occurring fewer than 2M times can be fixed at their minima, losing at most 2M² on the upper end for each type. Each other type has the interval just proved and loses at most M² at each end. Adding these intervals yields
$$
 L=2M^2 2^{M+1},\qquad
 [a+L,b-L]\subseteq A_1+\cdots+A_h,                         \tag{6}
$$
where a,b are the full extrema and only a nonempty integer interval is asserted. If no type is common the claimed interval is empty. The huge unevaluated L is a fixed absolute cost given the input C.

For a real logical cycle using t individual bodies in h nonbare chain edges and j bare edges, (4) gives physical maximum−2minimum≥2t−h−j. Apply (6) to the underlying individual menus, translating for all actual leads and bare edges. Thus
$$
                         2t-h-j\ge3L                         \tag{7}
$$
is impossible: the attainable interval after endpoint loss has its upper end at least twice its lower end, hence contains a dyadic ≥4. Its lengths are genuine lengths of one simple physical cycle. A closed ring has margin ≥2t; a loop chain has margin ≥2k−1. Either is forbidden if it contains sufficiently many bodies.

For |R|≥3, put q=|R| and β=α/Δ. Removing one edge of Q reduces vertex expansion of a set by at most one, and leaves the graph connected since Q is 2-connected. From either endpoint of a deleted edge, a BFS ball grows by at least one each step until it has ≥2/β vertices, or reaches more than half the graph. After that it grows by a factor at least 1+β/2 until it exceeds half. The two balls must meet. For any chain edge e, a shortest alternate path in Q−e therefore has at most
$$
              \ell\le 2(\lceil2/\beta\rceil+
                    \lceil\log q/\log(1+\beta/2)\rceil+1)     \tag{8}
$$
edges. Use that path and e as a simple logical cycle (a parallel return is allowed); by (7) its k bodies on e alone must satisfy 2k−(ℓ+1)<3L. In particular every chain has length O(1+L+Δ log(u)/α), which is polylogarithmic under (3).

The small-residual cases cannot support an unbounded region either. If R is empty U is a ring, and if |R|=1 every chain is an actual loop. If |R|=2 nonloop edges must have a parallel alternative because otherwise U has a bridge; loop chains are impossible. Use the ring/loop bound or (7) with a two-edge logical cycle. Each chain then has O(L+1) bodies, and there are at most O(Δ) chains by the residual degree count. Their total order is O(CΔ(L+1)), incompatible with u→∞ and polylogarithmic Δ. These arguments do not attempt to rule out finite small instances.

## 5. Conditional exclusion of large cubic and near-cubic expanding low-cut regions

For large U in (3) the number h of nonbare chain edges is Ω(u/polylog(u)) and q≥2h/Δ is also Ω(u/polylog(u)) (q≤u). Replace each parallel class by a single edge, preferring a nonbare edge. This gives a simple Q_s. It preserves expansion (5), 2-connectivity and the exact independent physical-cycle test. It retains at least h/Δ nonbare edges (each class has multiplicity at most Δ). By (4) each nonbare menu meets the two price inequalities
$$
   p_e-2d_e\ge\gamma p_e,\qquad |A_e|-1\ge\delta p_e,
                 \qquad\gamma=\delta=1/(M+1)>0.              \tag{9}
$$
All maxima p_e are polylogarithmic in u, hence also in q. Choose an integer parameter τ≥max((log q)^4,Δ/α,max p_e,2); it can be chosen polylogarithmic, so τ^300≤q for sufficiently large q. Its occupied dyadic ranges with p_e≥τ^6 are empty. Equations (5), (9), difference gcd one, and the independent physical-cycle test verify the hypotheses of weighted_core_cut and bare_expander_core for Q_s. Those written inputs yield an induced expander J after deleting a set D of ≤τ^145 vertices, with a large entirely bare block. Every surviving nonbare edge lies in one of the disjoint small one-joint sides, each of order at most 4τ away from its joint.

Since Q_s was 2-connected, every nonempty such side has an edge to D: otherwise its joint would already separate that side from the rest in Q_s. Thus the number of sides is at most e(D,Q_s−D)≤Δτ^145, and their total order off the joints is at most 4Δτ^146. Every nonbare edge in J touches a side, and all other nonbare edges touch D. Their original total number is therefore bounded by
$$
                  4\Delta^2\tau^{146}+\Delta\tau^{145}.
$$
This is polylog(u), contradicting h/Δ=Ω(u/polylog(u)). We have thus proved, **conditional on the specified inputs**, the exclusion of any sequence of actual 2-connected regions satisfying (3), the order guard |W|≤N, and u→∞.

In particular a large cubic-ambient core from [Pass 740](Pass-740.md), before deletions, has expansion inverse-polylogarithmic and cut at most its degree deficit o(u); it fits this exclusion if W≤N. For the one-defect minimum host of order N, the order guard is automatic. For an ordinary minimum potentially of order >N it is not automatic. The same proof deals with near-cubic regions of sublinear ambient surplus and polylogarithmic maximum internal degree, not merely exactly cubic ones.

This is a conditional asymptotic obstruction to sustained cheap volume compression. It does **not** eliminate the branch where the low-deficit core stays small inside an arbitrarily large host, nor the arbitrary high-degree/high-surplus branch. The input constants and the sufficiently-large thresholds remain unevaluated. No numerical vertex or radius bound follows merely from this asymptotic conclusion. In particular the ordinary minimum degree-three radius floor remains six, with the residual radius-six case open. We have not obtained a universal fixed-block multiplicative expansion theorem.

## 6. Reproducibility and next step

The deterministic [checker](check_pass_742.js) and [receipt](check_pass_742.txt) test directed residue reachability, interval sums, synthetic chain menu margins, actual cut lifting and residual connectivity on substituted cubic quotients. These are controls of the new elementary deductions, not admissible counterexample graph censuses, and do not certify any of the deeper Mabel inputs in Lean. The collaborator branch heads were unchanged at the 10:30 UTC check.

Next: take the bounded-body bank into the genuine high-degree regime, where terminal sharing and residual degree mass can obstruct the expansion transfer. In particular charge repeated terminals before compression and bound how many rich edges can be hidden by a small number of high-degree deleted sites. Separately test whether the small-core branch forces a global supply of disjoint bounded bodies with recoverable exterior links. Do not treat either as solved.
