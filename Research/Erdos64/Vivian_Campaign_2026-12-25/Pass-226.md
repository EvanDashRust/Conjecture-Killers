# Pass 226 — Transfer to the rank minimum; exact multiport descent even in cubic graphs

**Status: OPEN.** This pass follows the principal's [rank-splitting proposal](https://github.com/EvanDashRust/Conjecture-Killers/blob/ca5bcd71f71ef9db81e794c86026cd53f24208fb/Research/Erdos64/work/astra63/rank_split.md). We transfer two of our finite order-comparison tools to the cycle-rank minimum and extend the splitting operation from one high-degree vertex to arbitrary connected blocks, including ordinary cubic paths. We also give exact degree-relaxed countermodels to the claim that the local four-path partition tests alone must yield a descent. The new minimizing measure remains separate from the order minimum M and the growing hypotheses of [Operation Vise](https://github.com/EvanDashRust/Conjecture-Killers/blob/ca5bcd71f71ef9db81e794c86026cd53f24208fb/Research/Erdos64/work/astra63/ViseHandoff.md).

## 1. The rank-comparison budget is inherited by physical subgraphs

Use R=R_2 for the least cycle rank of a connected nonempty simple dyadic-free graph of minimum degree two with at most two bivalent sites. At finite R choose J of smallest order n. Write r(G)=|E(G)|-|V(G)|+c(G), including all nonempty components (and any isolated sites). The unrestricted conjecture would follow from R=infinity, though R finite alone is not a counterexample to the original minimum-degree-three assertion.

By the principal's cutvertex proof at this measure, J is 2-connected. It has exactly two bivalent sites s,t, and high sites are independent; deleting an edge between high sites would reduce rank without creating a new bivalent. The degree sum gives

    n + sum_{v:deg(v)>=4}(deg(v)-3) = 2R,  n<=2R.                (1)

Because every edge of J lies on a cycle, every proper edge-subgraph of J has total cycle rank strictly less than R. One proof is to view the cycle space over the binary field: missing an edge e imposes a nontrivial zero-coordinate condition on the original cycle space, since some cycle contains e. Adding isolated vertices makes no difference. This assertion is not true for an arbitrary connected graph with bridges, which is why the rank-minimum cutvertex step matters.

It follows that any nonempty proper physical edge-subgraph with total positive degree deficit at most two is impossible. Prune a leaf if present; a leaf consumes both units and the pruning leaves a nonempty minimum-degree-two core with at most two bivalents. No isolated vertex can fit the original deficit bound. A component has rank strictly below R. This transfers the physical-subgraph comparisons of [UnrestrictedPoleCuts](https://github.com/EvanDashRust/Conjecture-Killers/blob/becce34c9485c3251fa008afb5a635cc0b16041d/Research/Erdos64/work/shore_push/UnrestrictedPoleCuts.md) verbatim: s,t cannot be adjacent (delete both, leaving at most two lost incidences); and J+st is a simple 3-connected host. For the latter, retain a nonempty terminal-free shore behind at most two sites of J+st, retaining each boundary site with at least two contacts. A single-contact boundary site costs one deficiency at its surviving neighbor; a double-contact site costs one at itself. All other interior degrees are preserved. This is a proper physical subgraph of deficit at most two. The same physical comparisons license the stated three-shore restrictions of that source, not comparisons on arbitrary nonphysical order-smaller graphs.

### Incidence projection at R

In a bipartite physical subgraph of J, select some incidences with exactly two selected at each used row and total column deficit at most two over the used columns. Suppress each used row to obtain an edge on its selected columns. The projection is simple by C4 exclusion, preserves total cycle rank of the selected subgraph, and a dyadic in the projection lifts to twice that length in J. Pruning a leaf works as in the [principal incidence-packing proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/ca5bcd71f71ef9db81e794c86026cd53f24208fb/Research/Erdos64/work/astra63/incidence_packing.md).

A nonempty such selection cannot include all edges of J. Otherwise every used row would have degree exactly two in J, so there would be at most two rows and at most two projected edges; no nonempty simple graph with at most two edges has total positive degree deficit at most two over its active vertices. Thus the comparison is now strictly below R regardless of the number of projected vertices. This is also true if the bipartite incidence graph is not physical in J but is dyadic-free of **total cycle rank strictly below R**, since selection and suppression cannot increase that rank. In the one-/two-free-column polynomial argument, the pruning of the free (nonadjacent when both are freed) columns leads to the same lower-rank component. If a selection used all J edges it would still have only two rows and hence no nonempty projected core of minimum degree two after the indicated pruning.

Consequently the tag inequality (3) and the incidence-capacity bounds (8) of that source hold on the physical bipartite subgraphs of the rank-minimizer J, and on any dyadic-free bipartite graph of total rank below R. The four-column shadow proof of [Pass 223](Pass-223.md) is independent of minimizing measure. Thus every such bipartite graph of order at least 20 has deficit at least eight, with the same equality all-trims degree condition. The order lower bound of 24 applies to J itself because J is a witness in the order-minimum M class, not because R=n.

In particular **Pass 225 sections 1--2 transfer to R**: if B=J-{s,t,w} is bipartite, w has at least eight deficient neighbors in B. At degree exactly eight the twelve sockets and equal-part conclusion hold and

    n <= 32*2^(h/2)-13/2,

where h counts the other high sites. For h<=2, n<=49 in this equality regime. Here n is the order of the rank minimum, a different graph from the order minimum. In the degree-eight split of Pass 225 section 3, B is connected, and restoring the two clones gives a connected graph S with n-1 sites and e(J)-4 edges, hence rank R-3. All the further deletions used in its robust odd-cycle pair test do not increase total rank. Thus the robust split test transfers too, even though S is no longer a subgraph of J. No other previously established finite order comparison is automatically transferred by this argument.

## 2. The many-hub ceiling survives the rank minimization

Fix Delta>=3 and a set Y of t vertices of this rank-minimum J such that F=J-Y has maximum degree at most Delta. The desired new conclusion is

    n <= K_Delta(1+t),   R <= 2K_Delta(1+t).                    (2)

Here the constants remain non-effective. The result has identical form to the finite order-minimum bound of Pass 223, but supports the principal's new minimizing measure.

Use the same block-tree marking procedure as Pass 223: mark surviving terminals; in each component with cut vertices mark every open leaf block lacking a mark; in every terminal-free component with no cut vertices mark two sites (one for a singleton); add up to three extra sites as needed. The relevant open bodies are terminal-free open leaf blocks with a unique joint x and terminal-free whole components with no joint. Their interiors are pairwise disjoint, miss both terminals, and their edges including boundary contacts are disjoint. Every interior site's original degree is at least three. All exits go to Y or the single joint. The required two-neighbor condition in F off the marks follows from its block tree as before.

Fold all actual Y labels of a body to a fresh apex, keeping the joint if there is one. Repeated incidences directly give a physical two-edge opening between distinct Y labels. Otherwise the fold is simple. A dyadic in it must use the apex; opened at the apex it gives a physical power-length path between *distinct* Y labels, with private interior after joint thinning. If the fold is dyadic-free, pruning leaves produces a nonempty graph with at most two bivalents and the same rank as the connected fold, by the edge-count argument of Pass 223. Such a fold must have rank at least R. It need not have fewer than n sites. The replacement for the order exception is an entirely finite **edge budget**:

* A successful fold has at least R+1 edges (its surviving core is nonempty with more than one vertex). All those edges are distinct actual boundary or internal edges of its body.
* From (1), e(J)=n+R-1<=3R-1, and the bodies' edge sets are disjoint.
* Thus there are at most two successful bodies; three would already consume at least 3R+3 edges.

Pick one opening per remaining body, keeping at most one leaf body per joint. At most Delta bodies use any joint. For a fixed power D>=2 their projected graph on Y is simple and dyadic-free, by disjoint physical interiors and the exact common scale. Moreover it is 2-degenerate at the rank minimum. Otherwise take a connected min-degree-three subgraph of this projected graph. Lift its edges to the disjoint physical paths. Subdivision preserves rank, so the lifted subgraph has equal rank to the logical graph. It is a proper edge-subgraph of J: if it were all J edges every internal path site would be a bivalent of J, while a simple min-degree-three graph has at least six edges and there is at least one distinct interior site for every edge of physical length D>=2. J has only two bivalents. Thus the logical graph is a dyadic-free witness of rank strictly below R, contradiction.

There are at most min(2t,n/(D-1)) selected openings at price D. Their sum over powers is at most 2t(log_2(2n/t)+1), with zero interpretation when t=0. Undo the thinning and count at most two marks per body and the bounded exceptional marks. The same slack bound as Pass 223 works:

    |Z| <= 12+4Delta t(log_2(2n/t)+1).

The second condition (T) of the [many-hub theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/ca5bcd71f71ef9db81e794c86026cd53f24208fb/Research/Erdos64/work/astra63/many_hubs.md) follows from 3-connectivity of J+st for unmarked sets avoiding Y contacts (use three added marks to ensure surviving exterior). Its first condition was established by the block-tree marking. Applying that theorem and absorbing the logarithm in n/(1+t) exactly as in Pass 223 proves the first inequality of (2). No growing sequence of rank minima is assumed; the only non-effective input is the already stated many-hub theorem.

For the second inequality note all high sites of J are independent. Each edge has at least one nonhigh end, so e(J)<=3n, whence R=e(J)-n+1<=2n+1; more precisely the two nonadjacent bivalents contribute degree two, giving e(J)<=3n-2 and R<=2n-1. This proves (2) as written. For every fixed k>=3,

    |{v:deg_J(v)>k}| >= n/K_k - 1 >= R/(2K_k) - 1.

This rank-minimum ceiling is genuinely conditional on the high-site count, not an unconditional numerical cap. It shows that the change of minimum does not discard the previously developed finite density route.

## 3. Exact connected-block detachment: a rank descent also available in cubic graphs

The principal's single-vertex split extends to a connected induced block U. Keep every exterior vertex and all edges not internal to U, replacing the incidences at U by k independent new sites, called clones. Assign every boundary edge of U to exactly one clone; require each clone receives at least three incident edges, and no two assigned to the same clone have the same outside end. The latter condition ensures simplicity. For now U misses s,t, so all exterior degrees and the two deficiencies are unchanged. In particular every resulting component has minimum degree at least two and at most two bivalents. There is no requirement that J-U, or the resulting graph Q, be connected.

Write h_U=|E(U)|-|U|+1. If c is the number of components of Q, then

    total rank(Q) = R - (h_U+k-1) + (c-1).                     (3)

If h_U+k-1>0 and c=1, rank decreases; if c>=2, total rank is at most R+c-1 < cR since R>1. Hence at least one component has rank below R. If h_U=0 and k=1, connected Q has same rank and smaller order whenever |U|>1, so the order tie-break applies. In the disconnected case the same smaller-rank argument applies. Consequently any such **wholly dyadic-free replacement** gives a descent, apart from the trivial one-vertex no-change case. More strongly when c>=2 at least one necessarily lower-rank component itself must contain a dyadic. One can perform the replacements simultaneously on pairwise disjoint connected blocks (including interblock edges if their remapping remains simple). The rank formula has the sum of the nonnegative h_U+k-1 losses; the same comparison works, with the order tie-break if all losses zero and order strictly decreased.

For one block the obstruction to dyadic-free detachment is exact. A cycle in Q avoiding all clones is already an original cycle. A dyadic visiting one clone opens into a physical exterior path between two ports assigned to that clone, of length exactly the dyadic, measured including the two boundary edges. The old anchor vertices in U may be equal or different; if equal this was already a physical dyadic. A simple dyadic visiting j>=2 clones decomposes into j paths outside U, internally vertex-disjoint **including the outside endpoints**. Each joins two consecutive distinct clones in a cyclic ordering of the j clones; for j=2 there are two parallel turns between the same two clone labels. Their physical edge counts including boundary edges sum to the dyadic. Conversely any such family with distinct clone labels gives the stated simple cycle in Q. Exterior paths may have length two when two distinct ports share an outside endpoint, but the two-port assignment then has to avoid parallel edges at a single clone.

With k=2 the exact test therefore has just two obstructions:

1. a single power-length exterior path whose ports are assigned to the **same** clone;
2. two disjoint-exterior paths whose lengths sum to a power, each having ports assigned to **opposite** clones.

The first, absent in a single-vertex split, is essential. In particular an arbitrary block replacement cannot be declared safe simply because no complementary pair occurs. All statements concern actual physical paths avoiding U internally, not symbolic lengths lacking support.

If no power-length single exterior path exists and no outside endpoint repeats, the principal's valuation-color test carries over to any block with p>=6 ports. Every balanced split into groups of at least three must have two opposing-color crossing turns of the same valuation, disjoint in their exterior supports. Indeed the two path lengths are nonpowers with the same 2-adic valuation and opposite reduced odd parts modulo four. Thus for p>=7 each color-turn graph has a component on at least p-2 ports, with the same independent valuation flips, and the simultaneous cross-port graph has independence number at most two. The p=6 exceptional component profile remains 2+2+2. These are now tests on full cubic blocks without any high vertex.

## 4. The explicit six-port cubic four-path test

Assume the rank-minimum J is triangle-free and subcubic. Remove s,t. Each component of the remainder has a contact to **both** terminals: otherwise removing its sole terminal neighbor would disconnect the 2-connected J. There are thus at most two components, since each terminal has degree two. As n>=24, at least one component has at least 11 sites. Its max degree is three, so a ball of radius two has at most 1+3+6=10 sites; it has an induced four-site shortest path U. All four sites were cubic in J, so their boundary contains six physical ports, two at each end and one at each middle site. Label them 0,1 at anchor u_0; 2 at u_1; 3 at u_2; 4,5 at u_3.

A shared outside endpoint on consecutive anchors gives a triangle; on anchors at distance two it gives a square. At most one outside endpoint is therefore shared, necessarily at the two ends of U (two shared endpoints would again give a square). If it occurs, relabel to ports 0,4. A 3+3 partition into two cubic clones is simple precisely when this pair is separated, when present. There are ten unordered partitions without the duplicate, six with it. Every one is a valid degree-preserving **rank-reducing candidate** by (3), including a disconnected result via the component comparison. Each must fail by one of the two explicit exterior obstructions listed in section 3.

Here are universally sound port-record exclusions for this path:
* A single power-length path joining two ports of the same old anchor is already a dyadic in J, so exclude 01 and 45 from single records.
* Two exterior-disjoint paths on two different pairs of ports with the same distinct anchor endpoints would form an original simple dyadic when summed. In the four-path only the two matchings 04|15 and 05|14 are thereby excluded.
* When ports 0,4 share an outside endpoint v, a pair witness using both of them must use them in the same exterior path, of length two via v. It cannot use them on different exterior-disjoint paths. The other path then has length D-2. It joins two of the four remaining ports (at distinct old anchors). If its old anchors have distance two on the original pentagon u_0 u_1 u_2 u_3 v u_0, the two-edge arc closes a physical D-cycle; it is disjoint from the other path because that path avoids v and U internally. Hence the remaining endpoints must be adjacent on U. These are sound exclusions; other original dyadic constraints may remove more records.

Enumerating unordered records on the six ports, without claiming realizability, gives the following ceilings and minimum covers. Each record covers just the partitions it obstructs (same-side for a single power path, opposite sides for both turns of a complementary pair):

| Contact profile | Partitions | Single records not immediately excluded | Pair records not immediately excluded | Minimum number covering all partitions (single only / pair only / mixed) |
|---|---:|---:|---:|---:|
| Six distinct | 10 | 13 | 43 | 3 / 3 / 3 |
| One shared outside site | 6 | 12 | 30 | 2 / 2 / 2 |

The small catalogue is useful for an actual search for a splitting cut in a cubic host. With distinct contacts, if only three single power-path records cover the cuts, their edges necessarily form a triangle: any other simple graph with three edges on six ports is bipartite and has a balanced proper coloring (check a three-edge tree, a two-edge path plus one edge, or a matching). That triangle obstruction concerns boundary ports, not necessarily a physical triangle in J.

## 5. Exact countermodels: the local test alone cannot yield universal descent

The four-path replacement must use the global degree assumptions or further properties of a rank-minimum witness. Here are two explicit degree-relaxed physical controls showing the local obstruction is real. In both, use the four-site path U as above, six distinct outside neighbors p_0,...,p_5, a single unit spoke from each old anchor to its p_i, and the following exterior links. Every exterior link is a private simple path of the indicated actual edge length; all internal sites of different links are distinct and disjoint from the original four sites and six outside neighbors.

**Single-path triangle:** links (0,2,length 2), (2,3,length 6), (0,3,length 14). The exterior route lengths including spokes are 4,8,16 on these pairs. Their port triangle forces at least two of them into the same clone for each partition. The original graph has order 29 and exact cycle lengths {5,9,12,18,19,22,23}. It is dyadic-free but every one of the ten detachments has a dyadic.

**Pair-only control:** exterior links

    (0,3,34), (1,5,26), (1,4,38),
    (3,5,22), (2,5,26), (3,4,34).

Thus the three turn matchings 03|15, 14|35, 25|34 have physical path length pairs respectively (36,28), (40,24), (28,36), all summing to 64. Each pair uses four distinct ports and disjoint actual exterior paths. These three records cover the ten balanced partitions. The original graph has order 184, 46 simple cycles and exact length set

    25,30,31,37,38,43,51,52,55,58,61,65,66,69,73,76,77,
    84,85,86,87,89,91,92,94,98,99,101,104,105,108,120,123,
    125,126,127,130,137,161.

None is dyadic. Moreover literal path enumeration finds **no** single power exterior path between any two of the six ports, even a path traversing several exterior links. All ten partitions have a 64-cycle (four also have a 128-cycle). This model satisfies the local rank-split obstruction for the entire four-path U and internally avoids dyadics, even with no single power-path obstruction. It is not a counterexample to #64 or to the rank-minimum program: the long links have abundant bivalent interiors. Some exterior branch vertices also have larger degrees than a cubic host. It shows why just an abstract local partition or valuation combinatorics argument is insufficient; the full degree constraints and surrounding rank-minimal comparisons must enter.

## 6. Verification and remaining targets

The independent native replay `RankDetach226.js` generates the contact catalogues and exact minimum record covers. It exhausts all simple graphs on the six outside neighbors (32,768 instances), and on the five outside neighbors of the repeated-contact profile (1,024 instances), keeping those with original dyadic-free four-path hosts. There are respectively 94 and 13 such original graphs. For every admissible split, it compares literal quotient dyadics against actual single/pair exterior-path obstructions and checks the rank formula including disconnected cases. Of 940 first-profile splits, 408 contain a dyadic and 532 do not; of 78 repeated-contact splits, 26 contain a dyadic and 52 do not. No mismatch. These small hosts happen to have only single-path obstructions; this is not extrapolated to larger hosts. The second replay `RankDetachModels226.js` independently enumerates literal simple cycles and exterior paths on the expanded 29- and 184-site models above, and their twenty split graphs. Their receipts are archived.

The immediate next target is a global rank-minimum restriction that forbids the two degree-relaxed constructions after their surrounding bodies are filled, or another simultaneous block surgery with a verified exact obstruction test. The rank-minimum ceiling of section 2 can be used in parallel, but its high-site count is still unbounded in the general problem. The previous t=7 three-affine-predicate case also remains unresolved. No Lean certification or unrestricted result is asserted.
