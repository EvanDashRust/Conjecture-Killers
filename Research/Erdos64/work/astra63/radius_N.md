# Bounded distance to a small boundary at the one-defect minimum

A witness is a finite nonempty simple graph with no simple cycle of length \(2^j\), \(j\ge2\), minimum degree at least two and at most one bivalent. Write \(N\) for the least witness order, possibly infinite. Say a graph passes the tests through \(k\) if no witness of order at most \(k\) embeds as a subgraph after deleting at most one of its vertices. Here deletion is from the witness, and the embedding need not be induced. This test allows all the edges added in a comparison to be incident with one site, whether fresh or existing.

**Theorem.** For every fixed nonnegative integer \(r\) there are finite \(C_r,k_r\) with the following property. Let \(G\) be a finite simple dyadic-free graph with vertex set partitioned into \(U,S\). Assume

* every vertex of \(U\) has degree at least three in \(G\),
* every vertex of \(U\) has distance at most \(r\) to \(S\) in \(G\),
* \(G[U]\) passes the tests through \(k_r\).

Then \(|U|\le C_r|S|\). No degree bound or connectivity assumption is needed. Tests only concern embeddings into \(G[U]\).

In particular, take a graph attaining \(N<\infty\), and sets \(U,S\) with \(N(U)\setminus U\subseteq S\), disjoint, with \(U\) within distance \(r\) of \(S\). Restrict to \(U\cup S\). If \(N>k_r\), every test holds by minimality. A sole bivalent in \(U\) can be moved into \(S\), costing at most \(C_r+1\) in the estimate. If \(N\le k_r\), use \(|U|\le k_r\) and \(S\ne\varnothing\) for nonempty \(U\). Thus the requested bound holds with a constant depending only on \(r\). The same argument accommodates any exceptional set \(D\subseteq U\) of sites with missing incidences or failing the distance bound, giving
\[
            |U|\le C_r|S|+(C_r+1)|D|
\]
under the finite tests, by moving \(D\) to the boundary.

## The common marked limit

Use this construction for any sequence satisfying the first two conditions with fixed \(r\ge1\), \(n_i=|U_i|\to\infty\), \(|S_i|=o(n_i)\) and tests through orders tending to infinity. We give the details because neither the ambient graph nor the graph induced by the interior has to be 2-connected.

By the hereditary linear edge bound and the [degree cutoff](apex_limit.md#choosing-the-thresholds), after passage to a subsequence enlarge \(S_i\) to a hub set \(Y_i\) of order \(o(n_i)\) by a slowly growing degree threshold. On \(F_i=G_i-Y_i\) the original degrees are uniformly integrable at a uniform remaining site. Thus any fixed-radius neighborhood in \(F_i\) of an \(o(n_i)\)-set has order \(o(n_i)\). Mark a site if it sees a hub, using one Boolean mark.

For each fixed power of two \(d\ge2\), take a maximal family of length-\(d\) paths between distinct hubs, with pairwise disjoint interiors in \(F_i\). At most one path uses each unordered pair, since two would give a \(2d\)-cycle. A dyadic cycle in the simple graph of hub pairs would lift to one in \(G_i\), so the number of paths is \(O(|Y_i|)\). Hence their interiors and every fixed-radius neighborhood of those interiors are negligible. At \(d=2\) this accounts for all sites losing two or more incidences. For \(d\ge4\), any length-\((d-2)\) path between distinct marks meets one of the packed interiors. Otherwise the two actual hub incidences either close a physical dyadic or extend the packing.

As in [uniform rooting](apex_limit.md#uniform-rooting), a subsequential uniform-site limit of \(F_i\) is a connected locally finite unimodular marked law \((F,o)\) of finite expected degree. Write \(M\) for its marks and \(F^+\) for the graph adjoining one common apex \(z\) adjacent to \(M\). Almost surely all the following hold throughout \(F\).

1. Every physical site has degree at least three in \(F^+\). The augmented graph has no dyadic cycle by the fixed-price tests.
2. Every site of \(F\) has distance at most \(r-1\) in \(F\) to a mark. Follow an original route to \(S_i\) and stop just before its first hub. This works for **every** remaining site even after the degree cutoff.
3. \(F\) passes the tests at every finite order. Any violation is visible in some finite bare ball, since even the disconnected image remaining after one deletion lies in a common finite ball of the connected \(F\). The finite test on \(G_i[U_i]\) excludes any such occurrence eventually. In particular all the marked comparisons in [the two-ended theorem](two_ended_marks.md) hold by deleting the common site of the added edges.

The apex is outside the law. We need the tests on \(F\), and dyadic exclusion on \(F^+\). We do not assert the tests on \(F^+\).

## A path bound independent of the induction

In the preceding sequence any family of \(o(n_i)\) disjoint paths in \(G_i[U_i]\) covers \(o(n_i)\) sites. Otherwise mark their directions, delete the additional hubs and retain the surviving intervals. They cover a positive fraction on a subsequence and have at most the previous number of components plus \(|Y_i|\). Their endpoints disappear locally by uniform integrability. In the limit they give a designated family of oriented double rays with positive probability that the root lies on one. There are no finite directed cycles by transfer. The [decorated line theorem](decorated_lines.md#statement), used with singleton groups, forbids marks anywhere on the event of a line. This contradicts property 2. This use of the line theorem is independent of the large congruent piece analysis below. In its marked one-ended case the geodesic line argument treats zero gcd. For positive gcd it installs finite arm and change witnesses on a designated line using one-endedness, then uses stationarity and the integer selection lemma. Neither argument requires bounds on congruent pieces.

Equivalently for every \(\epsilon>0\), with tests through a sufficiently large fixed order depending on \(r,\epsilon\), the mass covered by any \(p\) disjoint paths in the interior is at most
\[
                     \epsilon |U|+C_{r,\epsilon}(|S|+p).
\]
Indeed otherwise let both the cutoff order and the proposed constant tend to infinity together to obtain the preceding contradiction.

## Induction on the radius

At radius zero \(U\) is empty. Assume the theorem for \(r-1\) and negate it at \(r\), taking the test cutoff and the proposed constant both equal to \(i\). Then \(|U_i|>i|S_i|\), and \(S_i\ne\varnothing\), so we have the common marked limit above.

A finite component is impossible. With zero or one mark use the component itself, and with at least two marks adjoin \(z\), producing a forbidden one-defect comparison. Every component is marked by property 2. By the marked case of the [unique block argument](unique_block.md#proof), [two-ended exclusion](two_ended_marks.md) and [many-ended exclusion](many_ends.md), almost surely there is a unique infinite block \(B\), it is one-ended, and every component off \(B\) is finite with just one attachment. Here one uses the stationary marked assertions as formulated at the start of [many ends](many_ends.md). The unmarked case of the finite-host dichotomy is unnecessary. The marked argument uses only the local law and comparisons just verified. Rooting in \(B\) when required is legitimate by visibility and restriction of mass transport to pairs of block vertices.

For \(x\in B\), write \(E_x\) for \(x\) with all its attached components. This is finite by local finiteness. If nontrivial it has one or two interior marks by the [finite-side test](apex_limit.md#finite-sides-and-the-number-of-ends). Indeed with none use the group alone, and with at least three attach \(z\) to the interior marks. In either case only \(x\) could have degree below three. Pruning a possible leaf \(x\) leaves at most its neighbor bivalent, a contradiction.

**The radius drops inside each group.** In \(F[E_x]\) take the boundary
\[
                      S_x=\{x\}\cup(M\cap E_x).
\]
It has at most three sites. All other vertices have degree at least three there because they are unmarked and have no exterior incidences. A route of length at most \(r-1\) to a mark either reaches an internal mark or meets \(x\) before leaving the group. Property 3 passes to every finite subgraph of \(F\). Applying the induction hypothesis gives the deterministic bound
\[
                       |E_x|\le 3(1+C_{r-1})
\]
simultaneously for every \(x\). There is no comparison of the ambient graph with two bivalents in this step.

Each group containing a mark supplies a private arm from its base to \(z\) of power cost, allowing one or two, by [joint fusion](apex_limit.md#power-costs-at-the-actual-physical-joints). In particular each bivalent of \(B\) has such an arm. These are physical paths using only the corresponding group before \(z\).

## Replacing the host assumption in the diameter test

The one point in [large congruent pieces](large_congruent.md#degrees-and-the-short-diameter-test) where the source of the marked limit matters is the diameter test. In the present setting there is a stronger substitute.

In a realization as above let \(R\) run over connected finite subgraphs of \(B\) of order \(n\to\infty\) with \(o(n)\) contact sites \(A\), where all omitted \(B\)-incidences at vertices of \(R\) are at \(A\). Then every simple path in \(R\) has \(o(n)\) vertices. To see this, adjoin all groups \(E_x\) for \(x\in R\), and adjoin \(z\) and the represented mark edges. Use \(A\cup\{z\}\) as boundary. This is a finite subgraph of \(F^+\), of order between \(n\) and \(3(1+C_{r-1})n+1\). All interior degrees are at least three. The interior is a subgraph of \(F\), so it passes **all** finite tests. Every interior site is within distance \(r\) of the boundary. Indeed follow a path of length at most \(r-1\) in \(F\) to a mark. If it first encounters a missing incidence, the preceding site is a contact. Otherwise append the mark edge to \(z\).

A linear path in \(R\) would leave linear mass on at most \(|A|+1=o(n)\) disjoint interior paths after deleting contacts. This contradicts the independent path bound. In particular \(R\) has diameter \(o(n)\). No transfer to a 3-connected skeleton or exclusion of unmarked strips is needed.

## Eliminating every change gcd

Use the gcd \(g\) of positive length changes of finite sections on arbitrary double rays of \(B\), with \(g=0\) for no changes. For \(g=1,2\), [one-ended marks](one_end_marks.md#removing-the-extension-requirement-at-small-gcd) forbids any infinite connected region staying within bounded distance of the marks. The whole of \(F\) is such a region by property 2.

Otherwise all changes agree with zero modulo some integer \(d>2\), using \(d=4\) in the case \(g=0\). Apply [large congruent pieces](large_congruent.md) with its diameter paragraph replaced by the preceding proof, followed by [the traversal bound](zigzag_choices.md#an-unbounded-number-of-changes-on-a-full-terminal-path) and [the density theorem](ratio_route.md). The last conclusion of the density theorem excludes exactly this congruence, including equality. For clarity the other inputs of that chain are as follows.

* \(B\) is locally finite, 2-connected and one-ended, and has the bounded groups and private power arms proved above. The degree and two-pole arguments use actual finite pieces of \(B\), with their interior groups and selected apex edges. The [one-incidence version](nonbare_path.md) applies even when a nontrivial group has just one mark. Bounded group orders give the required spare-arm bounds in the [exact-slot argument](adaptive_slots.md#exact-slots-with-a-local-bound-on-spare-arms).
* The comparisons adjoining \(z\) or fusing it with one existing pole pass by property 3, since deleting that one site leaves a physical subgraph of \(F\). In the depth-first size-from-path argument on an augmented finite graph, root its component containing \(z\) at \(z\). Each tested child subtree then lies in \(F\). Replacing its ancestor stack by one fresh vertex again needs just one deletion. Treat any other components separately.
* The diameter input is used for runs of series links, bands and nested expansions. All are covered by the substitute above. The 3-connected infinite torso used later in that argument is derived by the intrinsic reduction inside \(B\) under a hypothetical bound on piece orders. It is independent of any finite host.

This exhausts the possibilities and proves the induction. Constants are non-effective here. The result applies to supported interiors, including entire components behind a cut. It gives no bound on a truncated neighborhood whose sites have unrestricted additional neighbors beyond the neighborhood.
