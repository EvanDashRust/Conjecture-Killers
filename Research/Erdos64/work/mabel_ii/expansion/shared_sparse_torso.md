# A single sparse graph of pairs detects every large tree-depth witness

2 January 2027 UTC. This strengthens [the fractional width test](shared_pair_endpoint.md) from treewidth to tree-depth, and gives an actual set of unordered pairs, without multiplicities or LP weights. It combines [the depth recurrence](shared_depth_endpoint.md) with a second descent using [the terminal partition](terminal_partition.md). No claims about cycle lengths are made in the auxiliary graph.

## 1. The conclusion

Use the hypotheses of [the critical terminal endpoint](terminal_endpoint.md#1-statement), with \(\beta=1/(2+\eta)<1/2,\ p=1/\beta\). For every growing integer h there is a subset Y of the actual vertices and a simple graph K on Y such that
\[
 \boxed{\begin{gathered}
            |Y|=o(n h^{1-p}),\qquad |E(K)|=o(n h^{2-p}),\\
     \operatorname{td}(F)\le 2h+1+
                     7\sqrt{|E(K[V(F)\cap Y])|}
                \qquad\text{for every subgraph F of X.}
 \end{gathered}}                                                 \tag{1}
\]
Edges of K can be virtual. They may include a pair that occurs at many nodes, but each such pair is paid for only once. The same statements with big-O use only the [ordinary terminal bound](terminal_partition.md#1-the-estimate) on a host with at most one original low site.

Consequently every subgraph of depth above \(4h\) contains **at least \(h^2/49\) different pairs** from this one set. This holds for the physical supports of minors of depth above \(4h\) as well, by minor monotonicity of tree-depth. Thus for any nonnegative weights \(s_i\) on these tests with load at most one on each pair of vertices,
\[
                          \sum_i s_i=o(n/h^p).                  \tag{2}
\]
The tests need no lower bound on degree or upper bound on order. One vertex may be common to all tests. No dual optimization is needed. This version has the same endpoint exponent for pathwidth and treewidth. In particular it suffices that the opposite fractional lower bound holds for tree-depth, even if no large individual treewidth is known.

## 2. A hierarchy with light separator bags

Here is the required general descent. In X mark d sites covering all low sites, prescribe M different unmarked terminals, and fix \(k<M\). Use a rooted hierarchy with a separator bag at every internal node and a whole-region bag at each leaf. The private vertices of a leaf occur at no other node, every leaf has at most k private terminals, and its other sites lie in its parent bag. For \(q=1,2\) and any \(0<\sigma<1-2\beta\), the hierarchy can be chosen so that
\[
                  \sum_{B\ {\rm internal}}|B|^q
           \ll_\sigma n^{q\beta}(M/k)^{1-q\beta}
                              +d^q(M/k)^\sigma.                 \tag{3}
\]
All graph edges are covered, and occurrences of each physical vertex are connected in the hierarchy. In particular this is a tree decomposition, with no bound on the size of a whole-region leaf in (3).

Take \(0<2\epsilon<\sigma\) and then choose a large integer R depending on \(\epsilon,\sigma,\beta\) and the coefficient of the ordinary terminal estimate. Let J be least with \(R^J k\ge M\). At stages \(j=1,\ldots,J\) use caps \(s=R^{J-j}k\). Starting from X, each current node has \(m\le Rs\) unmarked terminals, b marks and l private vertices. The marks include all missing stars. Stop permanently once \(m\le k\). If \(k<m\le s\), carry the node without creating a bag, charging \(D=b\). Otherwise use the ordinary terminal estimate in this induced graph at cap s. Take its entire deletion as a bag, and the closures of its private groups as children, marking exactly their actual exterior sites. The deleted set includes the b marks. Let D be the deletion size plus the sum of exterior counts. In either case
\[
                  D\le C\{R^{1-\beta} l^\beta+R^\epsilon b\}.    \tag{4}
\]
This uses \((l+b)^\beta\le l^\beta+b^\beta\) in the first term with care about its factor. In applying (4) **do not** multiply b by \(R^{1-\beta}\). Instead, if \(b>l\), mark every remaining terminal and take the entire region as a single leaf, charging one separator containing the old marks and the terminals. This costs at most \(2(b+m)\le4b\) including repeated names into that leaf. Its private sites are now nonterminals. If \(b\le l\) use \(l+b\le2l\). The constant C is independent of R. A carried node does not duplicate a site. Every actual star at a surviving private site is unchanged and every copy is marked. These facts prove the claimed decomposition properties.

Write \(E_j\) for the sum of the q-th powers of mark counts at nodes continuing into the next stage. Initially \(E_0=d^q\). If \(B_j\) denotes all the internal bags actually made at stage j, then
\[
                 \sum_{B\in B_j}|B|^q+E_j
                     \le \sum_{\text{current}}D^q .             \tag{5}
\]
For the first term of (4), nodes with \(m>s\) number at most \(M/s\), since private terminal occurrences are disjoint. Carried nodes need only the second term. The total l of the active nodes is at most n. Thus (5) is bounded by
\[
       C_q R^{q(1-\beta)} n^{q\beta}(M/s)^{1-q\beta}
                         + C_q R^{q\epsilon} E_{j-1}.
\]
The exponent \(1-q\beta\) is positive in both cases. Choose R so that for both q the mark multiplier is at most \(R^\sigma\) and at most \(R^{1-q\beta}/2\). Iterating and summing the geometric series gives (3). The proof pays inherited marks by their actual count, with no penalty depending on degree.

## 3. Which terminals to choose

Start with at most one original low site, marked. Let R now denote a minimum deletion to depth h, \(r=|R|\). Use \(M\) the number of unmarked sites in R. If \(M\le h\), the depth of X is at most \(2h+1\) by adjoining R as an ancestor chain, and the empty K works. Otherwise apply §2 with these terminals and \(k=h\). Every private leaf set has depth at most \(2h\), since deleting its at most h private R sites brings the depth down to h. We have \(M\le r=o(n h^{1-p})\) by [the depth recurrence](shared_depth_endpoint.md#2-the-recurrence). Consequently for \(q=1,2\),
\[
                   n^{q\beta}(M/h)^{1-q\beta}
                                =o(n h^{q-p}).
\]
The one-mark term in (3) is absorbed by the left side. This use of the earlier recurrence is the only place in this deduction needing the stronger little-o terminal theorem.

Let Y be the union of all internal bags and place an edge of K between each pair appearing together in some internal bag, ignoring repetitions. The two budgets in (1) follow. K has a tree decomposition by the internal bags alone, each of which is a clique of K. Connected occurrences restrict to connected occurrences, since deleting the leaves does not separate internal nodes. Every private leaf vertex is off Y, distinct private leaf sets have no edges between them, and all exterior sites of a given one lie together in its parent bag. These sites therefore form a clique of K.

## 4. Why distinct pairs suffice

For every \(U\subseteq Y\) we have
\[
                        \operatorname{td}(K[U])
                                    \le 1+7\sqrt{|E(K[U])|}.     \tag{6}
\]
Let \(e=|E(K[U])|\). If \(e=0\) the graph is edgeless. Otherwise assign one unit per edge to **one** witnessing bag of its clique decomposition, and remove a centroid bag. It has at most \(2\sqrt e\) sites by the clique condition. Every remaining component has at most \(e/2\) edges. Indeed all occurrences of its vertices are in one branch of the bag tree, forcing each assigned edge there. Use the centroid sites as a chain above the remaining forests. Applying the argument recursively after restricting the bags gives (6), since \(2/(1-1/\sqrt2)<7\). Each edge was counted once regardless of the number of bags containing it.

For a subgraph F begin with the forest from (6) for \(U=Y\cap V(F)\). Each private leaf portion of F has depth at most \(2h\). Its surviving exterior contacts are a subset of one clique, so lie on one ancestor chain. Put its forest below the deepest such contact or take separate roots if there is no contact. All actual F edges now have comparable ends. This proves (1) and hence (2).

## 5. A single price assignment for arbitrary different depths

For \(2\le q<p\) the main proof of §2 works also at exponent q itself, choosing \(\epsilon q<\sigma<1-q\beta\). It uses convexity with a fixed real exponent and \(q\beta<1\). Take every unmarked vertex as a terminal and \(k=1\), so each private leaf has at most one site. The resulting **one** decomposition has \(\sum_{\rm internal}|B|^q=O_q(n)\) at the one-mark host. Only the ordinary terminal input is needed.

For each pair of co-occurring vertices in the internal bags set
\[
            c_{xy}=\max_{B\supseteq\{x,y\}}\ |B|^{q-2}
\]
over internal bags, using zero for an empty set. The total price is \(O_q(n)\). For any restriction of the internal clique graph to U use the centroid argument of §4 with edge weights \(c_{xy}\). In a bag with k remaining vertices, \(k\ge2\), the summed prices are at least \(\binom{k}{2}k^{q-2}\ge k^q/4\). Thus at total remaining price A, deleting a centroid bag costs at most \((4A)^{1/q}\) sites when \(A\ge1\), and every surviving component has total price at most \(A/2\). The memberships being restricted can only reduce bag sizes, so the same original prices work throughout the descent. The geometric sum is at most \((4A)^{1/q}/(1-2^{-1/q})\), plus one for isolated vertices. Attaching the private leaves as in §4 costs at most one further level.

Consequently, for arbitrary subgraphs \(F_i\) with weights \(s_i\ge0\) of pair congestion at most one and **no common threshold**,
\[
                     \sum_i s_i\,(\operatorname{td}(F_i)-2)_+^q
                                  \ll_q n .                     \tag{7}
\]
This avoids a logarithmic conversion from treewidth and incurs no factor for the number of different depths. It does not give the strong moment at the endpoint \(q=p\).

The same argument transmits simultaneously to every physical minor model without charging an edge of a contracted graph as a physical step. Any opposite lower certificate still has to be proved. Neither (1) nor (2) gives one by itself.

[The finite controls](shared_sparse_torso_check.py) and [receipt](shared_sparse_torso_check.txt) check 600 arbitrary restrictions of tree-intersection graphs after removing virtual edges and adding real private pieces. They assign 27,206 edge weights, including 20,171 cases with a choice of owner, and verify 7,200 private attachments. The terminal and asymptotic estimates remain written arguments.
