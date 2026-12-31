# Sharp defect density when a sparse vertex deletion leaves high girth

31 December 2026 UTC. This sharpens the defect counts of [marked high-girth density](marked_girth_density.md) by a different weight and the [nonbacktracking strand test](branch_access_law.md). It uses the protected links of [robust two-step §4](robust_two_step.md#4-the-palette-through-sixteen). The finite endpoint comparison in §3 is computer-assisted. There is no hypothesis on an order minimum. All graphs are finite and simple.

## 1. Statement

Let \(G\) be dyadic-free of order n tending to infinity, with a set X of \(o(n)\) vertices whose deletion leaves girth tending to infinity. Use infinite girth for a forest. Let b count degree two and \(l_0,l_1\) count degrees zero and one. Then
\[
                  b+ \tfrac32 l_1 +2 l_0\ \ge\ n/2-o(n).          \tag{1}
\]
The coefficient of \(l_0\) can immediately be reduced to \(1/2\) by first omitting isolated vertices. In particular \(b\ge n/2-o(n)\) if there are only \(o(n)\) sites of lower degree. In general
\[
                          b+l_1+l_0\ge n/3-o(n).
\]
Both proportions are best possible.

For sharpness use a long path, marking positions 0 and 1 modulo four, and attach one new vertex by an edge to every mark. Every cycle length equals a distance between marks plus two, never a dyadic since no such distance is 2 modulo four. Removing the new vertex leaves a tree. Half the sites up to bounded errors are bivalent. For the other example, additionally attach a new leaf at each unmarked internal path site. Now all internal positions have degree three, up to bounded endpoint effects there are no bivalents, and the leaf fraction tends to \(1/3\).

Equivalently for every fixed \(\epsilon>0\), when the left side of (1) is at most \((1/2-\epsilon)n\), there are at least \(c_\epsilon n\) vertex-disjoint cycles of length at most \(C_\epsilon\), for suitable positive constants. Indeed otherwise a diagonal choice of growing cutoffs gives maximal packings whose covered vertex sets serve as X of size \(o(n)\). On a bounded-order subsequence their union would eventually be empty, leaving a forest, where (1) holds without error by the degree sum. The same conclusion holds below either of the sharp thresholds with fixed slack, and for the reduced coefficient on isolated sites.

## 2. Capped degree and pendants

For a graph F marked at a subset A, use effective degree \(k_v=d_F(v)+{\bf1}_{v\in A}\). Put
\[
   \phi(0)=-1,\quad\phi(1)=-1/2,\quad\phi(2)=0,\quad
                   \phi(k)=1\quad(k\ge3),\qquad
   \Phi(F)=\sum_v\phi(k_v).
\]
Induced subgraphs keep all vertex marks. Write \(W(v)=2\phi(k_v)-1\), and use \(W(U)\) for sums, taking the indicated degrees with incident edges to the exterior included. Put \(F_0(U)=2|A\cap U|-|U|\).

Assume two distinct marks cannot be joined by a simple path of length two, six or fourteen. Then on a tree \(F_0\le2\), by [the positive pendant table](apex_strand_tree.md#2-recording-pendant-branches). Recall that a positive rooted tree, meaning \(F_0>0\) in every rooted descendant subtree, has a mask of distances to marks measured at its parent, discarding distances above fourteen. It belongs to the following list.
\[
\begin{gathered}
 \{1\},\ \{1,2\},\ \{2,3\},\ \{2,3,4\},\ \{3,4,5\},\
 \{2,3,4,5\},\ \{1,4,5,6\},\\
 \{3,4,5,6\},\ \{2,5,6,7\},\ \{3,4,6,7,8\},\
                         \{2,4,5,7,8,9\}.
\end{gathered}
\]
Every mask contains 1, 3 or 7. The [checker](check_strand_shadows.py) rechecks this as an upper certificate by induction on height, using the weight ceilings of that table. Child masks must be pairwise compatible, including with a possible mark at the parent. No two equal masks are compatible, so subsets suffice. Removing nonpositive descendant trees can only help an upper bound on \(F_0\).

On a tree with one incident edge to its exterior at the parent, \(W\le0\). Indeed prune every unmarked leaf, including the root if its only remaining neighbor is the parent. Each pruning removes weight \(-2\) and costs at most two at its remaining neighbor, by the unit Lipschitz bound on \(\phi\). On a nonempty remainder all effective degrees are at least two, whence
\[
                  W\le F_0-2\le0
\]
by summing \(\phi(k)\le k-2\) and using the one exterior edge. If the remainder is empty the assertion is immediate. With no exterior edge a tree likewise has \(W\le0\), allowing an isolated site at the last step, and using \(W\le F_0-4\) on any nontrivial remainder. Thus \(\Phi\le |V|/2\) on forests.

Consider a strand of length d between two sites, keeping all pendant trees at its strictly internal positions. The internal sites and pendant interiors have no other incident edges. Each position with its pendants contributes at most one to W. It contributes at most minus one unless the site itself is marked or an incident pendant has \(W\ge-1\). In this latter case the pendant after the unmarked-leaf pruning is nonempty, since the very last removal of the sole vertex would have strict gain two for the pendant alone. Thus its pruned \(F_0\ge1\). Removing descendant trees of nonpositive \(F_0\) now leaves a positive tree, with one of the displayed masks and using only actual marks.

At each position contributing above minus one take just one symbol, either the mask \(\{0\}\) when the site is marked, or one such pendant mask. All other positions take the empty mask. No positive lower bound on the contribution at a position is needed. For r nonempty symbols the total weight of this strand, ignoring both endpoints, satisfies
\[
                            W\le2r-(d-1).                         \tag{2}
\]
The crude bound \(W\le2\) holds on the whole decorated interior even before (2). Prune unmarked pendant leaves and use \(\phi(k)\le k-2\) on the remainder. This connected tree has two exterior incidences, giving \(W\le F_0\le2\).

## 3. Oriented positions on one strand

Take \(d\ge3\), excluding \(4,8,16\). Assume the bounded masks of §2 satisfy the conclusion of [the strand test](branch_access_law.md#1-the-assertion). In particular for
\[
             S=\{\, \pm i +a+1\bmod 2d :
                         a\text{ in the symbol at }i\,\}
\]
no sum of two elements, allowing equality, is a residue of arbitrarily high powers of two. Such a residue R exists and is even. The involution \(x\mapsto R-x\) on the \(2d\) residues has two fixed points, neither usable, and at most one element per other pair belongs to S. Thus \(|S|\le d-1\). We show that \(W\le-1\).

At odd d there can be no nonempty symbol. Indeed choose \(a\in\{0,1,3,7\}\) from the symbol. The sum of its opposite signed residues is \(2(a+1)\), recurrent modulo \(2d\) by periodicity of powers modulo d. For even d we show
\[
                               |S|\ge 2r .                        \tag{3}
\]
Since \(d-1\) is odd, this gives \(2r\le d-2\), enough in (2).

At \(d<20\) even, the two-part of d is at most four, by the exclusions. No symbol can contain 3 or 7 since \(2(a+1)\) would again be recurrent modulo \(2d\), by factoring off its two-part. Thus every nonempty symbol contains 0 or 1. Use that value a for its two images, omitting the common shift one in what follows. Equal-sign collisions would give a pair of marks at distance two, and opposite-sign collisions are impossible since \(2\le i+j\le2d-2\) and the chosen a's differ by at most one. The two signs at the same position are distinct. This proves (3) here.

For \(d\ge20\), first assign two images to each nonempty symbol in positions \(7,\ldots,d-7\). Use \(\pm i+a\) with a the **least** member of its mask in \(\{0,1,3,7\}\). These images are all distinct. For an equal-sign collision at different sites the distance between the two actual marks would be \(2\max(a,a')\), one of \(2,6,14\). A multiple of \(2d\) cannot intervene in that comparison since the same-sign integer range has length below \(2d\). Opposite signs cannot meet since the sum of the two positions lies in \([14,2d-14]\).

At the left end use the residue window \([-6,13]\), and at the right end the disjoint translate \([d-6,d+13]\). Every assigned image in the left window comes from a position at most thirteen. Indeed for \(i\ge14\), the chosen a is at most seven, and no \(i\le d-7\) can come back to the window by wrapping. Use the following local calculation on the first thirteen symbols.

* At each of positions one through six count two units owed for a nonempty symbol. Offer every image \(\pm i+a\) lying in the left window, for **all** members of the mask.
* At positions seven through thirteen offer only the assigned images in the window, and count each one in the amount owed.
* Among all words on the thirteen symbols, including the empty symbol, forbid \(a+b+j-i\in\{2,6,14\}\) at positions \(i<j\) with respective mark distances a,b. In every surviving word the number of different offered integers is at least the amount owed.

This last finite step is proved by [exhaustion](check_strand_shadows.py). The number of valid words at each length from one to thirteen is
\[
 13,48,147,391,946,2235,5134,11145,22621,
                       43994,83276,151775,268816 .
\]
The direct implementation checks each new pair against the earlier symbols using these distances and forms the ordinary set of integers offered. An independent implementation keeps the mask of previous marks as viewed from the next position through distance fourteen and the set of integers already offered. Only the largest outstanding total owed for the same masks is needed. Its 134,398 final states also have no shortfall.

Apply the same calculation from the right, translating by d. The orientation signs there are exchanged. The window counts pay the first and last six positions and every assigned interior image in either window. Remaining assigned images outside the windows are distinct. This proves (3) and the strand weight bound.

## 4. A uniform marked-graph implication

Fix \(\epsilon>0\). There exists a **finite** j depending on \(\epsilon\) only such that for every fixed degree bound \(\Delta\) the following holds at sufficiently high girth, with the girth threshold allowed to depend on \(\Delta,\epsilon\). In a dyadic-free graph F of degree at most \(\Delta\), mark any set A with no simple marked-to-marked path of length \(2^i-2,\ 2\le i\le j\), between distinct marks. Then
\[
                           \Phi(F)\le(1/2+\epsilon)|F|.            \tag{4}
\]
The independence of j from \(\Delta\) will matter for the final projection.

Suppose not. For each integer \(j\ge4\) take a fixed \(\Delta_j\) and counterexamples of arbitrarily high girth with that degree bound. We first work with **one such fixed j**. Choose an irrational \(\lambda\in(1/2,1/2+\epsilon)\), \(0<\xi<\lambda-1/2\), and an integer \(s_0>64\) such that
\[
 f(s)=\lambda-\xi/(1+\log s),\qquad
                               (s-64)f(s)>s/2\quad(s\ge s_0).
\]
The constants here are common to all j. Take an induced H of least order \(N\ge s_0\) satisfying \(\Phi(H)\ge(N-64)f(N)\). This N is just the selected order, unrelated to any Erdős–Gyárfás minimum. It tends to infinity by the forest bound. By deleting a vertex we have \(\Phi(H)\le\lambda N+O_{\Delta_j}(1)\).

For nonempty \(U\subset H\), \(s=|U|\le N/2\), with exterior neighbor set B of size h, minimality and monotonicity of f give
\[
      p(U)=\Phi(H)-\Phi(H-U)>s f(N).
\]
On the other hand
\[
           \Phi(H)\le\Phi(H-U)+\Phi(H[U\cup B])+3h.
\]
Only the sites in B are shared, and the error per site is at most three by \(-1\le\phi\le1\). Thus for \(s_0\le s+h<N\),
\[
    (h-64)f(N)+3h>(s+h-64)\big(f(N)-f(s+h)\big).                  \tag{5}
\]
In particular \(h\le2\) implies \(s+h<s_0\). If \(s\ge s_0,\ h\le s/2\), the right side is at least a positive constant times \(s/(1+\log N)^2\), using \(s+h\le3N/4\). At \(s<s_0\), \(h=0\) would contradict the forest bound and \(p(U)>s/2\). Therefore H has vertex expansion at least \(1/t\) with \(t=N^{1/1000}\).

## 5. The reduced graph and the diagonal choice

Use [the robust link exclusion](robust_two_step.md#4-the-palette-through-sixteen) and [the small-side decomposition](marked_girth_density.md#3-the-kernel-at-robust-sites) in H. There is an induced J missing at most \(t^{83}\) sites, with expansion at least \(1/(2t)\), with no protected link of length \(1,2,4,8,16\) between robust sites. A robust site remains in the component larger than half of J on deleting any two or fewer other sites. Maximal connected nonempty sides of size at most \(|J|/2\) with at most two exterior neighbors have size at most \(4t\). They are disjoint and nonadjacent, and the robust sites are precisely those outside the sides. To recall the check, the union of adjacent disjoint sides saves at least one exterior neighbor from each. For overlapping incomparable sides their intersection has at least two exterior neighbors by connectedness, so their union has at most two by submodularity of closed neighborhoods minus the set sizes. Each such union is still small. A nonrobust site lies in some small component of a deletion, and any small side is separated by deleting its exterior neighbors.

Mark as dirty every J site losing an H neighbor. The sides meeting dirty sites have total size \(O_{\Delta_j}(t^{84})=o(N)\). Every clean side U has all its H incidences and has size \(s<s_0\) by (5). Since p is half integral and \(s\lambda\) is not, for some fixed \(c>0\) and all large N,
\[
                                p(U)\ge(\lambda+c)s.
\]
There are \(\Omega_{\Delta_j}(N)\) robust sites. Otherwise take a subsequence with only \(o(N)\) such sites. The sum of p over clean sides would be at least \((\lambda+c)(N-o(N))\). Their contributions on the actual sites of the sides are disjoint. The extra losses in p at exterior neighbors sum to at most the number of edges from these sides to the robust sites, since \(\phi\) is 1-Lipschitz. That number is \(o(N)\) for fixed \(\Delta_j\). All other H sites have total weight \(o(N)\), contradicting \(\Phi(H)\le\lambda N+O_{\Delta_j}(1)\).

On the robust sites form the simple kernel K with an edge for every pair that appears as the exterior neighbors of some side. There are no direct edges by the link exclusion. Thus \(3\le\deg_K\le\Delta_j\). For the lower bound, deleting the neighbors of a site of degree at most two in K would separate it from all other surviving robust sites in J, impossible by their definition. Use a representative side for every edge, preferring a clean one. Each clean side with both its exterior neighbors, or with just its single one, is a tree when only its own incident edges are used, since the girth tends to infinity and \(s<s_0\). Two clean sides cannot have the same two neighbors, since their two paths would close a bounded cycle. A clean one-neighbor side contributes \(W\le0\) by §2. A clean two-neighbor side is precisely a decorated strand of §3, its length bounded by \(s_0+1\) and excluding the five protected lengths. Importantly its tree uses the full stars of all interior sites. Endpoint degrees are charged separately.

Call a clean representative bad if its **actual** \(W\) exceeds minus one. Write k for the number of edges of K and a for its order. Since every clean strand contributes at most two by §2, the number z of bad representatives satisfies
\[
              (2\lambda-1)N-o(N)\le 2\Phi(H)-N
                       \le a-k+3z+o(N),\qquad k\ge 3a/2.          \tag{6}
\]
The error pays the omitted and dirty-side sites at weight at most one each and one missing negative unit per dirty representative. There are no other clean two-neighbor sides. In particular \(z\ge c_1 N\) eventually for an absolute positive constant at fixed \(\epsilon\), **independent** of j and of \(\Delta_j\). Also \(k\le N\), since every edge has a separate nonempty side.

We now choose one graph sufficiently late for each j. Require (6)'s lower bound on z. Flag both endpoints of every dirty representative. At each fixed j, the proportion of directed kernel edges arriving within distance \(2^j+10\) of these endpoints tends to zero by bounded degree and the preceding size estimates. Require this proportion below \(1/j\). Also require original girth above \((2^{j+1}+30)(s_0+1)\). Outside the flagged neighborhoods, every kernel ball of radius at most \(2^j+10\) is treelike by lifting a possible breadth-first cycle. These choices use the fixed degree bound only **before** the diagonal choice.

On the diagonal, assign length one to dirty representatives just for the nonbacktracking walk. Every mark path through clean representatives in the good neighborhoods is a genuine path of the marked graph. For each fixed exponent the corresponding mark distance is excluded eventually. The [strand test](branch_access_law.md) therefore applies with the exceptional-vertex convention there, even though degrees need no longer be bounded. Take the actual marked positions through depth fourteen on the clean strands. Section 3 shows that all but \(o(k)\) clean strands have \(W\le-1\), contradicting \(z\ge c_1 N\). This proves (4).

## 6. Lifting to arbitrary degrees and a sparse deletion X

Use the [fixed-power projection](marked_girth_density.md#4-passing-to-arbitrary-degrees). We recall the constants to specify their order of choice. Let C satisfy \(e(G')\le C|G'|\) for every simple dyadic-free graph, as follows from the [average degree theorem of Liu and Montgomery](https://arxiv.org/abs/2010.15802). In particular a collection of paths of a fixed power length at least two between different members of Y, with disjoint interiors outside Y, has at most \(C|Y|\) members. A duplicate pair doubles and any dyadic cycle in the simple projection lifts at this power multiplier.

Fix \(\epsilon>0\) and the corresponding **degree-independent** j of (4). Fix an arbitrarily small \(\eta>0\). Choose a degree threshold \(D\ge4\), bounded in terms of \(C,\eta\), with \(D|\{v:d_G(v)>D\}|\le\eta n\). Such a choice exists since summing the left sides over successive dyadic D charges each vertex less than twice its degree. Put \(Y=X\cup\{v:d_G(v)>D\}\) and write \(h=|Y|\), so \(Dh\le\eta n+o(n)\).

For every power \(2^i\) with \(1\le i\le j\) take a maximal system of paths as above on Y. Write T for the union of their open interiors. Thus \(|T|\le C2^{j+1}h\). In \(F=G-(Y\cup T)\), mark A at sites with a neighbor in Y. No site of F has two such neighbors by maximality at price two. If different marks were joined in F by a simple path of length \(2^i-2,\ 2\le i\le j\), adjoining their two Y edges would give a dyadic at one label or another available path between distinct labels. Thus (4) applies at the fixed upper bound on D, since F has high girth.

The effective degrees in F differ from the original degrees at its sites only by the omitted edges to T. These cost at most \(D|T|\) altogether since T is outside Y. Paying also at most one per removed vertex gives
\[
             \sum_{v\in G}\phi(d_G(v))
                  \le \Phi(F)+D|T|+|T|+h
                  \le (1/2+\epsilon)n+O_{j,C}(\eta n)+o(n).
\]
First send n to infinity with all cutoffs fixed, then \(\eta\) to zero and finally \(\epsilon\) to zero. Since the left side equals \(n-b-\tfrac32l_1-2l_0\), this proves (1).

The [finite checker](check_strand_shadows.py) and [receipt](check_strand_shadows.txt) concern the pendant certificate and endpoint inequalities. Run with Python 3.10 or newer and assertions enabled. They do not formally verify the asymptotic proof, the graph constructions or the upstream expansion lemmas.
