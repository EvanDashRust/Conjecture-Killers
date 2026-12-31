# Both neighboring power lengths at an opposite pair or full coverage of every end incidence

31 December 2026 UTC. A finite refinement of [the shifted projection](forced_two_defects.md), [the bivalent-port result](four_port_donors.md) and [the simultaneous four-contact projection](bipartite_bank.md). It applies at arbitrary degrees. No general degree-three assumption is imposed on the neighbors of a high site in this note.

## 1. Result

Use a simple bipartite dyadic-free W of minimum degree two with exactly four bivalents, of order at most the least order of an unrestricted counterexample, permitting infinity. Let f and t be **any** two distinct nonadjacent sites of opposite colors. Call a physical f,t path a minus path or a plus path, respectively, if its length is \(D-1\) or \(D+1\) for some dyadic \(D\ge4\).

* At least one sign occurs. If only one sign occurs, then **every incidence at either end** occurs on a path of that sign. This is an individual prescription at one end. In particular in the single-sign case the two degrees are at least three.
* Fix f as a branch and t as a middle and trim any middle of degree above three to any three of its incidences. The existence and the prescription at the t end still hold on this trim, with the single-sign condition now referring to these paths in the trimmed graph.
* If m is a site of degree at least four, then **each pair of incident edges** lies both on a cycle of length \(2D-2\) and on one of length \(2D'+2\), with \(D\ge4,\ D'\ge2\) powers of two. The powers may be different, even in the two tests on the same pair. In particular opposite turns of the same high site may use quite different physical supports.

For the first bullet the two-sided prescription uses a trim chosen for the required incidence, interchanging colors when necessary. At the high site, the plus-two assertion follows also for any one trim there omitting the first incidence and keeping the other. The minus-two test uses a particular local choice of the four contacts. All other high middles can be trimmed arbitrarily before the test.

## 2. A single odd middle

We actually require only that ft is absent **after** trimming. By [the shifted incidence argument](identified_four_response.md#1-one-external-incidence) with one free branch f, there is a selection even at every retained middle except t and odd at t, with all branches except f unused or full. The proof is unchanged when the ends are not bivalent. Indeed after parameterizing the even space of dimension \(2|A|-2\) the product of branch factors except at f has the same degree bound. Its sum over a translate is independent of the translate since every surviving monomial contains every free parameter. In the untranslated space only zero contributes by the one-free license. Shift at any incidence of t. The number of contributing words is odd.

Write S for the one or three branches selected at t. Dropping just **one** of these incidences gives a true projection. It remains nonempty, since the affected branch had at least three selected incidences. Therefore f has degree one or two in the selection and **every** site of S had degree exactly three. Otherwise we have a nonempty one-free selection, impossible. Remove all the t incidences and project using the remaining middles, obtaining V. Its sites in S are bivalent, f has degree one or two, and all other sites are full. If \(|S|=3\), all pairs of S are nonadjacent and their paths avoid \(D-1\) for every dyadic D: a projected edge gives a square at t and any such path gives a cycle of length \(2D\). This works also if another S site appears internally. Every V path of length j from f to a site of S gives a true path of length \(2j+1\) to t, using the prescribed final incidence.

We may make comparisons with at most \(|V|\) vertices having minimum degree two and at most one bivalent. For three selected sites, restore any pair through t first and use [the order check](bipartite_bank.md#2-the-projection-budget) on that two-free state. The single selected site gives such a state immediately on dropping its edge. These states are not single-edge selections, because a bivalent is present. In particular the license applies although V itself might have a leaf.

For \(a\in S\) write \(P_a\) for the availability of an f,a path in V of power length at least two, and \(M_a\) for a path there of length one less than such a power. These give plus and minus paths in W respectively. If \(S=\{a\}\) both hold. For \(M_a\) use the existing edge or add it to force a dyadic. For \(P_a\) use a common neighbor or identify the ends. If they are adjacent, f cannot be a leaf since dropping its selected edge would violate the one-free rule. Thus in this case the identification after deleting the loop leaves degree two at the merger. For nonadjacent ends the merger without common neighbors has degree at least three. Any forced dyadic must open between the two different preimages. A bivalent at either end can be used as the odd middle, where the only odd count is one.

## 3. Resolving the triple

Suppose \(S=\{a,b,c\}\). For any different \(a,b\in S\) we have
\[
                fa\in E(V)\quad\text{or}\quad P_a
                         \quad\text{or}\quad M_b.              \tag{1}
\]
Indeed if \(f,a\) are not adjacent and \(P_a\) is absent, they have no common neighbor. Identify f with a and join the merged site to b. If fb existed already we have \(M_b\), so assume it did not. The graph is simple, its merged site is full and only c is bivalent. A forced dyadic avoiding the added edge gives \(P_a\). One using the new edge gives a path of length \(D-1\) from f or a to b. Starting at a is excluded in V. This proves (1).

If there are no minus paths from f to t, (1) gives \(P_a\) at every a. If there are no plus paths, we show \(M_b\) at every b. Otherwise fix b failing \(M_b\). Both other members of S must be adjacent to f by (1), since every \(P_a\) fails.

Thus \(N_V(f)=\{a,c\}\). Delete f and insert ac and ab. The graph is simple with just one bivalent c. A forced dyadic uses both additions because of the path exclusion on S. Its remaining c,b path has length \(D-2\) and misses f, so prefixing fc gives \(M_b\), a contradiction.

Consequently if either sign is absent, the other is available through **each** of the three retained t incidences. Repeating with any prescribed triple and interchanging colors proves the first two conclusions. For example the number of different final edges at t represented by plus or minus paths together is at least \(d_W(t)-2\) at every nonneighbor f of opposite color.

## 4. Turning the prescription into two cycle lengths

Take different neighbors f,a of a high middle m. Trim m to a triple containing a and omitting f. No minus path to m is possible since restoring fm would close an old dyadic. Thus §3 gives a plus path to m with last edge am. Restoring fm gives a cycle of length \(2D'+2\), with \(D'\ge2\) a power.

For the other direction use [the four-contact argument](bipartite_bank.md#4-one-bank-off-a-high-middle) with f and a among p,r,s. Here is the precise adjustment for noncubic neighbors. Omit p in the trim to q,r,s. The same two-free moment forces a state with p at degree two, and the same one-free switches force exactly the edge rs through m. After removing it the degrees of r,s are **at least** two, the degree of p is two, and q has degree one or two. Every other active site is full even when it also neighbors m in W. Again no two designated marks are adjacent in this projection, and no path of length a dyadic minus one joins them.

Adding the two edges from q to f,a leaves at most the fourth site bivalent, so as before there is an f,a path of length \(D-2\) avoiding q. Doubling and closing through m gives \(2D-2\). The matching argument likewise still gives linkages across all three partitions. When all the neighbors are cubic no extra neighbor outside the quartet can occur in these paths, as in that proof. Without this assumption such extra visits are permitted. The two cycle lengths in the turn assertion can coincide at six. If the turn lies on no hexagon, they are necessarily different.

All degree assertions here refer to the graph before restoring any hypothetical high-priced slot in an enclosing comparison. These two signs do not supply a dyadic cycle by themselves. The [local checks](check_opposite_signs.py) and [receipt](check_opposite_signs.txt) exercise the odd-middle shifts, the terminal comparisons and the split at six. They do not certify avoidance at every order.
