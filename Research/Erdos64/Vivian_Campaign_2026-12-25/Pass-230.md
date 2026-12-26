# Pass 230 — All fixed high-column counts: a polynomial closure of the Ramsey obstruction

**Status: OPEN.** This is a generalization of [Pass 222](Pass-222.md), [Pass 224](Pass-224.md), [Pass 225](Pass-225.md), and [Pass 229 addendum](Pass-229-Addendum.md). The previous unresolved case at seven high columns is closed. In fact **for every fixed number t of high vertices on one side of a tight bipartite exterior, the opposite maximum degree is bounded in terms of t only.** We also obtain the corresponding statement for a tight two-defect bipartite exterior, including an unequal-parts version and the rank-minimum comparison setting. These lead to finite *conditional* ceilings using the previously established many-hub bounds. The high-count parameter and the presence of a tight bipartite exterior are still unproved in an arbitrary minimum; no unrestricted resolution, numerical global ceiling, or Lean certification is claimed.

The key is a polynomial on the common kernel that uses both the two-edge and two-zero tests at once. It eliminates **all sizes of the remaining affine family**, rather than classifying the affine edge covers by their ranks.

## 1. Unified tight-cut setting

Here k is the number of permitted bivalent vertices in the comparison class: k=1 for the one-defect minimum N, k=2 for the two-defect minimum M or its rank analogue R. Let X be simple bipartite dyadic-free with parts A,B of sizes a,b, respectively. Assume:
* X has total positive degree deficit 4k, all degrees at least two, and its high vertices (degree at least four) are independent.
* Both part sizes are at least six; this poses no restriction for proving a large opposite-degree bound, and the small-size cases are treated below.
* Physical incidence projection gives a forbidden lower comparison whenever the projected graph can be pruned to a nonempty graph of minimum degree two with at most k bivalents.

For the order comparison this last condition holds if both part sizes are less than the relevant minimum N or M. For the rank comparison at an actual rank-minimum two-defect graph J it holds for projections of its physical bipartite subgraphs, by [Pass 226](Pass-226.md): edge-projection of rows is suppression of degree-two sites, selected proper physical edge subgraphs have strictly lower rank, and an incidence selection using all J edges with all used rows of degree two cannot be a nonempty eligible projection (J has just two bivalents). In our later high-row test the selections necessarily omit at least one edge at that high row, so the strict rank comparison is particularly transparent. We do not assume a comparison on arbitrary smaller-order nonphysical graphs at the rank minimum.

Put delta=b-a, let d_A,d_B be the respective deficit sums, and E_A,E_B their respective sums of degree excess above three. The one-free polynomial capacity bound in [high_opposite.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/b6ec49b6336430c2d1cedfce86cebeee35c36ac2/Research/Erdos64/work/astra63/high_opposite.md) for k=1, or the two-free-column bound of [Pass 223](Pass-223.md) for k=2, gives

    d_A >= 2(a-b)+2k,   d_B >= 2(b-a)+2k.

For k=2 the four-column shadow clique bound supplies two free nonadjacent columns even while avoiding a specified constrained column, whenever the part has at least six sites. Total deficit 4k forces equality in the two inequalities. The saturation of the respective polynomial degree therefore gives the all-trims condition: after keeping three edges at each high vertex on either chosen side, no vertex on the other side has degree less than two. It follows that high sites only have cubic neighbors, and two high sites of the same color cannot share a neighbor: otherwise the trim at a high site could remove a bivalent neighbor's incidence, or both trims could remove at a common cubic neighbor. High-high adjacency was excluded in the hypotheses. These are the original physical neighbors, not just neighbors in a chosen trim.

Thus

    d_A=2k-2delta,   d_B=2k+2delta,   E_B-E_A=delta,              (1)

where the last identity follows from equality of degree sums on the two sides. Every deficit site is a bivalent.

For completeness, if a side is tiny, the one-free bound in both orientations still holds when both sides nonempty, and with total deficit at most eight it gives |a-b|<=3. A graph having a part of size at most five therefore has both parts of size at most eight. There is no isolated side in the stated minimum-degree setting. We may include eight in every degree cap and assume both sides large enough for the preceding all-trims argument.

## 2. Delete one opposite high row and build the finite code

Let t be the number of high columns. Suppose that a high row z of degree r>=5 exists. Its distinct cubic neighbors are I_1,...,I_r; delete z and trim every other high row to three. No high column loses a retained incidence, and distinct high rows have disjoint cubic neighbor sets, disjoint from the original bivalent columns. Exactly

    a-t-d_A-r-(E_B-(r-3)) = a-t-d_A-E_B-3

columns remain cubic. Their incidence vectors on the b-1 remaining rows are linearly independent: a nonzero dependence selects full cubic columns, with zero or two selected incidences at every row, giving a nonempty dyadic-free projection of minimum degree three. It is strictly smaller in the stipulated order comparison, or a proper physical subgraph up to suppression in the rank comparison.

Let W be the binary space on the remaining row sites modulo these cubic column vectors, with row-unit images y_b. If the original degrees of the t high columns are D_1,...,D_t, let U be the direct sum of t binary incidence spaces of dimensions D_j, and let phi:U->W send coordinate units to their actual row images. Formula (1) gives

    dim W = b-1-(a-t-d_A-E_B-3)
          = t+E_A+2k+2 = dim U-2t+2k+2.                       (2)

As in the principal's [high-opposite test](https://github.com/EvanDashRust/Conjecture-Killers/blob/b6ec49b6336430c2d1cedfce86cebeee35c36ac2/Research/Erdos64/work/astra63/high_opposite.md), let s_i be the sum of the two remaining row labels at I_i. In block j represent physical binary coordinate sets as even subsets by adding one dummy symbol when physical weight is odd. Then an edge block is a two-symbol subset, equivalent to physical weight one or two. Use a quadratic q_j with value one on such an edge, zero at the zero block, as in the source; it need not indicate all nonedges exactly.

The two projection tests take the following unified form.

**Test I.** Every nonzero representative of zero, and every representative of s_i+s_l for i!=l, has at least k+1 edge blocks. In particular the s_i are distinct.

For proof select the high-column incidences indicated by a putative representative; if a pair is specified, select both remaining incidences at its two I sites. The quotient equation allows a selection of full ordinary cubic columns to make every remaining row even. Pair the two I sites at row z if a pair was specified. Each used row has exactly two selected incidences, giving a simple graph on the active columns, with physical cycles lifted at double length. Every used column other than a bad high column has degree at least three. The bad high columns are pairwise nonadjacent in this projection (no high columns shared a physical row; z's neighbors are not high).

If at most k bad high columns occur, pruning leaves among them yields a nonempty graph with minimum degree two and at most k bivalents. For k=1 prune the sole leaf if present. For k=2 two bad leaves cannot be adjacent to each other. If they have different neighbors, pruning both produces at most two new bivalents; if they share a neighbor, it may become a leaf, which can also be pruned, leaving at most one new bivalent. A bad leaf and a bad bivalent are likewise not adjacent. These prunings leave something nonempty: the initial active nonbad column needed degree at least three with distinct neighbors, and a nonempty graph entirely on the at most two nonadjacent bad columns is impossible. Thus the stipulated comparison is contradicted. This also proves distinctness of the s_i by using zero as putative representative of a pair.

**Test II.** Every representative of s_i and of s_i+s_l+s_m for distinct indices has at least k edge blocks.

Select the indicated one or three I sites and, when there are three, pair two via the deleted row z. Make every retained row even by full cubic selections as above. With fewer than k bad high columns, the only additional low site is the single unpaired I site of degree two. For k=1 this is directly forbidden. For k=2 there is at most one bad high site; if it is a leaf, prune it, leaving at most the I and its new neighbor bivalent. If the leaf was adjacent to the I, then the I has become a leaf, so prune it too; its remaining neighbor loses one incidence. A nonempty minimum-degree-two graph remains, by the I's initial two distinct neighbors and the full degree of all other active ordinary sites. This is forbidden. All used rows are literal physical incidences. No missing portions of paths or extra labels have been introduced.

Thus every s_i is "admissible" in the sense that every representative of itself or of its shift by any pair sum has at least k edge blocks. We need no assertion about the individual row labels y_b in this proof.

## 3. The common kernel has the exact finite dimension

If t<=k, Test I makes phi injective (nonzero kernel representatives would need k+1 edge blocks), and the s_i have distinct images in W/phi(U). By (2), this quotient has dimension 2k+2-2t. Consequently r<=2^(2k+2-2t) in these cases. This handles small t, even t=0 when permitted by the unequal-part degree sums.

Suppose now t>=k+1. For any distinct i,l,m augment phi by the two directions s_i+s_l and s_i+s_m. By (2), its kernel has dimension at least 2t-2k. Its projection to U is injective, since the s_i are distinct. Each nonzero projected vector has at least k+1 edge blocks by Test I, since the four possible shifts are zero and the three pair sums.

For any choice of t-k block indices, use the polynomial product of their (1+q_j) factors on this projected kernel. It is one just at zero (every nonzero vector has at least one edge among the chosen blocks). Its sum in F2 is one. On a binary space of dimension D any multilinear polynomial of degree less than D sums to zero. As the product has degree at most 2t-2k, the kernel dimension is exactly 2t-2k, and the augmented map is onto for **every triple**.

It follows that phi itself is onto. Indeed W/phi(U) has dimension at most two and every triple of indices has its two differences spanning it. If the dimension is one then among the at least five indices some three coincide in the quotient; if the dimension is two then some pair coincides, and a triple containing that pair cannot span. Both contradict the preceding comparison. Therefore the common kernel is

    C=ker(phi),    d=dim C=2t-2k-2,                           (3)

and write psi_j for its j-th coordinate map.

We also obtain an **edge-in-any-specified-block observation**, actually for any specified set of k blocks. For an admissible label s_i, take a representative in U (phi onto) and translate by the projected kernel of any fixed triple. Every member is a representative of s_i shifted by zero or one of the pair sums, hence has at least k actual edge blocks. The product of the t-k factors (1+q_j) on the other blocks has sum one on the untranslated kernel, so has sum one on the translate as well: its degree is at most the exact kernel dimension and translation leaves the top multilinear coefficient unchanged. At some translated representative those t-k blocks are nonedges, so all of the designated k blocks are actual edges. In particular we can specify any one block as part of those k. This observation uses the physical edge implication q(edge)=1 only.

## 4. Finite homogeneous family for arbitrary t

For t>=k+1, set

    Q = 2^(t(2^d+1)),
    L0 = t(5+10*2^d)+50,
    B(t,k) = Q^(L0*Q+2).                                        (4)

We show r cannot be at least B(t,k). This is only a very coarse explicit bound.

Choose representatives Q_i of s_i+s_0. Color every unordered pair of neighbor indices i,l by the t equality bits Q_i^j=Q_l^j and by the t*2^d activity bits, testing for every c in C whether Q_i^j+Q_l^j+psi_j(c) is an actual edge. There are at most Q colors. The elementary greedy multicolor Ramsey estimate Q^(L0 Q+2) supplies a homogeneous set of L0 indices: take a long forward-monochromatic sequence by repeatedly restricting the available candidates to the majority edge color from the chosen vertex, then pigeonhole the outgoing colors. Work on that fixed set.

In each block the Q_i are all constant or all distinct. In a distinct-valued block active at some direction c write J=psi_j(c). The sum of the three translated edges of a triangle of indices equals J, so |J|<=6. Fix a base index; the translated differences E_i=Q_i^j+Q_base^j+J are distinct edges, with E_i+E_l+J also an edge for every pair. If J!=0, at most one E_i avoids J: two distinct such edges have symmetric difference of weight two or four disjoint from J. Also each symbol in J can have at most one neighbor outside J in the graph of E_i, for two such neighbors would give a symmetric difference of weight two disjoint from J. Thus there are at most binom(6,2)+6+1=22 edges, contradicting the size of this homogeneous set. Hence J=0.

In every such active varying block the activity directions are exactly the zero images under psi_j. At zero, the differences from the base are a large pairwise intersecting distinct edge family; therefore they form a star. Its own distinct symbols can be named by the indices, so that Q_i^j+Q_l^j is exactly {i,l} in that block. This is local to the block; no common symbol universe is assumed.

Let V be the set of active varying blocks, v=|V|, and L the other blocks, l=t-v. At c=0 constant blocks are zero and never-active varying blocks cannot be edges on the fixed pair. By Test I, v>=k+1. For every fixed pair of distinct homogeneous indices, a block in L is either constant (so activity exactly tests whether psi_j(c) is an edge) or never active. This is the information that will be used below.

## 5. Produce an affine cover and cancel its top degree

As in Pass 224 take one representative of s_base. In each V block we can locally shift that representative by an image psi_j(c_j) to have weight at most four: apply the edge-in-specified-block observation to a triple of homogeneous indices; any accompanying pair shift is an edge or zero in that block. This is bookkeeping in that block only, not a claim that different c_j agree. Representatives of s_i differ locally from this base by the star edge {base,i}.

In each V block exclude the base symbol, the at most four symbols of the locally adjusted base vector, and all symbols in images psi_j(c) having weight at most ten. Their union forbids at most 5+10*2^d indices in that block. The choice of L0 leaves at least three distinct indices i,p,q free across every V block. The admissible label s_i+s_p+s_q has representatives whose expression in any V block is

    adjusted base + {base,i} + {p,q} + psi_j(c),

where the local bookkeeping shift merely permutes possible directions. The first three terms have weight at most eight. If the last image has weight greater than ten, the result has weight greater than two. Otherwise the three free symbols i,p,q all survive. In either case **no representative of this label has an actual edge in any V block**.

Let omega be any representative of this label. Test II then forces at least k edge blocks in L for every omega+c, c in C. In particular L is nonempty, and the polynomial function

    P_shift(c) = product_{j in L} (1+q_j(omega_j+psi_j(c)))

is identically zero. Write the corresponding original unshifted polynomial

    P(c) = product_{j in L} (1+q_j(psi_j(c))).

Here is the crucial point: although an individual q_j may take value one at some nonedges, the vanishing of P_shift is valid because there is always at least one *actual edge*. Translation of a quadratic changes it by a polynomial of degree at most one. Telescoping the products, every term of P+P_shift has one such degree-at-most-one factor and l-1 factors of degree at most two. All polynomial degrees here are Boolean multilinear degrees on C. Thus

    deg P <= 2l-1.                                               (5)

No analysis of whether a single affine predicate is full, whether its false set spans, or of the ranks of several covering blocks is needed.

## 6. A truncated Boolean product is the missing contradiction

If P(c)=1, q_j(psi_j(c))=0 for all L blocks, so they are all nonedges. No L block is then active at a fixed pair of homogeneous indices: constant ones fail the actual edge test and the other blocks are never active. For **nonzero** c with P(c)=1, Test I at the actual pair sum therefore forces at least k+1 zero-image blocks in V (activity there is zero-image). Also Test I for c itself, a nonzero kernel representative, forces at least k+1 actual edge blocks in V.

Let x_j(c)=q_j(psi_j(c)) for j in V. Each zero block has x_j=0, and each actual edge block has x_j=1. Thus for every nonzero c with P(c)=1, the number w(c) of ones in the v-bit vector x is between k+1 and v-k-1. The following simple truncated product is the decisive improvement:

    F(x) = sum_{S subset V, |S|<=v-k-1} product_{j in S} x_j.      (6)

Its degree in the x bits is at most v-k-1. For any x whose number of ones w satisfies 1<=w<=v-k-1, every subset of the support is included in (6). Its value is therefore 2^w=0 in F2. At the zero vector its value is one. This reasoning does not require F to be zero on any larger weight; those weights cannot arise at a nonzero c with P(c)=1. If v<2(k+1), the required edge and zero counts are already incompatible, and the same formula is still valid on the actual inputs.

It follows that the polynomial function

    P(c)*F((x_j(c))_{j in V})

is exactly the indicator of zero on C. At zero P=1 and all x_j=0. At any nonzero input either P=0, or the preceding support-count argument makes F=0. But by (5), (6), and the quadratic degree of x_j, its Boolean degree is at most

    2l-1 + 2(v-k-1) = 2t-2k-3 = d-1.

The zero indicator on a d-dimensional binary space has Boolean degree d: in linear coordinates its multilinear representative is the product of (1+c_i). Equivalently it has sum one, which a polynomial of degree less than d cannot have. Contradiction.

This removes **every homogeneous configuration**, for arbitrary t, and both k=1 and k=2. It includes the previously outstanding t=7, v=4 with three L predicates, irrespective of whether any predicate is full; it also eliminates the need to enumerate all larger active-varying families. The previous partial affine-rank case analyses remain correct under their hypotheses but are no longer needed for the fixed-t theorem.

## 7. Consequences for actual finite minima

For the genuine least one-defect graph H (order N), in the tight bipartite exterior obtained by deleting q,s,t as in the principal terminal comparison, remove all high vertices of one color, say h of them. The opposite maximum degree is bounded by

    Delta(h,1) = max(8, 2^(4-2h)) for h<=1,
                 max(8, B(h,1))  for h>=2.

Small h uses the direct quotient bound above; the principal's sharper degree-four result for h<=3 still stands. The remaining vertices of the first color have degree at most three before deletion. Apply [Pass 222 section 1](Pass-222.md), with its actual monochromatic hub-fold hypotheses, to obtain

    N <= K_{Delta(h,1)}(h+8).

Thus for **each fixed h** there is a finite conditional ceiling independent of all opposite high-site counts and of the degrees in the removed color. No upper bound on h has been proved, and K remains non-effective.

For a least two-defect graph J at finite order M, suppose deleting some set Z gives a tight bipartite graph X of total deficit eight. The hypotheses above hold automatically (high sites in J are independent by edge-minimality, and every projected part is smaller than M). Let h count high sites in one color of X. The opposite maximum degree is bounded by Delta(h,2), using (4) for h>=3 and the direct quotient bound 2^(6-2h) for h<=2, always including eight. Deleting Z and those h high sites leaves maximum degree bounded by Delta(h,2). Apply [Pass 223 section 1](Pass-223.md), which allows arbitrary hub sets, to get a conditional bound

    M <= K_{Delta(h,2)}(1+|Z|+h).

Likewise for the least-rank two-defect graph J of rank R and order n, use [Pass 226 sections 1--2](Pass-226.md) with its lower-rank physical projection budget to obtain

    n <= K_{Delta(h,2)}(1+|Z|+h),
    R <= 2K_{Delta(h,2)}(1+|Z|+h).

These statements do not need the total degree excess of either side to be bounded. They also permit unequal bipartite part sizes under the tight deficit assumption (1). They do not assert that every least witness admits such a tight exterior, that its number of high sites on a color is universally bounded, or that a numerical value of the many-hub constant has been obtained. The converse question of how to force this tight structure in an arbitrary minimal counterexample is the remaining major obstacle.

## 8. Controls and next step

The accompanying native replay checks the truncated Boolean-product identity for all support weights on small families, independent algebraic cancellation of the top degree under affine translations on finite binary spaces, the exact dimension arithmetic for the two tight deficit values, and the small quotient-count profiles. These are controls on the elementary algebra used above, not replacements for the graph projection comparisons or the many-hub theorem. No model calls outside the native research environment, no Lean certification, no unrestricted contradiction.

The immediate priorities are now to leverage the general opposite-degree bound in actual near-bipartite minimum structure, and to continue the rank-minimum and odd-structure routes without distorting the fixed-minimum comparison. The pending four-loss balanced-cut large branch and the principal's growing pendant/trunk route remain separate.
