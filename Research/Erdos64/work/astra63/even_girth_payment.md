# Even edge sets with an arbitrary girth floor

30 December 2026 UTC. A finite exchange for the repeated-contact problem of [source activation](source_activation.md). The objective permits any number of visits at one old site. Every cycle in a comparison of the resulting graphs is still a simple physical cycle. No packing-cardinality comparison is being made.

## 1. A single arm and a repeated site

In any finite simple graph G fix an integer \(L\ge3\). Among even edge sets inducing graphs of girth at least L maximize the number m of edges. Here every vertex has even degree in the edge set, and its graph F includes just the incident sites. Put \(A=V(F)\), and let k be the number of its components. Each is Eulerian and contains a cycle, so \(k\le m/L\).

An outside path has no F edge and has open interior off A. In the following calculations the price is its actual number of edges. Alternative passages can be maximized individually if their whole supports remain private wherever simultaneous use is required.

**A single ear.** If an outside path of price p has distinct ends x,y in A, then
\[
                          p\le d_F(x,y),                         \tag{1}
\]
where the distance between components is infinite. If this fails, delete a shortest F path Q between the ends and add the outside path. The result is even. Any simple cycle using the added path uses it in full. Its complementary path in \(F-E(Q)\), together with Q, contains an F cycle since the two paths are edge-disjoint. Hence the new cycle has length at least \(L-|Q|+p>L\). This contradicts maximality. There is no lower bound on p here.

**Two arms with the same end z.** Give each a distinct start x or y in A, different from z. Their open interiors are mutually disjoint and off \(A\cup\{z\}\). Neither uses an F edge. The end z may already have arbitrarily many occurrences in F. Call an arm from x with price p safe if
\[
                z\notin A\quad\text{or}\quad p+d_F(x,z)\ge L.
\]
An unsafe arm necessarily has \(2p<L\) by (1). For safe arms of prices p and q,
\[
                           p+q\le d_F(x,y).                       \tag{2}
\]
Delete a shortest F path Q between x,y and add the two arms. The parity works even when Q visits z. A cycle using just one arm has length at least L by safety. One using both needs a complementary path in \(F-E(Q)\). As before it has length at least \(L-|Q|+p+q\). Thus a violation of (2) gives a larger admissible even set.

For a single site z and starts in one component, read them in occurrence order on an Euler tour, using one occurrence per site. With at least two starts, summing (2) around that list bounds twice the sum of their prices by the tour length. With one start there is no pair bound.

## 2. All labels at once, with no ordering test at a hub

Take a family of outside paths with ends in A or in a set H of exterior sites. Allow repeated ends, but distinct ends per path. Require open interiors disjoint off \(A\cup H\), and edge-disjointness including at ends. Write \(h=|H|\). Arms ending **on** the old system are treated at that real site of A and do not count in h.

In every component choose an Euler tour and split it into consecutive trails of at most B edges each. Assign each site of A to one occurrence on its tour and hence to one trail. A site at a cut is assigned only once. Use these trails as bins and make each exterior label a singleton bin. There are at most
\[
                           v\le m/B+k+h                           \tag{3}
\]
bins. They need not be physically vertex-disjoint for this price comparison. Each path projects to an edge between the bins of its two ends, allowing loops and repeated pairs.

Consider any even subset J of these projected edges of prices at least \(\lceil L/2\rceil\). Within each used trail bin read all its selected endpoints with multiplicities, in occurrence order. Pair successive endpoints in this linear list and delete the indicated subtrails of F. A coincident pair costs zero. Singleton bins have no cost. The deleted edges have the required parity by symmetric difference. Their number is at most the sum of widths of the used bins. Add the full paths in J. The new graph is even. Any cycle using at least two added paths has length at least L. One using just one path necessarily has both ends in A, hence also has length at least L by (1). Consequently
\[
                \sum_{e\in J}p_e\le\sum_{\text{used bins}}B_i,    \tag{4}
\]
where the actual widths \(B_i\) sum to at most m.

In particular a uniform binary even subset gives total price at most \(2m\) over all projected nonbridges. Each such edge has probability one half by toggling a circuit through it, including loops and parallel pairs. More sharply, with \(B=R-1\) all projected edges with prices at least \(R\ge\lceil L/2\rceil\) form a forest. A j-circuit would cost at least Rj and use at most j bins, contradicting (4). Hence their number is at most
\[
                           m/(R-1)+k+h .                         \tag{5}
\]
This includes arbitrary multiplicity at either end and does not need any unit switch. For paths to H all with one end on A and one on H, taking \(B=2R-1\) works as well, since only half the used bins have positive width. The exterior-site condition in this last improvement matters.

## 3. Three true contacts, and what can still happen there

Every simple physical cycle T of length at least L has at least **three distinct sites of A**. With at most one, adjoining T would give a larger admissible even set. With exactly two contacts x,y, let p,q be the lengths of its two arcs. If either is an old edge of F the other is an outside path of length at least two, violating (1). Otherwise both are outside paths and \(p,q\le d_F(x,y)\). The union of F and T has no short cycle. A cycle using both arcs is T itself. One using just one arc has length at least that arc's price plus \(d_F(x,y)\), hence at least \(p+q\). The union contradicts maximality.

For a cycle T with exactly three contacts call a gap **unsafe** if its length p and old F distance d sum to less than L. A gap that is an old F edge is included in this test. At least two of the gaps are unsafe.

Indeed, if all are safe none is an old edge. Adjoin all of T. Any new short cycle would have to use exactly two gaps, since a lone gap is safe. Two gaps meet at one of the three contacts and use both cycle incidences there. Their complementary F route costs at least the length of the third gap by (1). Thus there is no such short cycle. If just one gap is unsafe, with length p and endpoints x,y, the other two arms are safe, with total cost at least \(L-p>d_F(x,y)\), violating (2).

In particular an unsafe gap shorter than L sets a local price constraint \(p\le d<L-p\), hence \(p<L/2\). This also holds for old edges. All three sites can lie on a single short target in a comparatively tight pattern. Take three joints around a circle, and between each consecutive pair use two internally disjoint paths of five edges, all open supports private. The only simple cycle lengths are ten and fifteen. At \(L=12\) an optimal F uses one branch at each pair, giving fifteen edges. Including both alternatives at any pair would make a ten-cycle. A maximizing graph cannot keep just a partial branch since all its internal sites are bivalent in the host. The complementary fifteen-cycle meets A just at its three joints. This control is 2-connected and dyadic-free but has many bivalents.

## 4. A finite cut for remote sites

Now assume G is 2-connected. Take any \(R\ge\lceil L/2\rceil\) and write \(b=\lceil m/(R-1)+k\rceil\). There is a set of at most \(5b\) vertices whose deletion leaves every component meeting the surviving A within original distance strictly less than \(2R\) of A. This estimate does not require that the orders of the components far away be bounded.

Let \(Y_j\) be the sites of G at distance at least j from A. A disjoint family of paths between different sites of A visiting \(Y_R\) can be trimmed around a visit between consecutive A contacts. These outside paths cost at least \(2R\) each, so there are at most b by (5). The [marked-path hitting theorem](long_access_cut.md) gives a set Q of at most \(2b\) sites, allowing deletion of actual terminals, hitting all these paths. In \(G-Q\) take D induced on \(A-Q\) and the sites of all returns between distinct remaining A sites. Then D misses \(Y_R\). By [the return-core argument](long_ab.md#checking-the-core-proof) any exterior component meeting D attaches at one site of D.

Take disjoint paths in \(G-Q\) from \(A-Q\) to \(Y_{2R}\). Trim each at its last A site. Each path has a last site x in D before its first visit y to \(Y_{2R}\). Its initial part to x lies entirely in D, since no excursion can return at a different site. The portion from x to y lies internally in a component U attached only at x. These joints and components are distinct across the chosen paths. We may replace this last portion by a path from x **through y** to a site of Q, internal to U. To see this, take a two-fan from y to distinct exterior neighbors of U, with interiors in U, by 2-connectivity. Here U is proper with at least two outside sites if A has two sites, as it misses A. If neither arm ends at x, join x to the fan within U up to its first hit, proceed to y, then use the other arm. The assertion for an empty A is vacuous.

After concatenation there are private arms of cost at least \(2R\), with interiors off A and Q, ending in Q. A Q site on A is counted as an old site, so (5) bounds the number by \(b+|Q|\). Vertex Menger gives an additional separator of at most \(b+|Q|\) sites. This proves the cut assertion.

For a dyadic-free host within the [one-defect minimum](terminal_comparison.md) with z bivalents, also delete those z sites. Write U for the union of the resulting components meeting what remains of A. Then
\[
               |U|\le C_{2R}(m+5b+z)
\]
with a finite coefficient from [the radius theorem](radius_N.md), increasing it for bounded orders below its test threshold. Indeed use the remaining A sites together with the deleted sites as the boundary of this subproblem. A shortest original route to A either reaches that set or stops upon its first encounter with the boundary. All other U stars remain full. The dependence on R matters.

## Scope

In particular at \(R=\lceil L/2\rceil\), the cut costs \(O(m/L)\), independently of all degrees. The radius is then \(O(L)\). Letting L grow does **not** give a uniform bound on \(|U|/m\) at a fixed deletion tolerance. Keeping L fixed does not by itself make repeated Eulerian visits or the number of short components negligible. Neither (5) nor this cut asserts localization at one fixed family of line roots for every tolerance.

The safety qualification in (2) is necessary. On the 15-cycle numbered from zero add two private paths of length two, from 3 and 4 respectively to 0. The cycle lengths are 5, 5, 6, 13, 14 and 15, since deleting 0 leaves a tree. At \(L=12\) the old cycle is optimal. Two disjoint-in-edges qualifying cycles cannot fit in the nineteen edges, and every even set splits into edge-disjoint cycles. The two arms have sum four while the starts are adjacent. This graph too has bivalents. [Finite controls](check_even_payment.py) with [receipt](check_even_payment.txt) test the topology of the two optimizations separately from their one-defect applications.
