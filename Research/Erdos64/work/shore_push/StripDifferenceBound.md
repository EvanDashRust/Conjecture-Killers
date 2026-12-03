# Forcing an exact dyadic from independent disjoint-route increments

Consider a chain of physical cubic sections as in
`MinimumSupportChain.md` and `DisjointSectionSwitch.md`, with two
unit joins at each consecutive interface. The two strands of a
through system must be vertex-disjoint, but their permutation between
the two interfaces is unrestricted. Let n be the total number of
section vertices. Fix an integer d≥1 not divisible by four. Suppose
g sections have two through systems whose total lengths differ by
exactly d. If the physical strip has no simple dyadic cycle,

    g = O_d(n log log(3+n) / log(2+n)).

This is an all-orders constraint; intervening sections may have
arbitrarily large order. No assumption of equal exponents in different
terminal menus is used.

Alternately mark the g qualifying occurrences as anchors and flexible
sections, starting with an anchor. At a flexible section take the
lower weight of its certified pair. At an anchor choose two disjoint
through paths joined by an actual unit rung, which is always possible
by the unit-rung lemma. In each other section fix an arbitrary through
system. The joining edges glue two rails through the strip regardless
of the local permutations. Let X be the sum of the two distances
along the rails from their starts to the two ends of an anchor rung.
These X strictly increase with the anchor, and are at most n because
two disjoint paths use at most n−2 edges. Keep a most frequent
residue r modulo d. The resulting t≥g/(2d) anchors give integer
coordinates x_i=(X_i−r)/d in [0,n], increasing with i. Between
anchors i<j there are at least j−i flexible sections. Closing on
the two actual rungs gives every simple cycle length

    2 + d(x_j−x_i+h),      0≤h≤j−i.

Use the two alternative systems only on whole intermediate sections.
The two rungs connect both disjoint strands at each end, so the result
is one simple circuit for every set of replacements.

Here is a quantitative integer lemma. For a set A of t points in
[0,N], put ρ=t/(N+1), k=ceil(4/ρ), R=1+ceil(20/ρ²).
Suppose positive integers s_1,...,s_k≤N satisfy s_(j+1)≥R s_j.
There exist i<j and two points in A differing by q=s_j−s_i such
that their index difference in sorted A is at least s_i.

Indeed the k translates A+s_i lie in [0,2N]. Counting pairs of
translates through each site and applying Cauchy–Schwarz, their sum
of pairwise intersection sizes is at least

    ((kt)^2/(2N+1) − kt)/2 ≥ (kt)^2/(8(N+1)).

Thus one pair has at least ρ²(N+1)/4 common sites. These correspond
to pairs x,x+q of sites in A. Partition their starts into integer
intervals of q consecutive sites. If a bin contains b such starts,
the interval from any one start to its partner contains all later
starts in that bin and all partners of earlier starts. Its index
difference is therefore at least b. If all index differences were
less than s_i, the total would be bounded above by

    s_i(N/q+1) ≤ N/(R−1)+N/R < ρ²(N+1)/4.

This proves the lemma.

Take N=n and choose the offsets from s=(2^e−2)/d. Since 4 does
not divide d there is an infinite arithmetic progression of e with
this s integral: impose e≡1 modulo the multiplicative order of 2
modulo the odd part of d, taking every e≥2 if that part is one.
The ratios of consecutive positive s on this progression are bounded
by a constant depending on d. Greedy geometric spacing consequently
gives k offsets with largest at most exp(C_d ρ^(−1)log(2/ρ)).
Whenever this is at most n, the integer lemma selects a pair of
anchors admitting h=s_i; its actual cycle has length 2+d s_j=2^e.
In a clean strip this forces ρ log n = O_d(log(2/ρ)), yielding the
assertion (split into ρ≤1/log n and its complement). A purely
arithmetic obstruction when 4 divides d is that all X may have
the same residue modulo four, leaving every displayed length two
modulo four. That observation alone does not construct a graph.

## A section class with a guaranteed eligible increment

Suppose the section has a spanning pair of through paths and every
remaining physical edge is a unit matching rung between the paths.
With at least two sites on each rail and no square, some two through
totals differ by a number not divisible by four. Here the permutation
π matching the ordered rails can be arbitrary. If all weights were
equal modulo four, the alternative pair at each inversion i<j,
π_i>π_j would give

    (π_i−i)−(π_j−j) ≡ 2 (mod 4).

In the inversion graph, each connected component is a contiguous
position block: a position between the ends of an inversion is
inverted with at least one of those ends. The same is true of
the values by inversion of π. Distinct blocks occur in the same
order in both. On a nontrivial component the displacement residues
give a bipartition and no triangle occurs. A site cannot both start
and end an inversion, since that would make a decreasing triple.
Hence the sites are an increasing upper list U of inversion starts
and an increasing lower list L of inversion ends, with a constant
displacement residue on each list. Denote their words in position
and value order by X,Y.

Two adjacent U sites in X have a positive gap in value order
congruent to one modulo four. Gap one gives a physical square, so at
least four consecutive L sites lie between them in Y. The intervals
for different adjacent U pairs are internally disjoint. Consequently
the number of LL adjacencies in Y is at least three times the number
of UU adjacencies in X. Reverse the roles of positions and values
and exchange U,L to obtain the opposite factor-three inequality.
Both counts vanish. The same holds for the two other counts. The
words X,Y both alternate. X starts U and ends L, and Y starts L,
so the corresponding permutation swaps adjacent pairs. There is
again a physical square. If there are no nontrivial components the
permutation is the identity, also giving a square with two sites
on each rail. This proves the eligible increment claim.

In particular, there is a uniform finite bound on the length of a
dyadic-free chain of such sections of any fixed bounded order, with
K4 sections also allowed: adjacent K4 sections give a square, and
pigeonholing the finitely many possible increments produces positive
density for some eligible d in any arbitrarily long chain. The
unrestricted chain may have different section types or unbounded
section orders, and a global graph need not have this decomposition.

## Consecutive full cuts in the actual two-row decoder

In fact every nontrivial section along the FULL mixed-edge chain of
`MinimumSupportChain.md` has an odd positive through increment.
Write H=F−e for the uniformly represented pole and take ALL two-edge
cuts of H. They are exactly the two-edge cuts of J crossed by e,
because H contains J and its other matching links. Each separates
the terminals. Between two successive such cuts let B denote the
whole physical middle. Make C on V(B) by adding an edge f between
the two left tips and an edge h between the two right tips, provisionally
allowing parallel edges. The tips of each pair are distinct because
the two-exterior-contraction K is simple. C is cubic.

C is three-edge-connected. For a nontrivial cut of C of size at most
two, restore the two entire outside pieces of H, putting each on a
side minimizing its joining-edge contribution. A split tip pair
contributes one, with freedom to choose either side. An unsplit pair
contributes zero when its outside piece is put with it. If either
pair splits, put both exteriors on the same side: the resulting cut
of H survives in F, an impossibility. This also excludes unsplit
pairs on the same side. Unsplit pairs on opposite sides give another
terminal-separating cut strictly between the two chosen cuts, since
each of the two new middle parts contains vertices. This proves the
claim. When |B|>2, cubic three-edge-connectivity forces simplicity
and three-vertex-connectivity. For |B|=2 the section is the K4 case.

In C sign all edges negative. A simple cycle through both f,h is
exactly a disjoint through system of B closed with two edges.
This also covers incident marks, for which the common site gives a
zero-edge through route. By DeVos and Nurse, Theorem 1.1, the two
marks have cycles of both signs unless one of their three listed
exceptions holds. The mixed parallel-class exception is impossible
in simple C. The balanced-after-both-deletions exception says B is
bipartite. In the common-vertex v exception C−v is bipartite; then
B−v=C−v and v is a leaf in B, so B is bipartite here too.
Conversely bipartiteness of B fixes the parity of every through
weight by the colors of the four boundary incidences. Thus on the
full chain the weights have both parities precisely for nonbipartite
sections of order greater than two.
[DeVos and Nurse](https://www.journals.muni.cz/eurocomb/article/download/35582/31459/58972)

Every section has total cubic deficiency four. In the actual uniform
decoder, a bipartite section would have equal parts (the two side
deficiencies sum to four and their difference is a multiple of
three and even). Both side deficiencies equal two. The balanced
(2,2) subcubic incidence descent in
`../structural/2026-11-28_independent_expansion.md` excludes every
such uniform descendant with class size at least two. This descent
accepts concentration of the deficiencies. Thus only the two-site
edge section is bipartite on this branch. Two consecutive copies
form a square across the seam.

Here is a size-uniform consequence. Let t=|U|, T the total number of
two-edge cuts of J, and take L≥T/5 on the selected mixed path. Then

    T = O(t / (log(2+t))^(1/3)).

For α=L/t and L larger than an absolute constant there are Ω(αt)
nontrivial sections, of which Ω(αt) have order O(1/α) by disjointness.
Each offers an odd increment at most its order. A single odd
d=O(1/α) therefore occurs g=Ω(α²t) times. In the preceding proof
use scaled coordinate bound N=floor(t/d)+1, giving ρ=Ω(α²).
The multiplicative order of 2 modulo d is at most d (use step
one when d=1). Consecutive positive integral offsets on the chosen
exponent progression have ratio at most 2^(d+1), and the first
positive one is at most 2^(d+1). The largest greedy translate
therefore has logarithm O((d+log(2/ρ))/ρ)=O(α^(−3)). Absence of a
dyadic forces log N=O(α^(−3)); adding log(2d) gives the same bound
on log t. The estimate constrains the distribution of genuine
separators and does not force one to exist.
