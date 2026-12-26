# A moving price threshold in a hanging component

Work in the physical setting of [adjustable sources](adjustable_sources.md), including its order test, host, maximum packing A of order m, and \(h=o(m)\). Let C be a set of \(o(m)\) vertices containing the sites of X missing a host incidence. Assume \(m\to\infty\). Use the following disjoint family.

* From distinct sources \(a_i\in A-C\) go to joints \(x_i\) by simple paths of lengths \(\ell_i\), possibly zero, in \(X-C\) meeting A just at the source.
* At each joint take a nonempty connected \(V_i\) off A and C, adjacent to the joint, whose only neighbors outside it are the joint and sites in C. Approaches and bodies are disjoint including their joints, with an approach stopping outside its body. For instance take components hanging from the return core and disjoint approaches in that core.
* Write \(M_i\) for the largest price from \(x_i\) to C going first into \(V_i\) and continuing inside it to a final edge to C. This is a **simple** first-hit route. Suppose \(\min M_i\to\infty\) and \(M_i>(1+\ell_i)^{4/3}\).

**Claim.** At most \(o(m)\) of the sources can have disjoint bounded changes in their vicinity. Precisely, for any fixed K the maximum subfamily with a K-near change as in [the bounded-change corollary](adjustable_sources.md#from-bounded-changes-to-the-required-interpolation) at each source and disjoint change supports has size \(o(m)\). In particular we may start at the joint itself if it lies on A. No fold, label multiplicity, comparable sizes of child pieces or all-pairs menu is assumed. This deduction uses the [source reserves and extended third-arm count](source_reserves.md), including its prior inputs.

Suppose there are \(\Omega(m)\) records with such changes. First keep a positive fraction with the two reserves, preserving also a system of equally many original nearby changes. We only require the latter if we use the bounded-change corollary. Choose \(w\to\infty\) so slowly that \(\min M_i>w^{4/3}\) and \(|C|\log(2w)=o(m)\).

## Descent

Root the tree of blocks and vertices of \(X[V_i\cup\{x_i\}]\) at the joint, with bridges also blocks. Keep a shortest route from its source through the original approach and the ancestral blocks to the entrance u of each block B. Here only the routes **in** the successive blocks are shortest. Let l be the resulting cost. If u is the joint this is \(\ell_i\). For a child at \(v\ne u\) the cost becomes \(l+\operatorname{dist}_B(u,v)\). The branch U of B excludes u but includes all other sites below the block. It is connected and every exit goes to u or C. At least two distinct C sites occur by three-connectivity. Ignore C edges at u. Define \(M(B)\) as the maximum u-to-C price with all internal sites in U, at least one such site. Choose a deepest B with
\[
                          M(B)>\max(w,1+l)^{4/3}.             \tag{1}
\]
This is possible since deleting the joint leaves \(V_i\) connected, so the initial block qualifies.

Individually fold every C edge of U onto one new vertex. If two go from the same interior site, record an actual opening of price two. Otherwise this is a simple graph. Every U site has its full degree. If the fold has a dyadic it opens between **two different** sites of C, possibly through u. No opening is taken in a different record's support. Split into the two cases below.

## When the whole selected fold is dyadic-free

The new vertex has degree two and u has degree one or two. Indeed if either had higher degree we get a forbidden one-defect graph after pruning a possible leaf u. This has smaller order than N by the unused packing sites. The two label edges go to different U sites and to distinct actual labels. Thus these bodies are weak pieces. With entry degree one, its inward site is different from both label sockets for large bodies. Otherwise the rest of U would be behind at most this site and the remaining label. With two entries the spare is u itself. Trimming as in [the physical three-contact proof](geodesic_weak.md#physical-facts-for-a-weak-piece) gives the two-connected W with the stated three degrees and complete stars elsewhere.

The larger source maximum is \(l+M(B)\), and the full access to the spare is at most \(l+1\). Thus it is at most \(D_i^{4/5}\) for growing dyadic floor \(D_i\) by (1). Both individual label-arm maxima grow uniformly. Indeed the maximum inner path grows. The circumference in W grows by the [elementary vine](vine_triples.md), and two disjoint links to a longest cycle give a passage of at least half its length for each pair. If any label is off A, use its arm with the off-path bound, via the reserves or the W unit, costing \(o(m)\) records. All remaining labels are on A and avoid the sources. The bounded-change corollary now gives \(o(m)\) records, as required. A fixed ordinary F for the price comparison exists in this case by taking one of the successful trimmed folds whenever this case has positive density in a contrary sequence.

## When the fold fails

Each opening has dyadic price \(P_0\), allowing two. For each fixed price these paths cost \(O(|C|)\) by the physical projection, since the interiors are disjoint and off C. In particular discard **all** \(P_0\le 100w^2\) at a cost \(o(m)\). For the rest write
\[
              c=\max(1,\text{circumference of B}),\qquad
              T=1+l+c .
\]
Every contact at a C site y of the opening is reached from some \(v_y\in B-\{u\}\) by a direct edge or by a path through one child branch and the contact edge. In the latter case **every** such passage has length at most \(\max(w,T)^{4/3}\) by deepest choice. Here \(\operatorname{dist}_B(u,v_y)\le c\) even for a bridge. The same holds for the other contact z. The two sites \(v_y,v_z\) may coincide, and the opening need not meet B at all.

We need to bound the price of an opening entirely down one child. If its internal path avoids B, take a first approach to it from the child entrance, inside the child until that hit. The two portions toward the labels bound its length by twice that child's maximum. Otherwise the opening has at most one contiguous passage inside B because any component off a block has only one attachment. Each end portion is bounded as above. A simple path inside B has length at most \(c^2\) by the vine construction, also true for bridges. Hence
\[
                       P_0\le c^2+2\max(w,T)^{4/3}.          \tag{2}
\]
The discard gives \(T>w\) and \(T\gtrsim\sqrt{P_0}\).

From the source to y use the fixed route to u and a longest simple \(u,v_y\) path in B, followed by the indicated contact route. For a nonbridge block this middle part costs at least \(c/2\), by disjoint approaches to a longest cycle. For a bridge use its edge. Thus the attained price b is at least \(T/2\), counting also the last edge. The same lower bound holds for an alternative to z. All these routes miss A internally. If one label is off A, the off-path count using the two reserves gives \(o(m)\) records. For both on A, either orientation gives a main price b and formal source-to-other-label separation at least \(T/2\), since the alternative to the other label is a physical ear.

From z approach the main source-to-y arm through its indicated branch to \(v_z\) and then along an arc to \(v_y\) in B avoiding u. Use a common cycle of the two sites if different, or no arc when they coincide (including B a bridge). Stop at the first hit of the main arm, which can already occur inside the branch. The hit is distinct from the source, the two labels and u. Appending each side separately gives physical passages source-to-z and y-to-z, internally off A. They have summed length at least b and each costs at most
\[
                         b+T^{4/3}+c=O(b^{4/3}).
\]
This calculation uses the cheap route to the main arm, **not** the possibly much longer opening itself.

Apply the [extended joint count](source_reserves.md#the-third-arm-may-cost-od32) at these opening prices, with the reserves paying for the translated main menu. The hypotheses include \(\Omega(\sqrt{P_0})\) for the main price and the formal separation to the other label, and the attained third prices are within its \(O(b^{3/2})\) allowance. The openings used in the price projection are the original physical ones. The count is \(o(m)\), the final contradiction.

This is a written implication. It does not exclude a dense linkage for which \(M_i\le(1+\ell_i)^{4/3}\), or one whose source neighborhoods have no disjoint bounded changes. Those cases require additional information about the return core.
