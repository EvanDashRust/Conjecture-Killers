# Logarithmic dependence on the largest normalized price

Use [the reflection and spacing tests](rail_tail.md), including (3), (4) and [the aligned estimate](mixed_aligned.md#counting-lemma). The conclusion for a full list improves to
\[
                           n=O_K(1+\log_2 M).
\]
The order in M is sharp even for actual private rungs in a finite 2-connected subcubic dyadic-free graph. The sharpness construction has many bivalent interior vertices, so is not a full-pole obstruction.

## Upper bound

Take n positive and \(K\ge1\) integral. Choose one fixed dyadic \(S=2^s\ge4\) so large that \(200K(s+2)/S\le1/112\). For normalized maxima \(r_i\ge S\) put each index in the class of its dyadic floor R. The classes \(R\le4n\) together cost at most
\[
 \sum_{S\le R\le4n}20K(1+n/R)\log_2(2R)
   \le \frac{200K(s+2)}{S}\,n\le n/112 .
\]
The sum is over dyadic scales only. For the remaining classes \(R>4n\) set \(c_i=2R-r_i\) as in the window calculation. All n positions are now in a single R-window. Put \(L=112K\).

* A class has at most K indices with \(c_i>n\). Two of them at distance at least K would violate \(\min(c_i,c_j)\le\Delta\).
* Within a class all indices with \(c_i\le L\) have pairwise distances \(<2L+K\) by the second inequality of the scale proof. Thus there are at most \(2L+K+1\) such indices.
* Count the remaining \(L<c_i\le n\) **over all these classes at once**. In each residue class of index modulo K any two have \(\Delta\ge K\). If their scales agree, \(\Delta>L\). If \(R_i<R_j\), regardless of their order along the rails, use the reflection test at \(D=2R_j\). The tested quantity is
  \[
                     r_i+\Delta-c_j+1.
  \]
  It exceeds K since \(r_i>4n,\ c_j\le n\) and the middle class requires \(n>L\). Since \(r_i<r_j\), avoiding the test forces this quantity to exceed \(r_i\), i.e. \(c_j\le\Delta\). Again \(\Delta>L\). Therefore this whole group costs at most \(K(1+n/L)=K+n/112\).

It follows that after discarding all the eligible indices above the chosen cutoff, counting equality at S as discarded, the number h of discarded sites satisfies
\[
      h\le n/56+K+(2L+2K+1)(1+\lfloor\log_2 M\rfloor).
\]
Apply the no-B estimate at actual cutoff \(2S\), obtaining
\[
 \frac34n\le 14K+14(2L+2K+1)(1+\lfloor\log_2 M\rfloor)+16S+6.
\]
If some indices are entirely uncontrolled, include their number as an additional term in h. In particular subexponential maximum price suffices in the little-oh formulation.

## Sharpness with actual subcubic rungs

Take \(n\ge2\) and index two disjoint unit rails by \(j=1,\ldots,n\). For \(R=R_j=2^{4j+4}\) prescribe the normalized even menu
\[
             E_j=[R/2+1,\,7R/8-1]\ \cup\ [R,\,3R/2]
\]
of integers. It contains both R and \(R+1\), meeting even the two-power test. Its maximum is \(3R/2\). In the final t entries of the ambient positive interval ending at the maximum, the menu fills all for \(t\le R/2+1\). Through \(t=R\) the only possible loss is the gap of \(R/8\) sites. For larger t the count is at least \(7R/8>3R/4\). Thus the tail test holds with \(K=1\).

At \(i<j,\ v\in E_i\), \(0<v+j-i\le 3R_j/32+j\le R_j/8\). Hence adding this to a value of \(E_j\) gives strictly more than \(R_j/2\) and strictly less than \(2R_j\), but never \(R_j\). All inter-rung arithmetic tests pass.

For a physical realization, use two private tails of length \(R/4\) from the rail tips, with inner ends x and y. Between x and y run two internally disjoint branches, one per displayed band \([a,b]\), with passage lengths
\[
                   2a-R/2,\ 2a-R/2+2,\ \ldots,\ 2b-R/2 .
\]
Here is a simple subcubic construction of each branch. Put \(w=b-a=u+2v\) with \(u=1\) for odd w and \(u=2\) for even w. Use u separate hexagons with passage choices 2 and 4, followed by v separate hexagons with choices 1 and 5. Use one joining edge at every transition and one additional edge at either end, so each branch uses just one edge at each of x,y. The minimum cost is \(2u+v+(u+v+1)=w+2u+1\le w+5\). In the first band \(w=3R/8-2\), so this is at most \(2a-R/2=R/2+2\). In the second \(w=R/2\), and the target minimum is \(3R/2\). Extend one joining edge to a path to make up the difference. The u options of increment two and v of increment four fill exactly the indicated even grid.

The only cycles within one rung are a single hexagon or one transit from each branch. In the latter case half the length lies between \(R+1\) and \(15R/8-1\), since the two normalized prices have sum minus \(R/2\) after removing the tails. This excludes every power. A cycle meeting the rails uses exactly two rungs. Indeed every crossed cut between successive rail indices must use both available rail edges, leaving no rung available at any strictly intermediate index. Its length is excluded by the inter-rung test. The graph is simple, of maximum degree three, and 2-connected. Start with both rails closed by a fixed passage in each extreme rung, add intermediate passages as ears, then add the remaining branch and hexagon alternatives as ears. Its largest normalized price is \((3/2)2^{4n+4}\). This proves sharpness without any order comparison or global minimum claim.

The [integer replay](check_rail_logarithmic.py) and [receipt](check_rail_logarithmic.txt) cover 64 levels by interval arithmetic with additional small menu and hexagon checks. They do not expand the exponentially large graphs. Use Python with assertions enabled.
