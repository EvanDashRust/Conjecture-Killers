# The deficit must dominate the expansion rate in two-connected regions

1 January 2027 UTC. This strengthens the constant-factor [relative expansion obstruction](../astra63/relative_expander_damage.md) in the 2-connected case under the stated order license. The main input on routing is the [stable modulus theorem](../astra63/stable_expander.md) with [prescribed real returns](../astra63/prescribed_anchors.md). We use the [four prescribed starts](two_links.md#4-four-prescribed-starts-and-a-sharp-pair-count) to handle arbitrary concentration at deleted vertices. The large-modulus estimate uses [damaged congruence service](../astra63/damaged_gcd_service.md). These are written results with their own dependencies.

## 1. Statement

Use simple finite graphs G of order \(n\le2N-1\) where N is the [least one-defect order](../astra63/terminal_comparison.md#exact-reduction), possibly infinite. Assume G is 2-connected and dyadic-free. Let d count its degree-two sites, exactly its positive deficit relative to three. Suppose G has vertex expansion at least \(\alpha\) up to half its order, with
\[
  0<\alpha\le1,\qquad \alpha\ge R^{-2},\qquad
  \lceil\log_2(2n)\rceil\le R,\qquad R^{1000}\le n
\]
for an integer R. There is no maximum-degree assumption. Along any sequence of these data with \(n\to\infty,\ d=o(n)\),
\[
            \boxed{\quad H\longrightarrow\infty,\qquad
                      d\ge cH\alpha n,\qquad
                      d/(\alpha n)\longrightarrow\infty .\quad}       \tag{1}
\]
Here H is the integer of the stable theorem on G at R, and c is an absolute positive constant. One can use every stable output satisfying the stated conclusions of that theorem and its central skeleton construction. In particular for every fixed C the growing regime \(d\le C\alpha n\) **and** \(d=o(n)\) is excluded.

There is also a localization of the charge when H is large. The central links with at least \(c_0 H\) original bivalents in their own open interiors have a matching of size at least \(c_1\alpha n\), for absolute positive \(c_0,c_1\). The original bivalents counted for these links are distinct. This part works above a sufficiently large absolute H without the hypothesis \(d=o(n)\).

The comparison \(2N-1\) is used for the actual physical graph, not for a folded graph of that order. The small comparisons below N and the intermediate batches below N are specified below. As usual a denial by unbounded orders does not exclude a first finite example.

## 2. Actual exits have a missing phase

Write E for the stable induced graph, \(Q=V(G)-V(E)\), \(q=|Q|\le R^{325}\), T for its simple 3-connected skeleton, A for the anchor set, and
\[
                             B=20R^2+4 .
\]
Recall the [central geometry](../astra63/stable_expander.md#the-physical-graph-and-its-skeleton). Off A there are separate slot interiors, including the groups hanging at internal sites, of order at most B per T link. Other parts are attached at one anchor only, of total order at most B per anchor. Each component of \(E-A\) has one or two outside neighbors in E, all anchors. In the two-neighbor case they are the endpoints of one T link. The only other exterior labels in G are in Q. We have \(|A|>R^{490}\). Every physical anchor path in E has length congruent to \(\phi(x)+\phi(y)\bmod H\) for its ends x,y, with \(2\phi=0\). Here \(H\le40R^2\) has an odd factor above one by the [cycle spectrum](../astra63/outside_residues.md#fixed-returns-and-the-cycle-spectrum). In particular all through prices on all links are divisible by
\[
                             g=H/\gcd(H,2)\ge3 .                   \tag{2}
\]
There are no bare links. The available return interval is \([R^{40},n/R^{14}]\), with the one-further-deletion endpoint test.

Fix a dyadic \(P\in[3R^{40},6R^{40}]\). For each \(v\in Q\) list the distinct anchors x admitting a simple path from x to v with nonempty interior in one component W of \(E-A\) such that its cost c satisfies
\[
                         \phi(x)+c=P/2\bmod H .                    \tag{3}
\]
There are at most **six** such anchors per v. To see this, choose one witness at each. Each link can account for at most two of these starts. An attachment at a single anchor disables no link. From seven starts one can therefore keep four with different supporting links whenever links are used, and distinct open parts. If two of the four include a one-anchor attachment, delete the indicated open parts. At most one T edge is lost so both distinct anchors pass the return test together. Indeed even after another vertex or edge loss the surviving anchors are connected, and they cannot fit off the giant by expansion. Otherwise use [four prescribed starts](two_links.md#4-four-prescribed-starts-and-a-sharp-pair-count). At least one pair passes the test after omitting both open parts.

For this pair take the two recorded paths, joined at v. Their interiors are private and their starts are distinct. The remaining length \(P-c_1-c_2\) is in the stable interval, since each cost is at most \(B+1\). Its residue is exactly the one prescribed between the two starts by (3). The stable return excludes the two open parts, so we obtain a single actual P-cycle. This contradiction proves the count.

Call the at most \(6q\) anchors listed over all v exceptional. Discard for counting all components W whose neighbors in E are all exceptional. Their combined size is at most
\[
                      B\left(6q+\binom{6q}{2}\right)=o(n),           \tag{4}
\]
using simplicity of T and the aggregate one-anchor bound. This is why a very high degree at a single exceptional site does not invalidate the argument.

For any remaining W, choose a nonexceptional incident anchor x. **Every site of W is on a simple path from x to another anchor or to Q, with interior in W.** Indeed G is 2-connected, so W has a neighbor other than x. Keep W and x, replace all its other exterior contacts by a temporary terminal y, suppress duplicate incidences to y, and add xy. The resulting graph is 2-connected. Deleting either terminal leaves W connected to the other, and every component after deleting a site of W has a contact to x or y by 2-connectivity of G. The two-fan lemma now gives an x,y path through the specified site. Its last edge at y lifts to one actual contact. This procedure does not measure a length on the added edge.

For the fixed outside endpoint of that physical path at least one length residue is impossible among paths with this interior restriction. At an anchor this follows from the stable price rule. At a Q endpoint it is (3). In particular if a full two-contact piece lies in W, a path through one of its sites must traverse that piece between its two different contacts. Its ends are outside the piece and it cannot return through its entering contact. Every substitution on that piece preserves the same endpoints and the requirement on the open interior. This remains true when either or both contacts are endpoints of the path.

## 3. Simultaneous protection against bad folds

For each power of two p between 2 and \(8B\), take a maximal family of G paths of length p with distinct ends in Q and pairwise disjoint open interiors in E. Use just one price at a time. There are at most \(2q\) paths in the family. A repeated label pair gives a dyadic by doubling. The simple projection is dyadic-free by lifting, and its order \(q<N\) for large n implies 2-degeneracy. Mark all these open interiors for all the prices, a set F of order \(O(Bq)\). Thus no power path in this range between distinct Q sites has interior contained in \(E-F\).

A slot avoiding F, including its two poles, can have all its Q incidences from interior sites identified to one new vertex z. Keep no edges within Q and no incidences from the poles to Q in the comparison. A duplicate gives an excluded price-two path, and a dyadic using z opens to an excluded path or an actual old dyadic. Thus the folded graph is simple and dyadic-free, of order at most \(B+1<N\). Across several slots this argument will be used only for actual collision paths of the protected lengths. We do not assume the entire graph can be folded safely.

## 4. The stable modulus cannot stay bounded

Suppose along a subsequence \(H\le h\) for a fixed h. We first show \(|A|=o(n)\). This step also permits applying the strictly smaller order tests when \(N\le n\le2N-1\).

Take a matching of T links. At most \(d+|F|\) of these hit an original bivalent in the open part or meet F in their closed support. On every other matching link use the [bounded spoke theorem](../astra63/bounded_spoke.md). Its bare through graph has all prices congruent modulo H and divisible by g. The attached parts of the link meet the through graph at their own single internal joints. In the fold of §3 every site off the poles and z is full, and the required one-defect comparisons through the open order plus three hold since \(B+3<N\). We obtain an actual through passage, an internal position i, and a power price a from i to an actual Q label, disjoint from the passage after i, with \(2^{v_2(H)}\mid2a\). The passage and spoke avoid every other anchor.

There are at most \(qH^2\) different records of the form
\[
                        (v,\ \phi(x)+i\bmod H,\ a\bmod H)
\]
using an arbitrary orientation with first end x. Two matching links with one record give the opposite approaches of [two links §2](two_links.md#2-application-to-real-central-links). The corrected double \(2a\bmod H\) is recurrent among dyadics. The two-part divides it and doubling is periodic on powers modulo the odd part. Since H is bounded, choose a dyadic of that residue in \([2R^{40},n/(2R^{14})]\) for large n. Both short approach costs and both spoke costs are \(O(B)\), so the residual price is in the stable range. This gives a genuine dyadic, impossible.

A small matching alone need not bound the order at high degree. Put the ends of a maximal matching together with Q into X. Thus
\[
                      |X|\le q+2(d+|F|+qh^2)=o(n).
\]
Every component of \(G-X\) contains at most one surviving anchor by the central geometry and maximality. For any fixed L at most \(n/L\) of the components have size above L. Of those of at most L sites, at most d contain an original bivalent. Each other such component has all its G incidences to itself or X. Fold its X ends to a single new vertex. A duplicate supplies price two. A simple dyadic-free fold would violate the small one-defect comparison, pruning the new vertex if a leaf. A component with no outside contacts is equally impossible. Thus it gives a power path of price at most \(L+1\) between two different X labels. The interiors are private across components. Projection as in §3, now on \(|X|<N\), costs \(O_L(|X|)\) components. Therefore
\[
                        |A|\le |X|+n/L+d+O_L(|X|)=o(n)
\]
by taking the upper limit before letting L grow.

Use the remaining components W from §2 in at most four batches, each of total order at most \(n/3\). Greedy packing works since \(B=o(n)\). In each batch restore all vertices of \(A\cup Q\) and take the induced graph. This has order at most \(n/3+o(n)<N\). Mark all restored vertices and the original low sites. Every other star is intact. A connected two-contact piece off the marks is contained in one W, and has exactly those two exterior sites in G as well. By §2 its actual terminal lengths cannot cover all residues modulo H. By [leaf choices §2](leaf_choices.md#2-marks-and-arbitrary-damage), or equivalently the [fixed-price test](../astra63/terminal_scale_matching.md#2-a-local-order-bound) with [ordinary residues](../astra63/cheap_terminal_marker.md#7-fixed-moduli), its batch has order
\[
                            O_h(1+|A|+q+d)=o(n).
\]
This contradicts the total \(n-o(n)\) sites of the surviving W. Thus \(H\to\infty\).

When \(n\le N\) one can omit this preliminary anchor count altogether. Mark Q, the original low sites, the exceptional anchors and all sites in (4). Apply the [fixed-price matching theorem](../astra63/terminal_scale_matching.md#1-fixed-price-matching-theorem) at the same cutoff, giving a bounded full two-contact support off the marks. Its open interior cannot contain an anchor, since such an anchor has three internally disjoint T paths lifting to three physical paths in E to any other anchor outside that bounded support. Thus its interior is in a surviving W, again contradicting §2. This shorter argument uses no fold.

## 5. A path pays for a large modulus

The rest of the argument applies at all sufficiently large H without the assumption \(d=o(n)\). In T put into Z each anchor in F and both poles of every link whose open part meets F. Thus \(|Z|\le2|F|=O(Bq)\). On each link e of \(T-Z\) write \(d_e\) for the number of original degree-two sites in its open interior including all its internal hanging groups. The charges are disjoint. We prove for **every** simple path of r links in \(T-Z\)
\[
                      Hr\le C_0\left(B+\sum_P d_e\right).          \tag{5}
\]

Use the individual fold of §3 on each visited link. At each through bivalent internal to a link, unless it already has a direct edge to the merged vertex, seek one hanging component full in G and seeing Q. A full hanging component must see Q, or retaining it and its joint contradicts the one-defect comparison after possible leaf pruning. If no decoration can be supplied, charge either the site itself if originally low or an original low site in a hanging part there. These charges are private. Keeping the through graph and one decoration at every supplied bivalent gives the exact hypotheses of [damaged congruence service, assertion 1](../astra63/damaged_gcd_service.md#setting), since all through lengths agree modulo H. The graph of this comparison has order at most \(B+1<N\).

Choose the resulting passage in each visited link. Write p for the total physical length. They concatenate on one simple path with \(p\ge gr\) by (2). There are m internal positions with offers of powers of two \(a_i\in[1,B]\) to actual Q labels, where
\[
               m\ge p-110p/H-C_2\big(r+\sum_P d_e\big).
\]
The r term allows all junctions and the constant losses in the cited result. Each offer meets the chosen path only at its own base. Different offers are private off Q apart from a matching of possible conflicts, each within a single link. In particular joint disjointness across successive links does not require disjointness of their designated poles as those poles are avoided by the offers.

Use the two-image count of [long folded paths](../astra63/long_folded_path.md#counting-the-physical-collisions). Choose a power \(4B<D\le8B\). Write
\[
                              i+a_i,\quad i-a_i+D
\]
at each served position in edge coordinates along the full path. An equality in either list at distinct sites gives \(a_i+a_j+|i-j|\) equal to twice the larger power. A cross equality gives that sum equal to D, with the positions separated by at least \(D-2B>B\). These sums are powers of at least four. For a nonconflicting pair the intervening section and two offers make a physical cycle at one label or a power path between distinct labels. The first is forbidden in G. The second contradicts §3 since all its interior sites lie in \(E-F\). A conflicting pair cannot have a cross equality by the separation bound, and it can account for at most one same-list equality. No other coincidence is possible. Thus
\[
                          3m/2\le p+8B+1 .
\]
For \(H\ge2000\) this gives \(p\le C_3(B+r+\sum_P d_e)\). For H above a further absolute constant absorb the r term using \(p\ge Hr/2\), proving (5). This proof compares only bounded individual folds and short actual collision paths, irrespective of the physical length of the whole path.

## 6. A matching charged to the original graph

Take \(c_0=1/(2C_0)\). In \(T-Z\) call a link expensive here when \(d_e\ge c_0H\). Take a maximal matching of expensive links and let Y be its endpoint set. By (5) every simple path in \(T-(Z\cup Y)\) has at most \(2C_0 B/H\) steps. We claim
\[
                               |Y|\ge\alpha n/8
\]
for large n. A direct depth-first search on the **physical** graph could count too many sites on a single long substitution. Use this construction instead.

Form a depth-first forest of \(T-(Z\cup Y)\). Its root-to-leaf paths have at most \(1+2C_0 B/H\) sites. In \(G-(Q\cup Z\cup Y)\) put every link interior including its hanging groups on a separate new chain below its deepest surviving endpoint. With two surviving endpoints these are ancestor-related by the depth-first property. With neither surviving use a separate tree. Do the same for the aggregate groups at each anchor. No two extra chains have mutual edges. Every physical edge of the remaining graph now joins comparable sites in this forest. Its height is \(O(B)\), since a root-to-leaf path can use at most one appended chain.

A forest of this height has a vertex set of at most its height whose deletion leaves only components of size at most \(n/2\) in the graph it represents. While a subtree has more than \(n/2\) sites delete its root and continue in the unique such child if one exists. Incomparable subtrees have no mutual edges. Thus G has a balanced separator of size at most
\[
                         |Y|+|Q|+|Z|+O(B)=|Y|+o(\alpha n).
\]
Every such separator costs at least \(\alpha n/4\). Unless the separator itself already has \(n/4\) vertices, a remaining component has size between a quarter and a half, or some union first crossing a quarter has this property. Apply expansion. This proves the claim.

Hence at least \(\alpha n/16\) disjoint T edges each charge at least \(c_0H\) distinct original bivalents. Summing proves (1). There is also a separator after taking out at most \(2d/(c_0H)\) such anchor sites and \(O(B(q+1))\) other sites. Neither the count nor (5) assumes that the graph after pruning still has its old vertex connectivity.

## 7. Scope

For instance the hypotheses hold for inverse-polylogarithmic expansion or for \(\alpha\ge n^{-1/501}\) at large order. In the latter case take \(R=\lfloor n^{1/1000}\rfloor\). For the true cubic or one-defect minimum the order comparison is immediate, as it is for a two-connected induced region of an ordinary minimum by the [order transfer](transfer.md). There is no restriction on the ambient edge cut or on degrees above three.

In particular (1) restricts the concentrated case in [Pass 743](https://github.com/EvanDashRust/Conjecture-Killers/blob/23e2fb4634a41d56525c4abc58d3be07bde18943/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-743.md). A growing low-deficit region of that kind must simultaneously have a growing return modulus, and many disjoint links each paying many losses, even if a small number of omitted vertices takes arbitrarily many incidences. We have not excluded \(d\) between a divergent multiple of \(\alpha n\) and \(o(n)\). For the tunable logarithmic profile the available deficit can still exceed \(\alpha n\) by order \(\log n\). A separate localization test addresses inclusion-minimal sets. No assertion here bounds the first counterexample order.
