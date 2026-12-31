# Arbitrary boundary, arbitrary degree, three steps

31 December 2026 UTC. A finite quantitative transfer of [the triangle argument](triangle_radius_three.md). This removes the degree condition on the simultaneous boundary estimate. The recursive constants here are enormous. [The previous estimate](served_radius_three.md#4-a-finite-bound-around-many-high-sites) gives much smaller ones when its degree hypothesis holds.

## 1. Statement

Take a finite simple dyadic-free graph G of order n with d vertices of degree below three. For **any** vertex set Y, write f for the number of sites farther than three steps from Y, including vertices unreachable from Y. Then
\[
                               n\le C_A(d+f+|Y|).                   \tag{1}
\]
Here A is an upper bound on the ratio of edges to vertices in G and in all the simple equal-price projections in §4. It suffices to take any absolute A supplied by the [hereditary linear edge bound](hub_links.md#packing-paths-of-a-given-number-of-links). At either true minimum order one can take \(A=2\) after minimizing edges second. In fact the projections, whenever nonempty, omit at least one vertex of G and hence are 2-degenerate, and the original graph at that order has every proper subgraph of smaller order 2-degenerate. If the order itself is minimal among full graphs or among one-defect graphs, the upper bound \(2n\) also follows by removing one vertex of degree at most three first. Such a vertex exists at the edge minimum.

The proof gives C by finite recursion using A as sole input. It makes no comparison on a fresh graph of order close to n.

## 2. The marked test is local

Let F have no square or octagon, and let no simple path of length \(2,6,14\) join different marks. For any site v it is impossible that **all** sites within fifty steps of v satisfy the following requirements:

* a mark has degree at least two,
* an unmarked site has degree at least three and is within two steps of a mark.

For precision here is a locality ledger for [the marked proof](triangle_radius_three.md). Use S for served full sites as there and U for all remaining unmarked sites. In the interior of the clean ball every U site has an S neighbor. The restrictions on paths between S sites hold everywhere, independently of missing degrees.

**Finding U.** If v is a mark it has an unmarked neighbor since no site sees two marks. Unless U is found, start at a site of S within one step. Its whole S component is within five steps of v by [the short-chain restriction](served_radius_two.md#2-short-chains-among-the-served-sites). If that component has a site of S degree at most one, it has a U neighbor. Otherwise it is a pure triangle. Choose a corner whose mark has no further marked neighbor, as in [the triangle count](served_radius_two.md#3-paying-for-leaves-and-triangles). That mark has another unmarked neighbor, necessarily in U or having S degree at most one. In the latter case another step reaches U. Thus we may start at u in U within eight steps of v.

**Local structure of U.** At each U site within thirty steps of v the alternatives of §§1–2 of the triangle argument hold. Rich sites with a U neighbor form isolated rich edges, by inspecting at most two further U steps. From a single site all neighboring U sites are single, as follows from that rich-site test and the degree requirement. Every single site inspected has at least two U neighbors. Grow a simple path until it cannot be extended or has length six, starting at the given single site. Six steps are impossible. At a stopped endpoint an edge to an earlier vertex other than the predecessor gives a cycle, which can only be a triangle. If the start were not on it, a path of two edges out of the triangle would already be available or one further edge at the start would supply it. A second contact of that outside site on the triangle would give a square. The two-step extension is excluded in §2 there. A triangle through the start likewise has no outside neighbor by the same inspection. All these steps, including the marked neighbors used in the tests, occur within forty-five steps of v.

**Finding and testing one triangle.** If u is single, its triangle is available. Otherwise §3 of the triangle proof supplies an X neighbor. For this step one inspects S neighbors of rich sites, the possible rich partner in U, and U neighbors of isolated S contacts. The two-shared-neighbor exclusion uses at most two further rich sites and their S neighbors. The resulting U triangle is reached by two steps from u, so every one of its S contacts lies within twelve steps of v. In §§4–6 there, each chosen rich site is one step from such a contact. Every additional triangle used has an S contact one step from a chosen rich site. All other choices use at most the further rich partner, two successive S neighbors, and their marks. The tests for the presence or absence of an X contact use the singleton triangles at U neighbors of these S sites. All invocations of the preceding local structure of U are therefore at sites within thirty steps of v, as required. This gives the same contradiction.

## 3. Choosing a degree cutoff before a small set is known

Here is a general finite observation. Suppose \(|E(G)|\le A n\), let \(K\ge1\), \(0<\epsilon\le1\), let \(a\ge1\) be an integer and let r be a nonnegative integer. There are explicit \(B_r(a,\epsilon)\ge a\) and \(\delta_r(a,\epsilon)>0\), also depending on A,K, such that for any initial set V of size at most \(\delta_r n\), some integer \(a\le D\le B_r\) works as follows. Put
\[
                   W=V\cup\{v:\deg_G(v)>D\},\qquad H=G-W .
\]
Then \(|W|\le\epsilon n\), and **every** \(Z\subseteq H\) of size at most \(K|W|\) has closed r-neighborhood in H of order at most \(\epsilon n\).

At zero use \(B_0=\max(a,\lceil4AK/\epsilon\rceil)\) as D and \(\delta_0=\epsilon/(2K)\). This gives \(K|W|\le\epsilon n\). For the step from r to \(r+1\), take \(m=\lceil4A/\epsilon\rceil\) consecutive bands. Start with \(a_0=a\) and for \(j=0,\ldots,m-1\) put
\[
       \epsilon_j=\frac{\epsilon}{2(a_j+1)},\qquad
       a_{j+1}=\max(a_j+1,B_r(a_j,\epsilon_j)).
\]
Use \(B_{r+1}=a_m\) and
\(\delta_{r+1}=\min_{0\le j<m}\delta_r(a_j,\epsilon_j)\).

Some degree band \((a_j,a_{j+1}]\) has total degree at most \(\epsilon n/2\) by disjointness of the bands. Use the preceding induction with its \(a_j,\epsilon_j\), retaining exactly the same W and H. For any allowed Z its closed r-neighborhood in H has order at most \(\epsilon_j n\). On enlarging once, the old sites and the neighbors through old sites of G-degree at most \(a_j\) use at most \((a_j+1)\epsilon_j n\) positions. All remaining old sites have G-degrees in the selected band since \(D\le a_{j+1}\), so their neighbors together cost at most \(\epsilon n/2\). This proves the finite observation. The cutoff and the band were both chosen independently of Z.

## 4. Physical application

Use \(K=26A\), \(a=1\), \(\epsilon=1/4\), \(r=53\) in §3, taking \(A\ge1\). For V take the union of Y, all low sites of G and all f far sites. We may assume n positive. If \(|V|\le\delta_{53}n\), obtain W,H as above.

For each price \(2,4,8,16\), take a maximal family of paths of that length joining distinct W sites whose open interiors are disjoint and off all of W. Each projection at one fixed price is simple by doubling, and its cycles lift simply by actual private paths. A projected dyadic would lift to a physical dyadic. Thus we have at most \(A|W|\) paths per price. The union Z of their open interiors, allowing overlaps between prices, has size at most
\[
                            (1+3+7+15)A|W|=K|W|.
\]
Mark the sites of \(F=H-Z\) seeing W in G. Each site of F sees at most one member of W by the price-two test. No path of length \(2,6,14\) in F can join two different marks. Its two closing edges to W either make a physical dyadic or extend one of the maximal families, preserving disjointness at that price.

There exists v in H outside the closed radius-53 neighborhood of Z in H, since this neighborhood and W have order at most \(n/4\) each. At every site within fifty F steps of v, all original edges are available except possibly the single edge to W at a mark. Thus both degree requirements of §2 hold. Every such site originally had a path of length at most three to Y. Stop at the first W hit. The part before that hit lies in H within at most 52 steps of v, hence misses Z and supplies a mark at distance at most two in F. Now §2 gives a contradiction. This proves (1), for example with
\[
                  C_A=1/\delta_{53}(1,1/4)
\]
at the indicated A and K. No neighborhood was bounded by counting the neighbors of one arbitrary high site.
