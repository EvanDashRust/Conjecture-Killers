# A proportional increase at almost every separated geodesic window

2 January 2027 UTC. This is a size-of-change test. The [cheap unit test](expander_geodesic_windows.md) alone need not give a change proportional to the length of its window. The key here is to test the **whole union of low-price paths**, measuring losses in its middle even when both ends have already used substantial exterior structure.

## 1. Setup and conclusion

Take X simple, 2-connected and dyadic-free of order \(n\le2N\), with z sites below degree three, and the numerical one-defect comparison strictly below N. For an integer r with
\[
                        r\ge1000\lceil\log_2(8n)\rceil ,
\]
take a set of tests with endpoints \(s_i,t_i\) at distance r in X and pairwise disjoint closed \(4r\)-balls around \(s_i\). In the ith ball choose a forbidden vertex set \(Y_i\), missing at least one shortest \(s_i,t_i\) path, and satisfying
\[
              \operatorname{dist}_X(s_i,y)\ge r
                 \quad\text{or}\quad
              \operatorname{dist}_X(t_i,y)\ge r\qquad(y\in Y_i).    \tag{1}
\]
We allow all sites of a longer geodesic before and after the section, excluding the two endpoints. In applications below we may even include outside sites at equality provided the geodesic itself survives.

A success is a genuine simple \(s_i,t_i\) path in this ball avoiding \(Y_i\) and of cost in
\[
                    \boxed{\big((1+10^{-4})r,\ 4r\big] .}       \tag{2}
\]
Let \(\tau_D\) be the codimension of the binary span of **all** simple cycles of X through length \(D=\lfloor r/20\rfloor\). Then the number f of failures satisfies
\[
                        \boxed{ f\le 2+200(z+\tau_D)/r.}         \tag{3}
\]

Only the displayed order and short-span parameter enter this finite transfer. No maximum degree hypothesis or assumed growth of balls is used. Witnesses in disjoint tests are genuinely private, without upper bounds on boundary incidences.

## 2. An exact union of cheap paths

For a failed test work in the induced \(4r\)-ball minus the forbidden set. Write \(a=\lfloor(1+10^{-4})r\rfloor\). Let F consist of precisely the union of all simple paths between the specified ends of cost at most a, keeping their edges. Then **every** simple path in F between the ends has price at most a.

Indeed suppose its least price above a is b. Then \(b>4r\). By [the middle of a high path](gap_direction.md#1-finite-statement) the middle vertex of a price-b path is on no path of cost at most a, since \(b\ge3a+2\). To recall the proof, a shortcut between coordinates i and j on that path, of cost \(l<j-i\), must have \(i+l+b-j\le a\) on replacement. Thus such a shortcut always has one tip within \(a-1\) of each end. From either terminal to the middle vertex, after the last shortcut all sections pay their coordinate displacement. This costs at least \(\lfloor b/2\rfloor-(a-1)\) from either end, and the two charges exceed a in total. The same conclusion follows if there was no shortcut. This contradicts the definition of F. The argument allows the actual largest price in the ball to be arbitrarily high.

Drop at most two tests for which \(|F|\ge N\). Indeed the balls are disjoint. In each remaining F, [the middle lemma](middle_spread.md) gives at least \(r/50\) bivalents v at X distance at least \(r/4\) from both ends. Since each occurs on a cheap path, both distances are at most \(3r/4+r/10000\) as well. Thus each such site is at distance greater than \(r/5\) from the forbidden set by (1), and likewise from outside the chosen ball.

At any such v of X degree at least three, a length-\(\le D\) simple X cycle cannot use one edge of F and one outside F at v. The whole cycle is in the permitted test by those distances. Use a cheap witnessing path for its F edge. The segment of the cycle containing the missing edge between successive visits to this path gives a substitution of cost at most D. The two visits are distinct since there is a common edge. The result is simple, contains the missing edge, and costs at most \(a+D\le4r\). Failure forces it to be cheap, an impossibility.

## 3. Testing a subset of the incidence rows

Take J the union of the remaining failed F, numbering k. It has exactly k components. At least \(b=kr/50-z\) different central sites support the preceding test. Use all the actual such sites. Consider the parity of the J incidences separately at each. By §2 every short cycle vanishes in this map, using disjointness of the balls. We give the rank detail because some of the other shared sites could lie very close to a forbidden path.

As in [the frontier proof](expander_front_rank.md#1-lower-bound-for-any-edge-wave), form the multigraph on components with edges of J and components with edges of the remaining graph, joined by an edge for each actual shared site. The parity map on **all** such sites has image its full binary cycle space. For a prescribed even selection join odd sites within each component on either side by pairwise path sums. Every edge-complement component has at least two shared sites by 2-connectivity whenever J is nonempty, since a sole shared site disconnects its other sites from the rest of J. Degenerate cases with no tested sites are immediate.

After projection to the selected rows the image has rank at least \(b/2-k\). To see this, contract all unselected edges of the multigraph, allowing loops and multiedges. Every even selection there lifts by pairing residual odd sites inside the contracted connected components. The new graph has at most k nodes containing a J component. Every other node is a single complementary component with only selected incidences, hence has degree at least two. With B selected edges there are at most \(B/2\) such nodes, so the cycle rank is at least \(B/2-k\) with \(B\ge b\). This proves
\[
              \tau_D\ge kr/100-z/2-k,\qquad f\le k+2 ,
\]
as required. A binary even set was used exclusively for rank. The path in (2) is a single physical simple path.
