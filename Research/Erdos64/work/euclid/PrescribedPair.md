# A signed test at a prescribed pair from one row of actual ratios

2 January 2027 UTC. **Conditional on the two guarded uniform price estimates of [RestoredStar §1](RestoredStar.md#1-the-improvement).** Here the whole label count is bounded. In [§5](#5-an-arbitrary-number-of-ordinary-labels) we apply it at **arbitrary** arity with a bounded exceptional set. The test controls a specified proper pair even when the other labels admit arbitrarily large prices on different scales.

## 1. Statement

Use a connected nonempty open graph Z, with incidences to actual labels M, each used. Keep all those incidences and no label-label edges. The resulting physical graph G must be finite, simple, dyadic-free and of order strictly below N. Let r count its open sites below degree three. Fix \(h,R\) with \(|M|\le h,\ R\ge1\), and designate different \(s,t\in M\). Write \(d_{ab},P_{ab}\) for genuine **proper** minimum and maximum prices. Suppose only
\[
                          P_{sx}\le R d_{sx}
                        \quad(x\in M-\{s,t\}).                 \tag{1}
\]
The pair s,t itself is exempt. There are no other ratio hypotheses. Write \(d_0=d_{st}, p_0=P_{st}\), and \(d_*=d_G(s,t)\), allowing all real intermediate label visits. For each fixed \(\epsilon>0\), the actual proper s,t menu has an integer interval of excess E with
\[
             \boxed{\qquad
        E\ge(1+\gamma)d_*-d_0-\epsilon p_0-C_{\epsilon,h,R}(1+r).
                       \qquad}                                  \tag{2}
\]
In particular its spread is at least \((1+\gamma)d_*-\epsilon p_0-C_{\epsilon,h,R}(1+r)\). If t is any nearest proper partner of s then \(d_*=d_0\), because the first proper step on a path through other labels already costs at least \(d_0\). Under a fixed ratio at that pair and small enough r, this gives strictly positive excess proportional to its actual minimum. No maximization over the output pair is used.

The error term uses \(p_0\), not the full maximum with all labels restored. Restoring the entire graph at once in RestoredStar §2 can be too expensive. We first delete a controlled list of remote attachments.

## 2. Core and attachments

Let A be the s,t through core with all labels other than s,t removed. Retain the union of the actual proper s,t paths. All G edges with both ends in A and neither end an extra label can be retained. Indeed a missing edge between different core sites would be part of a simple s,t path by two disjoint approaches from those sites to the two poles. For the latter, use the union of one through witness per site and Menger, allowing trivial paths. No single deletion can stop both sites from the pole set. The same reasoning shows that every component of the open sites off A attaches at just one core joint v. It has an ordinary joint, since Z is connected on the open part and A has open sites. The ordinary part of A is connected by the same fact. This reasoning also covers distinct paths meeting at a pole.

Write \(X=M-\{s,t\}\). A component C off A is kept with all its actual incidences to v and to its used extra labels \(X_C\subseteq X\). It has no other contacts. Define \(p_x=P_{sx}\). For different \(x,y\in X_C\) the price of **each** proper local path through C satisfies
\[
 \begin{array}{ll}
     p_x/R-p_0\le \text{cost}(x,v)\le p_x,\\[2pt]
     p_x/R-p_y\le \text{cost}(x,y)\le p_x+p_y .
 \end{array}                                                    \tag{3}
\]
For the first row fix a through prefix in A from s to v, of length at most \(p_0\). For the second, approach the path from s through open sites to its first ordinary hit. Use the two resulting proper paths separately. The prefix up to that hit costs at most \(p_y\), so the chosen x,y path has cost at least \(d_{sx}-p_y\). The upper bound follows by adding the two real path prices. An extra label x directly seeing an ordinary A site satisfies \(p_x\le R(p_0+1)\), by extending a prefix to that site.

## 3. Every remote attachment pays a positive interval

Put \(b=p_0+1+r\), \(H=4R+4\). Fix a sufficiently large constant A' depending only on \(h,R\) and the analytic inputs. Call C remote if \(X_C\ne\varnothing\) and
\[
                            p=\max_{x\in X_C}p_x>A'H^{h}b .
\]
In that component, order the \(p_x\) decreasingly and take the initial group up to the first drop by a factor greater than H, taking all in the absence of such a drop. Each group member has \(p_x\ge p/H^{h-1}\). Put the joint v on the other side with the remaining labels. By (3) every proper crossing of these two sides in C costs between \(p/(2R H^{h-1})\) and \(2p\). For a crossing to v use \(A'\ge1\) and the remote guard.

In C with its actual contacts choose a pair on opposite sides attaining the least such price d. Its full distance with those contacts restored is exactly d. Any route between the two sides splits at visits into proper passages and at least one crosses. The full maximum is at most \(2hp\), since each visited contact is different. Count at most \(r+h+1\) sites below three in this connected graph. Apply [RestoredStar §2](RestoredStar.md#2-an-avoidance-lemma-with-a-cost-for-shortening) excluding all other contacts, at tolerance \(\nu\) with \(2h\nu\le\gamma/(8R H^{h-1})\). Its (3) gives a **proper** interval at that very pair of excess at least
\[
                       \frac{\gamma p}{4R H^{h-1}}
                                   -C_{\nu}(2+2h+r)> 4p_0 ,
\]
taking A' sufficiently large **after** \(\nu\) is fixed. Every constant here is independent of the relative price scales.

Represent each such interval by one edge, on the vertex set X and one additional name for all core joints. There is an actual simple cycle if these edges contain any circuit, including a parallel pair. In fact the open supports of different C are disjoint. Every turn at an extra label uses its true name, and the at most one turn at the core name uses a path in A between the two joints of length at most \(2p_0\), trivial if equal. Both joints are ordinary and no other segment uses A. All chosen intervals are proper and the connector is outside their interiors. Consequently this circuit lifts to an actual **family** of simple cycles whose summed interval excess, less the connector, is positive. It must contain a dyadic. Thus the multigraph is a forest and there are at most \(|X|\) remote components. In particular no number of incidences at v increases the payment for that joint.

## 4. A common graph with bounded maximum

Discard these remote components. Keep A, every remaining open component, all actual incidences from retained ordinary sites to X, and just the used labels in X in addition to s,t. The resulting W is connected. Each deleted component adds at most one possible low ordinary site v. The total low count is at most \(r+2h\) including labels.

Every retained x with an actual incidence has \(p_x\le A'H^h b\), by §3 and the direct-incidence observation. All proper prices between retained contacts are at most twice this cap, by the maximum triangle via s in the original connected Z. Any full s,t path in W splits into at most h such passages. Hence its maximum is at most \(C_{h,R} b\). The s,t distance is at least \(d_*\). The menu avoiding all retained extra labels is exactly the entire original proper s,t menu, since it survived within A.

Apply RestoredStar §2 to this W with the remaining extra labels as forbidden visits. Choose tolerance at most \(\epsilon/C_{h,R}\). Absorb the \(1+r\) part of b into the last error term. This proves (2).

## 5. An arbitrary number of ordinary labels

Use the actual full owner and tree of StarSpread, with \(D=m-a\to\infty\), now with an arbitrary contact set M. For any set X of at most h exceptional labels let \(L=M-X,\ |L|\ge2\). Assume
\[
             B=\max_{y\ne z\in L}H_{yz}\le cD,\qquad
             0<c<(1+\gamma)/(3+\gamma) .
\]
For **every** fixed R and sufficiently large D the following is compulsory:
\[
           \boxed{\quad
              \text{for every }y\in L\text{ some }x\in X
                          \text{ has }P^Z_{yx}>R d^Z_{yx}.
                        \quad}                                 \tag{4}
\]
The choices of X may depend on the graph. The threshold depends on h, c and R, not on \(|M|\) or the particular X. The empty X case asserts impossibility.

To prove it, suppose all exceptional pairs from the chosen y are moderate. Form K by removing X and taking the return core of L. Its ordinary interior is connected and it has the same L proper menus. Every component off it in the ordinary Z has just one joint in K, by the two-approach argument. The joint is ordinary. Extra labels may see K directly. For \(|L|=2\) use A equal to K, with s equal to y and t the other name. Otherwise take a private y branch A inside K with its sole ordinary joint t, using the private-leaf argument of V969 §2. No old label from L other than y touches its open part. Its price bounds and the image of t in the tree are just as in RestoredStar §3.

Restore every ordinary component off K attached to the open part of A. Include all incidences of the resulting open sites to the two contacts and any used X labels, **including direct incidences**. This physical test has connected open part and retains every ordinary star except for the original possible defect. Its proper s,t menu is exactly A's, since the restored components each have just one joint in A and the extra labels are forbidden internally. Any proper s,x path in this test is globally proper from y to x through Z. Thus the ratio hypotheses descend to these pairs. The test's full s,t distance is at least \(M_A=\max((D-B)/2,d_A-B)\) by the nonexpanding tree map, including when the path visits several exceptional labels. Also \(P_A=O_c(M_A)\) and \(P_A-d_A\le B\).

Use (2) on this physical test at arity at most \(h+2\) and r at most one. For fixed \(\gamma'<\gamma\) with \(c<(1+\gamma')/(3+\gamma')\) and a sufficiently small fixed tolerance this yields
\[
               B\ge P_A-d_A\ge(1+\gamma')M_A
                                \ge(1+\gamma')(D-B)/2 ,
\]
which is impossible. This proves (4). The exceptional labels need not have bounded ratios to one another.

## 6. Consequence for intersecting expensive pairs

Take the graph of pairs with \(H_{xy}>cD\) on all the actual contacts, say with \(c=1/3\). At fixed R an x,y ratio above R with \(R>1+c\) forces this edge since \(d^Z_{xy}\ge D_{xy}\ge D\). At every bounded vertex cover X of that graph with at least two labels left outside it, **each** remaining vertex therefore has an incident edge to X of ratio above R. The same argument works for \(H_{xy}\ge\theta\) with \(\theta\le cD\).

In particular the V967 alternative of a triangle plus isolated labels is impossible with **at least four** actual contacts at growing D. Take two triangle vertices as X, leaving one triangle vertex and at least one isolated vertex. The latter cannot supply the required incident edge. More generally if the maximum matching of expensive pairs stays bounded and the number of contacts exceeds twice that bound by at least two, there are no isolated labels. Use the endpoints of a maximal matching for X. This is a statement about real endpoint pairs. It does not make paths with disjoint endpoints physically disjoint in their open interiors.
