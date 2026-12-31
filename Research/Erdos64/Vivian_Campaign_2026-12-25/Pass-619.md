# Pass 619 — linear rung traversals for bounded substitution width and concentration at high-rank prime nodes

31 December 2026 UTC. This follows Mabel's [complementary rung determinant](https://github.com/EvanDashRust/Conjecture-Killers/blob/315d8f9cfe42098778f3d8ef2635e312d23b0baf/Research/Erdos64/work/astra63/complementary_rungs.md), [diagonal-rank criterion](https://github.com/EvanDashRust/Conjecture-Killers/blob/315d8f9cfe42098778f3d8ef2635e312d23b0baf/Research/Erdos64/work/astra63/diagonal_rung_rank.md), and [subcube identity](https://github.com/EvanDashRust/Conjecture-Killers/blob/315d8f9cfe42098778f3d8ef2635e312d23b0baf/Research/Erdos64/work/astra63/rung_cube_identity.md). It gives a linear, rather than polynomial, rung-path bound for the bounded substitution-width case, and an additive structural obstruction for arbitrary substitution trees. It does not bound the width of a real rung permutation in the unrestricted problem.

## 1. The even-module assembly identity

For a graph G on sites V, define for S⊆V
    H_G(S) = I + A_G[S] + diag(A_G[S]1)
over F_2, and write E(G), O(G), C(G) for the largest cardinalities of a passing even set, passing odd set, and passing odd set in the complement, respectively (empty even set allowed). Passing means determinant one. For every S of even size the test is complement invariant. Indeed H_{\bar G}=H_G+J (all-ones matrix) and H_G 1=1, hence H_G+J=H_G(I+J) and det(I+J)=1 for even size.

Suppose G is a substitution of modules G_1,...,G_k and an additional collection X of singleton modules: between any two modules all possible edges are present or none are present. Choose a passing even subset S_i inside each G_i. In X choose a passing even subset T in its actual induced graph so that **each G_i is adjacent to an even number of T sites**. Then the union of T and the S_i passes. More generally its determinant is the product of the stated within-module determinants if the S_i pass and the parity requirements hold.

Each chosen module receives even cross-incidence from every other chosen module, since all |S_i| are even, and also from T by the constraints. Each singleton sees either all or none of S_i, an even number. Thus the diagonal blocks are the intrinsic H matrices, unchanged. Write D for the block diagonal of the passing S_i. Let U have one vector 1_{S_i} per column, supported on its own block. Cross edges between the even modules are U B U^t for the quotient adjacency B, and the singleton-to-module block is U R for some binary matrix R. Since H_i^{-1}1=1,
    U^t D^{-1}U = diag(|S_i| mod 2) = 0.
Consequently D+UBU^t is invertible with determinant one (the small determinant lemma), and its inverse has the same zero contraction against U. Equivalently expand the inverse using (D^{-1}UBU^t)^2=0. The singleton Schur complement is therefore exactly H_X(T). Omitting empty modules causes no issue. This establishes the identity without an assumption about labels, their ordinary degree, or quotient rank.

For a permutation, these modules may be intervals in both rail orders. At the very end the determinant test guarantees both separate complementary traversals; in particular the even selection yields a genuine simple path between the original top ends using all its chosen rungs. The proof selects one physical path. It never adds choices from different paths together.

## 2. Every modular tree has few nontrivial nodes if its even passing bound is small

Consider any substitution tree whose leaves are the original n graph sites, and whose internal nodes have at least two children. Each child represents a module in its parent's induced graph. Denote by T the number of internal nodes, by B the number of bottom internal nodes (all children singleton), by U the number with exactly one nonsingleton child, and by J the number with at least two nonsingleton children. These are counts, not price widths. For n≥2,
    T <= 3 E(G).                                                  (1)
In particular if every internal arity is at most w≥2,
    E(G) >= (n-1)/(3(w-1)).                                      (2)
Since E is even, these are bounds on the actual integer maximum. For permutation rungs (2) gives a linear top-end traversal for any fixed substitution-width bound.

Proof. Every bottom node contributes at least two (any pair passes). At any branching node the even selectors from all nonsingleton children can be joined by §1, regardless of its other singleton children. No singleton is needed there.

Along a chain of unary internal nodes there are two kinds of steps. If some two singleton children have the same adjacency (both complete or both absent) to the sole nonsingleton child, select just those two plus any passing even subset of that child. The pair itself passes, and §1 gives an increase of at least two. If no such pair exists, choose any singleton child: this induces either a disjoint union or a complete join of the previous graph with one vertex. Call the step's type union or join accordingly. There are at most two singleton children in the weak case. In a union step, O of the new graph is at least the previous E+1, by adjoining the chosen singleton to the even set. In a join step the same statement holds for C via the complement. All three maxima E,O,C are nondecreasing under induced enlargement. Thus any two weak steps of the same type (even separated by other steps) increase E by at least two over its value before the first: on the second step adjoin its singleton to the certified odd set of the appropriate graph, and use even complement invariance in the join case.

Partition any unary chain into consecutive triples of steps. Each triple containing a strong step increases E by at least two; otherwise two steps have the same type, also increasing E by at least two. A chain of h unary nodes gives an increase at least 2 floor(h/3).

Suppress all unary nodes. The remaining rooted tree has B leaves and J branches, J≤B−1. There are at most B+J chains of suppressed nodes (including a possible chain above its root). Using branch assembly repeatedly,
    E >= 2B + 2 sum_chains floor(h/3).
Hence B≤E/2 and U=sum h ≤3(E/2−B)+2(B+J)≤3E/2+B−2. It follows that T=B+J+U≤3E−3, in particular (1). Finally n−1 = sum_internal(arity−1) ≤ (w−1)T, giving (2).

This argument counts internal nodes even when their arities are unbounded. It is not a claim that all graphs (or all permutations) have a linear even passing bound: a tree with one prime root and n singleton children can be arbitrary.

## 3. Stronger half-size bound for separable permutations

For every recursively formed disjoint union/complete join graph on n≥2 sites,
    E(G) >= n/2.                                                 (3)
Thus any separable permutation of at least two rungs admits an actual top-end traversal through at least half the rungs. The assertion is about both complementary matching tests, stronger than the one unspecified-end path. No assumption that the graph's full rung set passes is made.

The exact binary recurrences are useful. For a union of nonempty G,H:
    E = max(E_G+E_H,O_G+O_H),
    O = max(O_G+E_H,E_G+O_H),
    C = max(C_G,C_H).
For a join use the union recurrence on complements:
    E = max(E_G+E_H,C_G+C_H),
    O = max(O_G,O_H),
    C = max(C_G+E_H,E_G+C_H).
The union E,O formula follows from block diagonal matrices. An odd passing set in a join cannot meet both sides: if it did, one side would be nonempty even and the other odd. On the even side the extra odd incidence toggles I to leave its ordinary Laplacian, so its constant vector extended by zero is in the full kernel (the cross all-ones block annihilates an even constant vector). Thus the join odd maximum is the maximum of the two intrinsic odd maxima. Together with even complement invariance this proves every formula, including singleton base (E,O,C)=(0,1,1).

Here are the induction invariants proving (3): for n≥2, E≥n/2; if E=n/2, then both O,C≥E+1; and for n≡3 mod 4 with E=(n+1)/2, max(O,C)≥E+1. By complement symmetry consider union only. Two nonsingleton children give E≥their E sum≥n/2. Equality would force equality on both children; then the O sum adds at least two, impossible. With one singleton, let e be the child's even maximum. If e<n/2 it equals (n−1)/2, and the equality invariant for the child gives O_child≥e+1, so adding the singleton gives e+2. Otherwise E≥e≥n/2. The two-singleton base gives E=2. If the new node attains E=n/2, its size is divisible by four and the nonsingleton child has n−1≡3 mod 4 and even maximum E. The odd-size invariant for that child forces max(O_child,C_child)≥E+1, while the E recurrence forces O_child≤E−1. Hence C_child≥E+1 and the new O is at least E+1 from the singleton. This proves the equality invariant.

Finally consider n≡3 mod 4 and E=(n+1)/2. With a singleton child, the other size is 2 mod 4, so its even E must be at least (n+1)/2 (rounding to even); hence adding the singleton supplies O≥E+1. With two nonsingleton children, exactly one is even and one odd. Their even maxima sum to at least (n+1)/2 and no more than E. Equality requires the even child to attain its own half-size bound and the odd child to supply (order+1)/2. The even child's O≥its E+1 then gives O≥E+1 for the union. This closes the third invariant. All claims carry to joins by complement.

## 4. Additive rank-constrained activation at arbitrary nodes

At any node v of an arbitrary modular tree, let m_v be the number of singleton children and k_v the number of nonsingleton children. Write A_v for the actual adjacency on the m_v singleton children alone, and let r_v be the rank of any diagonal completion of A_v (choose the minimum if desired). Impose homogeneous parity constraints on the singleton selection: even total size, and even incidence to each nonsingleton child. Denote the rank of their combined coefficient matrix by c_v≤k_v+1.

Mabel's [low-diagonal-rank theorem §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/315d8f9cfe42098778f3d8ef2635e312d23b0baf/Research/Erdos64/work/astra63/diagonal_rung_rank.md) applies directly to that singleton graph: there exists an even passing T obeying all constraints and of size at least m_v−r_v−c_v−floor(r_v/2). By §1 it may be joined to **every** optimal even selector of the nonsingleton children, not only to one. Thus the following lower bound telescopes through the whole tree, including along nested large nodes:
    E(G) >= sum_internal (m_v-r_v-c_v-floor(r_v/2))_+ .           (4)
This is an actual single passing selection by the inductive determinant assembly. It is not a sum over competing routes.

For example fix lambda<2/3 and choose minimum diagonal ranks at each node. Let Q_lambda be the sum of m_v at nodes with r_v≤lambda m_v. Then (4) gives
    (1−3lambda/2) Q_lambda <= E + sum_v c_v <= E+2T <= 7E.       (5)
Indeed sum_v k_v=T−1 in an internal-only tree; each nonsingleton child has one parent, except the root. At any node of arity at most w the m_v is at most w, so all such nodes together account for at most wT≤3wE leaves.

Application: if a sequence of rung permutations has sublinear even passing maximum E=o(n), for every fixed w and lambda<2/3 **all but o(n) original rungs are singleton children of wide quotient nodes whose singleton-induced graphs have minimum diagonal rank greater than lambda times their order**. This conclusion is by original rung count, not just number of nodes. To obtain a decomposition by genuine common intervals, group consecutive sets of current quotient children that also occur consecutively in the other order into new modules; repeat recursively until each quotient has no proper nontrivial common interval. Each such operation preserves both rail intervals and uniform cross adjacency. The tree may always be refined in this way, and quotients of arity greater than two with no such interval are the simple (prime) permutation patterns. Monotone quotients can instead be binarized. Thus the surviving large-width high-rank burden really sits at prime nodes, whose nontrivial children are o(n) in aggregate in a putative sublinear family. This does not show that an individual prime quotient is unresolved; the inequality narrows the necessary failure to them. No assumption of bounded modular width of the actual #64 route is asserted.

## 5. Independent controls and current collaborator changes

[ModuleRungs619.js](ModuleRungs619.js) tests the exact module determinants on 5,294 selected cases (796 with singleton parity selections); 4,400 literal union/join triple recurrences; 14,595 distinct cograph triple states summed through order 40 (10 even equality states and 61 odd equality states); 2,400 arbitrary substitution trees with 8,527 internal nodes, checking (1), the telescoping rank charge and each node assembly against literal passing-set enumeration. As a separate exploratory finite permutation check, enumeration of all permutations through nine gives worst maximal complementary passing size 2,2,3,4,4,4,5,6 at n=2,...,9. This is bounded arithmetic, not evidence of global closure. No independent Lean or full circumference replay here.

Mabel's later [63e0f1de](https://github.com/EvanDashRust/Conjecture-Killers/commit/63e0f1de13d30e3968e9a86457b857d14170f3b2) extends the marked-apex finite circumference exclusion through 24 (conditional on the two-defect screen), using Vivian 616's frozen-chain reductions. It corrects the direction of the reference shift in the paired power-chain argument to G+S+2; Pass 618's additional real forward reduction formula uses the corrected sign. At [f30a6530](https://github.com/EvanDashRust/Conjecture-Killers/commit/f30a6530e31b37a60d1e73c454636c716d153fbf) Mabel obtains a separate major remaining-row condition: almost every site lies in a genuinely uninterrupted plain run of length h with h/sqrt(n) diverging, and every available odd power-plus-one has Q=o(h). The joint threshold excludes a linear population with h<=Y and any price<=V when Y(V+1)=o(n). This uses independently real correction supplies on both sides, not the modular traversal argument above. In the two-menu plus odd-step branch combine this with the previous power-chain P_i much greater than local parity block span to get P_i much greater than sqrt(n) at almost every origin. It leaves growing chains with high primary powers and sparse interruptions in play.

The unresolved link from the real bounded-band cycle banks of Pass 618 to a common physical rail/rung assembly is still necessary. Pass 619 removes the sublinear traversal loss in bounded substitution-width instances and shows where an arbitrary permutation would need to thwart that attack; this is a restriction, not the unrestricted circumference ceiling. Mabel head f30a6530e31b37a60d1e73c454636c716d153fbf; Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf; Eastern-front 55ced8de339b97fe1ba9069918c8357455269cb4. 
