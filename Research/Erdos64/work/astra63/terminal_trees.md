# Pair comparisons on two copies of a terminal tree

Here \(N\) is the [one-defect minimum](terminal_comparison.md), with \(N=\infty\) allowed. A dyadic is an integer power of two at least four. All graph lengths below count physical edges.

There is a finite simultaneous form of the [four offsets](folded_spacers.md). It allows a different ordinary piece on every branch, with unrelated spectra, and takes two units off **each** internal link of a tree. No common exponent, interval or limit law is required.

## Input

Take a nonempty finite tree T, possibly one site. Give its sites a total of at least three attached arms, and require
\[
                 \deg_T(v)+\#\{\text{arms at }v\}\ge3
                 \qquad(v\in T).
\]
One constructs such a tree by keeping only the branching sites of a physical connector tree, with the marked arms at the leaves. Alternatively simultaneous use of that physical tree is unnecessary, by the price criterion below.

For each link e of T and each arm e take an integer \(t_e\ge0\) and a list of \(k_e\) private finite ordinary pieces. Such a piece is simple, dyadic-free and has two distinct terminals of degree at least two, with all other degrees at least three. Its menu is the set of its simple terminal lengths. Use only connected pieces. Put
\[
             A_e=t_e+\sum_{\text{pieces on }e} P ,
\]
with P the piece menu and the sum an independent sum, including zero for an empty list. Each arm must have positive prices. Empty lists on arms are allowed. At most one of the **whole collection** of piece interiors may contain one extra bivalent. Let \(s=1\) if using that exception and 0 otherwise. This allows testing a specified label in one three-socket donor at the cost of the unused socket.

For two different arms i,j let \(T[i,j]\) be the set of tree links between their attachment sites, empty for a shared site. Define
\[
                 E_{ij}=A_i+A_j+\sum_{e\in T[i,j]} A_e .
\]
Use the following count of uncovered bivalents:
\[
        b=s+\sum_{\text{arms }e}(t_e-k_e-1)_+
              +\sum_{\text{tree links }e}(t_e-k_e-2)_+ .       \tag{1}
\]

**Theorem.** If \(b\le1\) and
\[
        2|T|+\sum_{\text{all pieces}} |V(P)|+b<N,              \tag{2}
\]
then at least one \(E_{ij}\) contains a dyadic or 2. In (2), \(V(P)\) denotes the vertex set of the piece with menu P and \(|T|\) counts sites. It also suffices that the actual comparison constructed below has order below N. The value 2 is needed only if the two arms can both have price one with all intervening tree links of price zero.

For just two arms there is no T. **Require at least two pieces in the combined list.** Count one list of all pieces on the entire route between the far ends of those arms, and t the total extra price. The budget is \(b=s+(t-k)_+\le1\), using k pieces, subject to the same order test without \(2|T|\). This is the ordinary ring argument for \(k\ge2\). If \(k=2,t=0\) and both pieces contain their terminal edge, take those two prices to give 2 directly without constructing a simple graph. It includes the offsets through three for two pieces.

## Why the test forces one pair

First take two disjoint copies of T. Place every attached arm as a serial link **between the two copies of its site**, using all \(k_e\) pieces in the arm. Place the list for each tree link between the two copies of that link, partitioning its pieces arbitrarily, each used **on just one copy**. For example put all those pieces on the first copy and none on the second.

Between two sites, a list of k pieces needs \(k+1\) joins. The two copies of a tree link together therefore use \(k_e+2\) joins. Pay the \(t_e\) units over these joins, at most one per join until all are full. There is at most one additional unit in the entire system. A cost-zero join identifies its ends, a cost-one join is a bare edge, and a cost-two join inserts a fresh bivalent. A list without pieces has one join.

A zero join across an entire bare tree link contracts an edge of one tree. Other zero joins only identify a piece terminal with its designated site or two successive piece terminals with each other. No piece loses an incidence, since its two terminals remain distinct and its other sites are private. Replace each piece **for bookkeeping** by a formal edge between its two terminals. The two rails are trees and each intervening arm is a path. Terminals having a direct physical edge are permitted. A physical duplicate from a piece terminal edge or a bare join would give two formal edges with the same endpoints. Two different edges on a single rail cannot do this, even with the contractions, as a tree with any edges contracted is still a tree. A rail edge has both ends on one rail, whereas an arm can share at most one site with each rail. Distinct arms have no common internal vertex. Hence the only possible duplicate comes from two one-edge arms between the same two sites. Each one-edge arm can be a direct bare join or the terminal edge of one piece whose two outer joins were contracted. In that case both arms have price one and their tree path contracts in both copies, giving the allowed 2 already. Otherwise the graph is simple. In particular a bare edge in one rail cannot duplicate any arm edge that crosses to the other rail.

Each site had at least three incidences before zero contractions, with each join or arm supplying at least one, and contracting between such sites preserves the lower bound. A terminal joined to another terminal obtains at least four incidences. A terminal attached to a site by identification or by an ordinary edge has at least three. Thus at most b sites are bivalent, and the order is at most the left hand side of (2).

There must be a dyadic. It cannot lie in one piece. A cycle visiting the open interior of a piece and not wholly inside it traverses the piece only once, between its two terminals. On projecting each such traversal to one formal edge the cycle is still one simple circuit, possibly a digon. Any piece terminal edge can be treated in the same way. Each rail alone is a tree of pieces and admits no crossing circuit. Consequently the circuit crosses an even positive number of arms, using an arm all the way each time.

A fixed even subset of the arms has at most one pairing by vertex-disjoint tree paths on either rail. This includes zero turns at a common site. To check this directly, append one separate leaf for each selected arm at its attachment. In T with these leaves the parity on each edge is forced by counting selected leaves on either side. The paths in a disjoint pairing use each edge at most once. Their edge set is therefore unique and each of its components is one path. The argument survives different contractions on the two rails. A disjoint pairing on a contracted rail lifts to disjoint paths in T by the unique connecting paths within each contracted subtree, since no other path uses the same contracted site. Subdivisions and piece edges follow the unique tree routes in the same way.

Thus the two rail pairings agree. More than two arms would give disjoint circuits, impossible for our one cycle. With exactly i,j the two arms and the two rail passages pay precisely one copy of each list in \(E_{ij}\) and its prescribed total joins. This proves the theorem.

For the stated two-arm variant with \(k\ge2\), order the pieces around a ring. Two pieces can have both endpoints identified only in the case \(k=2,t=0\), with its terminal-edge exception already handled. The first k paid joins may each cost one and the last extra unit creates a single bivalent. A zero join identifies just the relevant adjacent terminals. An internal dyadic is unavailable and a crossing must go around the entire ring.

## Exact order when the tree is present

[Pass 291 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/e756e526bb5210d4ac878636e0ca07fe86f82513/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-291.md) gives the following improvement and flagged the two-arm misprint at [db6ccce](https://github.com/EvanDashRust/Conjecture-Killers/commit/db6ccce9682e20f523c703d9a2176bf071b183e5). The extra bivalent in a ring is spent at \(t=k+1\). There is no second spare there.

Suppose the suppressed tree with d arms is physically present with the private interiors in the model below. Write q for the number of distinct retained actual labels, J for the unfolded physical support, V for the sum of orders of the K pieces, and t for all paid joins. Count a folded terminal as a single arm leaf before unfolding. For a prescribed exit count only the retained arm and charge its last edge. With a separate endpoint per arm, the split tree has order
\[
         |J|+d-q=V-K+t+1.
\]
Indeed a list of j pieces along an edge has \(j+1\) joins. A join of price c changes the disjoint vertex total by \(c-1\), including identification at zero. For \(n_T\) branch sites the tree has \(n_T-1+d\) links including its arms. The artificial leaves account for \(d-q\), also when unfolding one folded terminal to two real labels, since the original distinct retained labels count just once. The comparison has
\[
          2n_T+V-K-2(n_T-1)-d+t=V-K+t+2-d=|J|+1-q
\]
sites. For two arms use one original chain with two end sites and its ring with K joins, giving the same last expression. This applies to the simple comparison case. In the duplicate exception one already has the permitted price 2. Since \(q\ge1\), a real support of order below N suffices regardless of how many branch sites were doubled. A list of unrelated pairwise realizations still needs its own order comparison.

## Physical reading

Use [successful terminal blocks](folded_density.md). A folded pole with entry v, folded site r and true union menu L supplies a whole arm piece. Its contribution counts **from v**. Every exposed lead from the physical base to v is paid in t, even if the comparison places it on the opposite side. One may instead prescribe an actual exit h on one arm by deleting the folded site, using the inward neighbor of h as the new pole, paying one extra unit for the final edge and spending the spare at the unused socket. This requires the distinct three sockets and the corresponding degrees.

For each pair of arms require only that every price in \(E_{ij}\) lifts to a simple path between their actual labels, or a simple cycle if those labels agree. In the latter case length 2 must be impossible. This follows, for example, for a physical tree of private connectors disjoint from the donor interiors and labels, with ordinary serial pieces on its edges. Different pairwise realizations need not be simultaneous since only one pair is used. All options in any **one** realized sum must be independent. In a dyadic-free host the conclusion is an opening of power price between distinct actual labels.

Several consequences illustrate the budgets.

* Three W arms, each with one pole and two bare units to a center, force some offset four. With two such arms and a third with three units the forced offset is four or five. In particular, once two specified arms miss at four, every third arm offered at cost three must hit at five with one of them.
* Join two branching sites by a bare connector of length two, each with at least two W arms costing two units. The forced offset is four inside a pair of branches or six across the connector. One may simultaneously have arbitrarily many such length-two internal links in a larger branching tree. One length-three link is allowed. With k additional ordinary pieces on an internal link its bare allowance is \(k+2\) before using the spare.
* With only **two** W arms, each one lead away from its marked base, a further two-step bare path between the bases costs **four** in all. The separate two-arm ring budget costs two bivalents. This proof does not force an isolated pair at that offset.

The conclusion is a disjunction at true path prices. It does not certify an equal power on a second, disjoint opening. At the actual finite minimum one must also check the order of the actual comparison. No growing sequence, or chosen system of approaches, automatically satisfies the hypotheses for a particular pair or tree.

## Checks

Run `python -B check_terminal_trees.py` and compare the [receipt](check_terminal_trees.txt). The [deterministic replay](check_terminal_trees.py) checks tree-edge distribution, zero contractions, and the set of crossed pieces on 300 examples, then enumerates all crossing cycles for 648 assignments on a pair of trivalent centers. It uses mock poles obtained by dropping one edge of a four-vertex complete graph. The additional ring check constructs real joins with and without a reserved bivalent, including the first illegal total. It checks the order formula on both types of assembly. The mock poles have the prescribed degree pattern and their own internal dyadics. This is a control for the construction and projections only, with no nonexistence assertion about ordinary pieces.
