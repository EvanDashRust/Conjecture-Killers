# Two colors on the off-track components

31 December 2026 UTC. This closes the large-contact alternative of [Vivian 666](https://github.com/EvanDashRust/Conjecture-Killers/blob/99bbb6cd/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-666.md). The proof uses the *freedom to change which two contacts* supply a variation. They must be on the same rail. It gives no claim about a prescribed pair at large contact count.

Use a finite simple dyadic-free **minimum one-defect** graph H of order N, cubic except possibly for its sole bivalent root, in [Vivian 664](https://github.com/EvanDashRust/Conjecture-Killers/blob/0108b4ba/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-664.md) §1. Take a two-edge-cut annulus avoiding the root with a bypass. Write E for total prices of pairs of disjoint through tracks, either pairing, including actual inner crossing edges. Fix a pair of minimum total cost. Both tracks use shell vertices. Call those two disjoint lists of vertices the X and Y rails. Each site has just one unreserved incidence after reserving the track and actual boundary edges.

**Theorem.** Either E has two values with positive difference at most **four**, or the shell consists of an ordinary aligned ladder, with singleton E. There is no bound on shell order, number of rail contacts, track lengths or sizes of hidden bodies in this result.

Suppose no such positive difference exists. A connected component C of the shell off both rails has k incoming contacts, each consisting of a distinct rail site, its lead edge and the inward tip in C. Color the contact by its rail. Every vertex of C has internal degree plus number of leads equal to three. Every branch behind a bridge of C has a contact, else that bridge would be a bridge in H. In particular k is at least two. A direct extra edge between rail sites is treated separately.

## 1. A short path can see very few tips of one color

For same-color contacts let h be their rail distance and t the length of **any simple internal path** between tips, allowing zero at a shared tip. Replacing the intervening segment by that path with its leads gives a genuine pair, changing the minimum total by
\[
                            t+2-h.
\]
It is zero or at least five. Also \(t+2+h\) cannot be a dyadic, by the simple cycle on the same detour. Consequently:

* A shared tip of that color is impossible. For \(t=0\), equality forces a square.
* For \(1\le t\le3\), we have \(h=t+2\). In particular \(t=2\) is impossible by the octagon.
* Any subpath of C of length at most four contains at most two tips of each color. Indeed three in order at total separation at most three would force the outer distance to be the sum of the inner two distances minus two. It exceeds each inner distance, which is impossible on a line. At total separation four the inner separations must be one and three in some order. Thus the inner rail distances are three and five and the outer is either eight or two. Eight shortens the reference and two gives change four.

These tests apply to actual leads. Later, private extensions from a block to those leads need only preserve **differences**, with no assertion that their cost is one.

## 2. A cyclic component with at least three leads has an accessible block

Assume \(k\ge3\) and C contains a cycle. Since C is subcubic, its nonbridge blocks are vertex-disjoint, each 2-connected. Contract each to a node. The remaining graph is a tree, possibly a point. In any such block B its bivalent vertices have one free incidence each, directly a lead or a bridge into a separate branch. At least two bivalents exist by the one-defect minimum applied to B itself, which has order less than N.

Give each bivalent in B the nonempty set of colors reachable on its free incidence without meeting B again. Choose witnesses inside that branch up to the lead. Witnesses at distinct vertices are disjoint and end at distinct rail sites. Every contact in C is assigned to one of the incidences. A bridge leading to a tree with no further cyclic block offers **both** colors. A farthest vertex in that tree has degree one in C, hence two leads, necessarily opposite by §1.

Consider the ends of the minimal subtree spanning all cyclic nodes, also allowing the sole node. At each such B at most one bivalent, called the anchor when present, leads to another cyclic node. We may choose one of these B with two distinct bivalents s,t offering a common color, say X. Indeed a failure at a block would require exactly two bivalents with singleton, opposite offers. When it is the sole cyclic node this means just two direct leads. Otherwise the nonanchor has a single direct lead of one color and *all* other leads are the opposite color. Failure also at a different end would likewise give a unique lead of its color there. These direct leads are distinct, so that would leave just two in total.

Fix simple extensions from s,t to their X contacts. Two simple s,t paths in B differing by one through four are impossible since extending them produces two prices in E at that difference. More generally the same holds for **any two different X-offering vertices** of B. Every bivalent outside the anchor which does not offer X is an actual direct Y tip.

## 3. Parallel strands

In B retain s,t and all vertices of degree three and suppress the other bivalents into strands, recording their physical lengths. No loop can arise by 2-connectivity with two retained roots. Branch sites can offer both colors without being direct tips. Thus we allow arbitrarily long strands.

Suppose two parallel strands join x to y. Their length difference cannot be positive and at most four. Indeed a simple s,t path using a specified strand exists by 2-connectivity (link the two roots disjointly to x,y and stop at first contacts, allowing coincidences). It cannot use the other strand, so substitution is allowed. The cycle formed by the two strands thus has length \(n\ge6\), by simplicity and square exclusion.

On a cyclic list of length \(n\ge6\) take the **four positions** giving arc differences from x between one and four. With x at zero these are the positions at
\[
 \begin{cases}
 n/2-2,\ n/2-1,\ n/2+1,\ n/2+2 & (n\ \text{even}),\\
 (n-3)/2,\ (n-1)/2,\ (n+1)/2,\ (n+3)/2 & (n\ \text{odd}).
 \end{cases}
\]
Their span in that order is at most four. None is y by the strand difference test, so all four are suppressed sites. If one offers X, approach x in B from s avoiding y, allowing the trivial approach if \(s=x\), using t instead if \(s=y\). This approach stopped at x misses both strand interiors. The two arcs from x to the selected site give the forbidden difference between two X-offering vertices. Otherwise at least three positions are direct Y tips by §2. This contradicts §1 on the short subpath spanning the four. Hence the suppressed graph is simple.

## 4. A peripheral switch with movable endpoint

Complete by an st edge, treated as virtual even if a physical strand exists. The simple suppressed graph is 2-connected by projection after a deletion and has a nonroot of degree three. Use the [separating-pair reduction](fixed_two_spare_step.md#reduction-to-a-peripheral-cycle). For clarity, at each separating pair retain one component missing both current roots (surviving roots are adjacent), its edges to the pair and a new virtual edge between the pair as new roots. This preserves all nonroot degrees, and 2-connectivity follows since after one deletion every remaining component can reach a surviving pole and the two poles are joined if both survive. A nonroot always remains, so order stays at least four and strictly drops until we have a simple 3-connected R with virtual edge ab. At each step two disjoint links from the preceding roots to the pair exist by 2-connectivity, allowing trivial links. They cannot use the old virtual edge since both roots are occupied, and miss the new interior by first contact. Composing these links gives disjoint physical approaches from s,t to a,b, in some order, missing the expanded nonvirtual R except at their respective targets.

Take a peripheral cycle through a missing b, using the [peripheral decomposition](movable_step.md#a-cycle-decomposition-with-one-vertex-avoided) on a cycle through a in \(R-b\). It is induced with connected complement. On its physical expansion, each original vertex other than a is approachable privately from b. It has an edge off the cycle and the approach uses the connected complement then that edge, expanding the strands. This avoids the virtual edge. An original vertex at a positive imbalance at most four from a would therefore give two simple paths from s to t at this difference using the two private approaches. The rim has at least three original vertices. At length at most five at least one such vertex works since at most one is exactly antipodal.

At length at least six, take the four positions of §3 from a. They must all be suppressed sites. If one offers X, keep the approach to a from its assigned old root, follow either rim arc to the site and use its X extension. These are paths between distinct X-offering vertices, since s,t were retained and no eliminated root lies in the final interior. They give a forbidden difference. Otherwise at least three are actual Y tips on a path of length at most four, again impossible. This excludes **every cyclic C with \(k\ge3\)**.

## 5. The tree case and the shell

A tree C cannot be a singleton, since that repeats a color at one tip. Every leaf has both colors. No tip at distance two from a leaf is possible by §1. If the tree contains a branch vertex (degree three), choose one with two pendant paths to leaves, for example a farthest branch from a fixed leaf. Their lengths are one or two, since any degree-two site has a lead. If both are one the two leaves are at distance two. If one is one and one is two the first leaf is at distance two from the middle of the second arm. If both are two the path between the leaves has length four with both colors at either end and a lead at a middle site, also impossible by §1. Thus C is a path, which can only be a single edge by the distance-two rule at its end. Its two tips both have both colors and the contact distance on each rail is three.

For \(k=2\) with a nontrivial C the two inward tips are distinct by 2-connectivity of H. They are bivalent and all other sites of C are cubic. The [true terminal comparison](terminal_comparison.md) and the two-end step give variation by one or two, ruling out a same-rail pair. A direct extra same-rail edge duplicates a rail edge or shortens. Thus the only groups left are ordinary cross pairs and the special two-vertex group just identified.

We include the short last argument of Vivian 666 §5 for dependency clarity. Two inverted crosses on distinct supports swap the tracks using the opposite prefixes and suffixes, changing total by the sum of the two costs minus the sum of the two index gaps. A special group must be aligned, since its two disjoint cost-two crosses otherwise shorten by two. Write its indices as \(i,i+3\) on X and \(j,j+3\) on Y. The paired cross from \(i+1\) ends at k distinct from \(j,j+3\), at price p. For \(k<j+3\) invert it against the long diagonal from i to \(j+3\), giving change \(p+k-j-1\). For \(k>j\) invert it against the other diagonal, giving \(p+1+j-k\). At least one swap applies. Thus p cannot be a variable ordinary cross (its variation is one or two), so \(p=1,2\). For k between the special indices one change is one through three. For \(k>j+3\) the second is negative. For \(k<j\) only \(p=2,k=j-1\) avoids a negative change. In that case invert against the short cross at i for change two. This excludes all special groups.

Among ordinary groups an inversion with a variable cross again supplies a small step. Two direct edges inverted either shorten or form a square. Hence the matching is monotone, pairing equal ranks, and we have exactly the aligned ladder. Two through tracks must both meet each two-site column, using one site each, so neither can take a transverse passage and the total is constant. This proves the theorem.

This is a written proof. The [finite control](check_two_color_shell.txt) tests local constraints and synthetic block steps separately. It does not require an actual counterexample.

For the control run `python check_two_color_shell.py /path/to/geng 15` using nauty 2.9.3. Across 49,242 simple square-free 2-connected subcubic graphs of minimum degree two with at least two bivalents, try every set of at least two X-offering bivalents, retaining just the 1,835 sets with no X-pair having paths differing by one through four. For each possible one-site exemption among the remaining sites, including none, the remaining direct Y tips violate the short-path test (20,195 checks). The computation tests a necessary condition. It allows octagons in the synthetic blocks while imposing the short-path rule implied by octagon exclusion in H. The written reduction and final swaps also received a separate proof review.
