# Circumference after deleting any vertex set

2 January 2027 UTC. **Conditional global theorem.** This uses [ApexSections](ApexSections.md) and its named uniform and local inputs. The simultaneous disjointness estimate in §2 is elementary. In particular the argument needs no bound on maximum degree, no connectedness of the deleted set and no preservation of short distances after deletion.

## 1. Statement

Let G be finite simple dyadic-free of order \(n\le2N\), z sites below degree three. Let \(Y\subseteq V(G)\) be any h vertices. Define
\[
                         c(F)=\max(3,\operatorname{circ}F),
\]
using zero circumference for graphs with no cycle. For every fixed \(\epsilon>0\) there is a uniform \(C_\epsilon\) on the stated inputs such that
\[
           \boxed{\qquad
             c(G)\le C_\epsilon n^\epsilon(1+z+h)c(G-Y).
                      \qquad}                                 \tag{1}
\]
In fact the cost for the deleted sites can be separated from the cost for original lows in the proof. No count of vertices which **become** bivalent after the deletion enters the result. In a true ordinary or one-defect minimum, an arbitrary set of subpower size therefore cannot lower a polynomial circumference by a fixed power of the order.

A version for a prescribed disjoint family is useful. In \(F=G-Y\), designate the ends of k vertex-disjoint nontrivial paths with that prescribed pairing, and maximize the sum m of their lengths over such linkages. For each fixed \(\epsilon>0\), whenever
\[
                        m\ge n^\epsilon(1+k+h+z)c(F)            \tag{2}
\]
at sufficiently large n, the possible **total** lengths contain one integer interval of signed excess at least \(a m\) for some absolute \(a>0\) on the same inputs. If extra isolated prescribed sites are to be avoided, count each as a singleton path in k. Only the free edges of the k paths are priced. One must still prove a true cycle use of the simultaneous total before inferring a dyadic. The original cycle in (1) will supply exactly that.

## 2. Disjoint support for all visits at only linear cost

Fix vertex-disjoint paths \(P_1,\ldots,P_k\) in any finite simple graph F of circumference at most c, including singletons. Suppose on each nonsingleton path we have a list of vertex-disjoint connected subgraphs called sections. Each meets its own path. The positions on the path belonging to different sections have separation greater than c. There are at most **\(2k\) sections in total** to discard so that the remaining sections are mutually disjoint over the different lists and miss all other paths entirely.

Indeed for \(P_i\) take the components of \(F-V(P_i)\) containing at least one other \(P_j\). The contacts on \(P_i\) of any such component have coordinate span at most c. For two different contacts use a path through the component and the path interval between the contacts to form a simple cycle. Hence each such component meets at most one section of list i. A section meeting that component reaches a contact of it on \(P_i\) by its own connectivity, taking the first hit of \(P_i\).

Count these components summed over i. Contract the disjoint \(P_i\) to named vertices. This preserves the component count with names after deleting any one name. In each connected component take a tree spanning the names, pruning away all unnamed leaves. After the deletion of a name, each group of remaining names separated from the others in the contracted graph needs a different incident tree edge there. Sum the degrees of the named sites. With b names in one tree this is at most \(2(b-1)\), since all other sites have degree at least two. This gives the stated linear charge.

Discard each section meeting any of the counted components for its own list. The survivors miss all other paths. Also if a survivor for j met a survivor for i, the connected j section, disjoint from \(P_i\) and meeting \(P_j\), would lie in just such a counted component for i. This proves the assertion. No new edge obtained by contraction is used in a cycle test.

## 3. Many real sections of one common scale

Work along a sequence satisfying (2). Take \(0<\epsilon<1/4\), reducing it first if needed. Write \(c=c(F)\) and \(B=\lceil c n^{\epsilon/3}\rceil\). In each path from the maximizing family use [Mabel path_sections §§1–2](https://github.com/EvanDashRust/Conjecture-Killers/blob/183f2213e1f34dd7067d42e2abe523aa5914585d/Research/Erdos64/work/mabel_ii/expansion/path_sections.md) with step B, leaving \(20c\) between the nominal end and next start as in ApexSections §2. Use the entire connected component of F containing that path in the section construction. The monotone edge partition, first and last contact margins and the lower bound on its section maximum apply to **any** specified simple path. In particular each section meets its own path only within the transition range enlarged by c at each end. Consecutive ones have a gap of more than c even after allowing the \(3c\) uncertainty at each transition.

Set aside the at most \(2k\) sections in §2. Any path in any remaining section between its two designated contacts can now replace the specified original span while leaving all other paths unchanged. The other sections of its own path were chosen with the actual first and last contact rule in path_sections. Thus all substitutions are simultaneous. The only step in path_sections §2 using longestness is the upper bound on the replacement length. Here that same bound follows from maximality of the **sum with fixed pairing**, since any single improvement is already legal after the removal in §2. It also holds for visits of a longest cycle by the same single-substitution argument.

Each usable section has actual maximum \(B+O(c)\), and its original path span is \(B+O(c)\). The remaining uncovered and set-aside lengths total \(O(kB+mc/B)=o(m)\), by (2). This includes unfinished end portions of short paths. Remove all sections meeting an original low site, at additional cost \(O(zB)=o(m)\), and the at most four sections too large to have order plus one below N. The latter number follows from disjointness and \(n\le2N\). In the asymptotic case \(N\to\infty\) under that order convention, or N is infinite. No comparison at equality is used.

## 4. One local fold at a time

For each such section keep its physical graph and all incidences from its nonpoles to Y. Omit edges between Y sites and identify the Y sites at one extra vertex. This is a local test only. If there is a duplicate it gives a real length-two path between two **different** labels with interior in this section. If the fold is simple but contains a dyadic cycle, that cycle uses the new vertex and its incidences originate at different labels, again giving a real power-price path internally in this section. The other possibilities would already be forbidden in G.

At each fixed power these paths project to a simple dyadic-free graph on Y. A parallel pair would close to twice the power. A dyadic in the projection would multiply the common power on a cycle of private lifts. The sections are genuinely disjoint and their interiors contain no Y site. For large n under (2), \(h\le n^{1-\epsilon}<N\), so the projection has at most \(2h\) edges by strict comparison. Each path costs at most n. Thus at most \(O(h\log(2n))\) sections fail. This costs \(o(m)\) original path length since \(B\ll c n^{\epsilon/3}\).

Each successful local graph has at most six low sites before deleting the new vertex, not counting that vertex itself. Only the two interfaces of size at most two and possibly the two chosen poles can lose an incidence, by the edge partition and the actual reinstatement of all other Y edges without duplicates. No exterior label will be used by the resulting ordinary path choices.

## 5. Add the actual intervals

Apply ApexSections at upper order parameter n to each successful test. Its connected part is the actual section. Its circumference is at most c, z in that application is at most six, and its maximum \(B+O(c)\) is at least \(n^{\epsilon/5}c(1+6)\) eventually. Use the fixed exponent \(\epsilon/5\) there. The conclusion holds uniformly, since a failing choice of sections along a subsequence would itself be a denial sequence for that result.

Each such actual two-pole menu **in F** contains an interval of excess at least \(\alpha (B+O(c))\). Use all the sections together and retain the original uncovered path portions of length \(o(m)\). The resulting lengths are a full interval with excess at least \(\alpha m/2\) for large n. This proves (2)'s consequence. Activation never uses a merged vertex. The meeting of two labels after folding was used only to charge failed tests.

## 6. Closing one longest cycle

If a longest cycle misses Y we already have \(c(G)=c(F)\) unless there is no cycle at all, a trivial case. Otherwise remove its Y visits. There are at most h remaining path portions, possibly singletons, and at most \(2h\) other edges. Retain their original order, orientation and contacts with Y. Any legal new linkage in F avoiding the singleton sites gives a single simple cycle after reattaching those fixed edges. Its prescribed ends remain distinct across the different portions. In particular the old total was maximal.

A denial at a fixed positive power of n would meet (2), decreasing that exponent first, since the retained total is at least \(c(G)-2h\) in the growing case. Its interval of excess \(\gtrsim m\) pays the at most \(2h=o(m)\) fixed edges. A genuine simple cycle interval reaching twice its lower endpoint contains a dyadic. This contradiction gives (1) by absorbing bounded preliminary orders.

## 7. Size of a vertex set hitting long cycles

In either true minimum let \(p=c(G)\) and \(3\le L<p\). Any vertex set meeting all cycles of length above L has
\[
                         h+1\gtrsim_\epsilon p/(L n^\epsilon).
\]
This uses the actual minimum's original z at most one. In particular a vertex supporting a great many incidences cannot by itself account for a polynomial drop in circumference. The claim is about the largest remaining **cycle**. It does not assert small distances in every remaining component or a small rise in the number of low vertices. Nor does it imply polynomial circumference growth for unrestricted minima.
