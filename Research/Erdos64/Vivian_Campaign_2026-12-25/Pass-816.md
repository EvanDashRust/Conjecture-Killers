# Pass 816 — Broken Chain: exact series ring, additive selective absorption, and all-shortening witness constraints

**Status: the large-gap receiver is now forced by uniform finite-test inputs in the Pass 815 corridor branch; no absolute series-class bound yet.** This is the first pass under Operation Broken Chain. It revisits [Pass 668](Pass-668.md) without its disputed uniform ordinary proportional margin, repairs selective absorption for a bank of bounded actual pieces, isolates the maximal class's physical components, and records the entire family of deletion/contraction comparisons. A deterministic abstract countercontrol demonstrates why that family **alone** cannot prove a ceiling: even all of its shifts and deletions can be satisfied by a suitably fragmented receiver. This is not a graph counterexample. The remaining question is to destroy the physical receiver.

## 1. Exact maximal series ring and reassembly

Let H be the vertex-minimal one-defect graph of order N (if one exists), 2-connected and thus bridgeless. For distinct actual edges e,f, deletion of both disconnects H exactly when every simple cycle containing e also contains f. Indeed H−f is connected, and e is a bridge of it exactly when no cycle through e avoids f. The condition is symmetric by the same cut. Hence the relation, including equality, is an equivalence relation.

Let Q be one whole nontrivial class with m≥2 edges. Delete all these edges and contract every remaining actual connected component. The quotient is connected and bridgeless (a quotient bridge would be an H-bridge). A quotient simple circuit lifts to an actual simple cycle using those Q-edges: choose a simple passage between the two appropriate ports in each visited component, trivial when the ports coincide; distinct original components are disjoint. A two-edge parallel circuit is valid because original H is simple and the two passages cannot both be trivial. A loop would lift to a cycle using only one Q-edge, impossible. By series equivalence every circuit uses all Q-edges. Thus the actual quotient is exactly one cycle (parallel pair if m=2), with m physical connected pieces.

Each piece has exactly two Q-incidences. If it is nontrivial its two actual ports are distinct (otherwise deletion of the common port disconnects H). A singleton has degree two in H and must be the sole genuine defect q. For m≥3 permutation and reversal of these actual pieces around a ring of one joining edge per interface preserve simplicity, all actual degrees, order, size and exact cycle lengths: all internal cycles stay unchanged, and a cross-cycle necessarily uses one independent terminal passage in each component and every joining edge. This does not move q inside a different piece.

There is a useful additional property of the **maximal** class: no nonsingleton physical piece has an internal bridge. If an internal bridge did not separate its two ports, it would be a bridge of H. If it separated the ports, every cycle using Q would traverse it, and every cycle through it would pass outside the piece using Q, so it would itself belong to Q. Both are contradictions. Consequently a nonsingleton piece has minimum degree at least two internally; q cannot be its port (that would leave it of degree one). Any articulation of a physical piece separates its distinct ports into exactly two sides, otherwise H−x would disconnect a part with no class incidence. Thus its real block tree is a serial chain of nonbridge blocks only, with identified contacts at the joints. No entire piece is assumed 2-connected.

An ordinary piece (not containing the original q) has both ports exactly bivalent inside it and all other sites full by strict order less than N. The exceptional piece either is singleton q or has q internal, at most one further bivalent beyond its ports. Both port degrees are at least two (possibly one high). The [site-deficit finite additive comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/site_deficit.md), already implicit in Pass 668's one-spare bound, gives maximum at least twice minimum for this piece; its total deficit relative to the two specified terminals is just one. This uses the strict finite additive detour inputs, not damaged_margin's disputed positive uniform slope. For a singleton use terminal price set {0}.

For each piece write X_i=1+L_i for its actual charged terminal price menu (one real link charged to that piece), a_i=min X_i, b_i=max X_i. Then
\[
                        S=\sum_i X_i
\]
is exactly the physical set of cycle lengths using the class, and avoids all dyadic values. An ordinary menu has b_i−2a_i≥2 by the finite full_third comparison and a genuine pair of consecutive options by unit_passage. The single exceptional charged menu has b_0−2a_0≥−1. If H has no defect all pieces are ordinary. This section confirms the exact-ring geometry from Pass 668 and clarifies the bridge-free maximal-piece condition.

## 2. Maximal pieces cannot themselves be long identification-dominated chains

Let a nonsingleton physical piece have order w and k actual nonbridge blocks. We claim k=o(w) uniformly as w grows, independently of H,N and of whether the piece contains q.

If k≥εw for some fixed ε>0, discard its first and last blocks and at most the one block containing q if present. Here q cannot be an articulation in a bridge-free block chain (such a joint would have degree at least four). Among the remaining blocks there is one contiguous run of at least (k−3)/4, so for large w at least εw/5 ordinary blocks. Each has just two bivalent contacts by the strict sub-N comparison, and no global low site in its interior. Their joins are all identifications, never bridges. The run forms a genuine private full-star corridor with an actual exterior return around the rest of the class, and order at most w. Its block count is a fixed positive fraction of its own order, and grows without bound. But [Pass 815](Pass-815.md) bounds its number of identified joins by o(its order) in the actual vertex minimum. Contradiction. All applications are to full physical runs below N, not to an arbitrary formal menu.

The piece has at most three actual low sites (two ports and q), and its k nonbridge blocks are o(w). Apply the weak local path estimate of Pass 806/808 to a longest actual terminal passage, splitting at real articulations:
\[
                     p+1\le\gamma w+C_\gamma(5+k).
\]
For every fixed tolerance this proves uniformly
\[
                      p/w\longrightarrow 0
                 \quad\text{in large maximal-class pieces}.      \tag{1}
\]
In particular a component whose actual terminal menu must carry a large gap has not merely large order but order superlinear in its gap along growing gaps. This is a qualitative conclusion; no numerical power saving is asserted.

## 3. Repaired selective absorption for a bounded-piece bank

Assume a class contains h ordinary pieces, each of physical order at most a fixed K (take K≥3). Their charged max prices and gaps are at most K. Choose K of them for a literal seed: pick an actual unit pair in every one, supplying a full integer interval of width K. The two endpoint losses from those seed pieces' true extrema are at most K². Add all remaining bounded pieces by their full menus. When adding any integer menu of maximum adjacent gap no greater than the current interval width plus one, successive translates overlap or abut, so the entire interval extends to the true new extrema (subject only to the already paid endpoint losses).

Now keep greedily absorbing **any** remaining ordinary or exceptional menu whose largest adjacent gap is at most current width plus one. Let I be the absorbed indices, h_I the count of absorbed ordinary pieces, B_I the sum of their charged maxima, and [l,u] the resulting full interval of actual sums. Compared to the true extrema of the absorbed menus both endpoint losses are still at most K². The *finite additive* margins, without any positive uniform proportional slope, give
\[
       E=u-2l\ge2h_I-3K^2-1,\qquad
       W=u-l\ge B_I/2-2K^2.                                   \tag{2}
\]
The exceptional piece if absorbed loses at most one signed unit; its width contribution is nonnegative. If no menu remains, for sufficiently large h the signed excess is positive and the entire interval of actual cross-cycle lengths spans a power of two, contradiction.

Let T be the set of unabsorbed menus, and A_T their total charged minimum. Fix them at their minima; [l+A_T,u+A_T] is an actual consecutive cycle interval of H. Since H avoids powers of two, for large h
\[
                         A_T>E\ge2h_I-3K^2-1 ,
\]
and every i∈T has
\[
                         g(X_i)>W+1\ge B_I/2-2K^2+1.           \tag{3}
\]
Here g(X) is the greatest consecutive gap of the true sorted integer menu, zero for a singleton. This is the finite-test **qualitative/additive repair of Pass 668 §5** in the bounded-order good-bank case. It does not restore the graph-independent linear-in-G bound (4) of that earlier pass for arbitrary cheap-gap but arbitrarily expensive menus; that argument used a uniform proportional margin.

Pass 815 supplies precisely this bounded-order bank for any hypothetical sufficiently large completed near-linear ball |B_R(o)|≤A(R+1). Its clean corridor has g ordinary nonbridge blocks≥c_A R, total order O_A(R), and f=o_A(R) identifications, hence j=g−1−f joining edges in one actual maximal series class. Every internal run between two consecutive corridor joining edges is one full physical component of H−Q: it has only those two exterior incidences, and no edge inside a nonbridge block can be a class edge (such an edge is on an internal cycle). At most f such runs contain multiple nonbridge blocks. Thus at least g−2−2f are singleton-block physical pieces of the ring, all ordinary. By their total order O_A(R), a fixed K=K(A) bounds the order of a linear number h≥c'_A R of those pieces.

Consequently on this exact radial obstruction, (2)–(3) force at least one unabsorbed **actual series component** with terminal gap Ω_A(R), all remaining ones have such a gap, and the remaining minimum prices sum to Ω_A(R). By (1), any such receiver has order/R→∞ uniformly. This isolates the gap in a specific physical two-terminal piece of the ring, not a virtual shell advance, a quotient gap or an arbitrary external subgraph. The remaining pieces cannot all have bounded terminal gaps.

## 4. All smaller shifts and every retained-subring comparison

There is a family of legal smaller-order comparison graphs stronger than considering one contraction. Choose any retained set J of the original pieces containing at least three nonsingleton pieces. Retain or discard the exceptional piece as desired (if discarded the original genuine defect is removed). Reorder or reverse at will, join the retained cyclic order by edges, and select c of its interfaces for identification instead, with 0≤c≤|J|. If singleton q is retained and both its links are identified, it merges the adjacent interface labels into one, still leaving at least three nonsingleton pieces. There is no duplicate edge: different real nonsingleton pieces share at most one interface after the identifications and all port pairs are distinct. Every ordinary port now has degree at least three; merged bivalent ports are high, the optional retained singleton defect has degree two only if neither of its links is identified, and an internal q remains the sole low site. For at least three nonsingleton pieces the outside ring does not identify both distinct ports of any piece. Thus every such comparison is admissible.

Its order is strictly smaller whenever any piece is dropped or c>0. Its internal cycles are unchanged, and any new cross-cycle has exact menu
\[
                           T_J-c,\qquad T_J=\sum_{i\in J}X_i.
\]
Vertex minimality forces a power in this menu. Thus if at least one shortening occurs,
\[
                 \boxed{\forall c\ {\rm legal},\
                           \exists D\in\{4,8,16,\ldots\}:
                           D+c\in T_J.}                         \tag{4}
\]
This includes all smaller shifts of the full ring (without moving q), deletions of arbitrary subsets of ordinary pieces, removal of the original defect piece and combinations of these operations. Contracting a real joining edge is precisely its interface identification. Substitution by cheaper unrelated pieces requires an additional menu-containment proof and is not treated as automatically safe.

Every value in (4) lifts to the **original** sum by independently adding each discarded actual piece's price. For any complement K of retained pieces, if j=D+c∈T_J, the original avoidance requires
\[
                         T_K\cap\{P-D-c:P\ {\rm dyadic}\}
                                           =\varnothing.       \tag{5}
\]
In particular if T_K contains a complete interval [a,b], there is no dyadic in [D+c+a,D+c+b]. It excludes D whenever D−c belongs to [a,b], by choosing P=2D. If J and K are both legal smaller subrings, their uncontracted forced-dyadic spectra are disjoint: D in both would give 2D in S. More generally set W_J(D)={c legal:D+c∈T_J}. For every pair of powers D,E,
\[
    (W_J(D)+W_K(E))\ \cap\{P-D-E:P\ {\rm dyadic}\}
                                      =\varnothing .
\]
Yet each legal shift belongs to at least one such witness set. This is the simultaneous exact family restriction. It does not assume that two different shortenings have the same D, or the same exterior passage. Omission of endpoint-safe conditions on singleton q would not be legitimate for 1- or 2-piece rings; these are deliberately excluded here.

A related predecessor check: take a complete *bounded-bank* interval [a,b] whose upper endpoint misses the true bank max by ≤K². For a witness D+c in S, using a particular actual bank price x and the complementary price y, if c≥K² then x−c≤b. If x−c≥a, D=y+(x−c) would actually occur in S. Hence every such representation satisfies x<a+c. This pins the bank portion of witnesses of the larger shifts near the lower fringe; it does not pin D or y across different shifts.

## 5. Why the algebraic shortening family alone is insufficient

It is instructive to exhibit abstract menus satisfying **all** the legal deletion/identification tests (4) at arbitrarily large m. This is an arithmetic countercontrol, not a claim of physical two-terminal realization.

Let there be h≥3 ordinary charged menus [8,18] (full integer interval). Their total menu is [A,B], A=8h, B=18h. Choose a power of two D>B, and define an abstract exceptional charged menu
\[
       X_0=[D-A+1,D]\ \cup\ [2D-A+1,2D].
\]
It has both parities, unit options, and b_0−2a_0≥−1 by a large margin. The ordinary menus have b_i−2a_i=2 and unit options, consistent with the finite additive numerical constraints. Their original full ring sum is exactly
\[
                     [D+1,D+B]\ \cup\ [2D+1,2D+B],
\]
which contains no power of two.

For any retained ring including the receiver and j of the h ordinary pieces, and c legal identifications, the shortened ordinary minimum is x=8j−c. Except for the original all-kept, no-contraction case, x<A and x≥0 for the intended comparison sizes. Then D−x∈X_0, so D itself is a witness in the shortened menu. Every such admissible subset and shift is satisfied, even with the **same** power D. If the exceptional piece is removed, the nonempty reduced ordinary ring of j≥3 pieces has full interval [8j−c,18j−c] spanning a power of two. Reversal/permutation do not change those abstract prices. These checks encompass the entire comparison family of §4 at arbitrary h, not merely individually chosen shifts.

The receiver's huge gap is exactly the escape from the additive selective-absorption argument. The example does not supply a physical graph or cheaper replacement resistant to all possible new substitutions. Its purpose is to rule out a hoped-for *purely formal* contradiction from (4)–(5) and the finite additive/gcd/unit numerical facts alone. A successful next proof must use additional physical constraints on the actual large-gap receiver, an expansion of legal menu-preserving substitutions, or a genuine strictly decreasing physical descent. Simply demanding increasingly many shifts or assuming different shifts force distinct exponents will not work.

## 6. Next sharper target

Pass 815-type corridors force the bounded ordinary bank, so the receiver from §3 exists unconditionally relative to the finite-test path input. It is a maximal-class physical component, internally bridgeless, containing at most one global defect, and with o(order) blocks and sublinear terminal maximum. Its required gap and minimum collective return price grow at least linearly in the original thin-ball radius. Any physical theorem ruling out this joint configuration (especially for the unique defect component) would remove the thin-ball obstruction. For arbitrary classes without a bounded bank, the old selective proportional-margin proof cannot simply be invoked after the audit. The general absolute class bound is still open.

## Reproducibility

[Deterministic controls](check_pass816.js) verify actual ring cycle spectra and maximal class membership, preserve spectrum under piece permutations/reversals in small synthetic graphs and verify the complete abstract comparison families for §5. [Receipt](check_pass816.txt). The generated graph fixtures are not claimed dyadic-free; abstract menu checks are not graph realization tests. No new Lean certificate or numerical unrestricted vertex ceiling.
