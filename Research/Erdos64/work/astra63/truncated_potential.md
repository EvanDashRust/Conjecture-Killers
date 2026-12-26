# A terminal potential that pays for successive rail cuts

Written proof of Alice's proposed potential, with a refinement for retention. No degree, order or forbidden-cycle hypothesis is needed. Prices are positive integers, including prices represented by private subdivisions. All terminal paths are simple. Use the actual spectrum \(K\), with \(d=\min K,\ b=\max K\), and put
\[
 C(K)=(3K-K)\cap[2d,2b],\qquad
 \Phi(K)=|C(K)|-1,\qquad J(K)=\Phi(K)+|K|-1.
\]
Here \(3K=K+K+K\) uses independent elements as an integer set operation. In particular \(2k\in C(K)\) for \(k\in K\), so \(\Phi\le J\le2\Phi\).

## Keep both witnesses near the maximum

Let \(P,Q\) be internally disjoint terminal paths of prices \(x\le y\) and let \(m\) disjoint rungs meet them only in distinct tips on their open interiors. Set
\[
                  A=K\cap[x+y-b,b],\qquad q=|A-A|-1.
\]
The following strengthening of [the rank-window argument](rung_differences.md) holds even for a pair that does not maximize the total:
\[
                         m\le23q.                              \tag{1}
\]
Both \(x,y\) belong to A. If two separately simple terminal paths have total price at least \(x+y\), each belongs to A, since each is bounded by b. Opposite single switches on any one rung of price p total \(x+y+2p\). Thus \(m>0\) implies \(|A|\ge2,\ q\ge2\), including when \(x=y\).

Use the ordered disjoint rectangles from the rank recursion. In the current two lists let h be the largest absolute rank displacement. For \(h\ge2\), a maximizing match i has at least h partners inverted with it on one fixed side. With P rank a and Q rank \(a+h\), take the partners following i on P and preceding it on Q. They are within the common rank window \([a-2h,a+2h]\) on both lists by the displacement bound. Reverse both lists for the other sign. Remove all matches meeting this window on either list, at most \(8h+2\). No survivor straddles the window, so recurse on either side with new ranks. Lists with \(h\le1\) are saved. Hence the windows used for switches or detours are disjoint in the same order on the two physical rails.

In every chosen window fix the anchor i and choose a partner j. With \(x_i,y_i\) coordinates along P,Q and \(p_i\) the rung price, replace the P interval by both rungs and the intervening Q interval. The gain is
\[
                 H_{ij}=p_i+p_j+|y_i-y_j|-|x_i-x_j|.
\]
In a second realization start on Q and replace the Q intervals using P instead. Each realization separately is simple, since the occupied closed intervals on each rail are disjoint and a reversed interval meets no other used rung. Their prices total \(x+y+2\sum(p_i+p_j)\), so the first price belongs to A for **every simultaneous choice**.

Now switch once on j at every window, starting on P, and do the same starting on Q. At each stage these two realizations are on opposite rails. In their sum every forward rail segment is counted once and each chosen rung twice. The total is \(x+y+2\sum p_j\). Both paths are separately simple by the common order, so the price starting on P again belongs to A. It equals the full price of its last rail plus the sum of
\[
               U_j=x_j-y_j+p_j,\qquad V_j=y_j-x_j+p_j
\]
in alternating directions. These terms telescope the forward segments. For \(x_i<x_j,\ y_i>y_j\), subtracting \(U_j,V_j\) respectively from \(H_{ij}\) gives \(p_i+x_i+y_i-2x_j,\ p_i+x_i+y_i-2y_j\). For \(x_i>x_j,\ y_i<y_j\) the answers are \(p_i-x_i-y_i+2y_j,\ p_i-x_i-y_i+2x_j\). Either direction gives h distinct local terms. Thus a translate of their ordinary sumset lies in \(A-A\). By integer sumset growth \(\sum(h-1)\le q\). All removed matches together number at most \(18q\), since \(8h+2\le18(h-1)\).

From the saved lists of total size r, select alternating matches starting with each first. Displacement at most one and absence of ties imply increasing order on Q. The concatenation has size \(a\ge r/2\). Pair consecutively, assigning each pair to one rail with positive gain since the two gains total twice the sum of the rung prices. On either assigned rail take successive prefixes of its pairs. Each prefix, including the empty prefix, has a complementary replacement on the opposite rail for exactly those pairs. Thus all the strictly increasing prefix prices on that rail belong to A. Hence
\[
       \lfloor a/2\rfloor\le 2(|A|-1)\le q,\qquad r\le4q+2.
\]
For \(m>0\) this gives \(r\le5q\), proving (1). For \(m=0\) it is immediate. The argument never requires the two members of a complementary pair to be disjoint from each other.

## Fresh values and the physical cut

Take any nonempty retained \(K'\subseteq K\) of maximum x. There are \(1+q/2\) nonnegative differences \(t\in A-A\). Each satisfies
\[
      t\le\operatorname{diam} A\le2b-x-y\le2(b-x).
\]
Writing \(t=a-a'\), the distinct integers \(2b-t=b+b+a'-a\) belong to \(C(K)\) and are at least \(2x\). Discard at most the one equal to \(2x\). The rest exceed **every** value of \(C(K')\). By inclusion,
\[
            J(K)-J(K')\ge\Phi(K)-\Phi(K')\ge q/2\ge m/46.    \tag{2}
\]
The endpoint can occur. In a unit \(K_4\) take the two length-two rails and the rung joining their interior sites, retaining also the direct terminal edge. Here \(x=y=2,\ b=3,\ A=K=\{1,2,3\}\) and \(t=2\) gives \(2x\). Giving each rail edge price two instead produces a strict restriction \(K=\{1,4,5\}, A=\{4,5\}\).

For a pair of maximum total price, take a maximum linkage and a minimum vertex separator T between the open rails off the terminals, allowing tips in T. Keep the components after deletion meeting the surviving P interior, restore the terminals and \(T\setminus Q\) with induced edges, and take the component of P. This [physical cut](rung_budget.md#a-cut-and-one-retained-rail) keeps P intact and excludes the open Q. Its maximum is x by optimality against Q. Charge the restored separator sites as marks and \(T\cap Q\) as actual exterior labels, with combined cost at most m besides the two terminals. At any other retained interior site, a lost neighbor is necessarily a removed separator site. A linkage path through each restored site continues to Q avoiding the retained graph after that site, since the m disjoint rungs each meet T exactly once. This also certifies an exit for later use. Along any nested succession (2) telescopes.

## Series, retention and the meaning of free

For a series composition the extrema add and \(C(K_1)+C(K_2)\subseteq C(K_1+K_2)\). Applying \(|E+F|\ge|E|+|F|-1\) here and to the spectra proves superadditivity of both potentials. Under retention both bands and spectra are nested, so both potentials are monotone. Losing either extreme loses at least its doubled value, so every width-paid parallel step strictly decreases \(\Phi\).

A proper spectrum loss can leave \(\Phi\) unchanged. For instance \(\{2,3,5\}\subset\{2,3,4,5\}\) gives the same band \([4,10]\) in integers. To realize the smaller set as a single connected open branch, take a length-one lead and three parallel private paths of lengths 1, 2, 4, then add the length-four path outside that branch. To have **two** proper branches both retaining the band, give the other branch lengths 2, 4, 5 by the same lead construction. Conversely J falls by at least one on **every** strict retention. At a parallel step choose a strict branch whenever one exists. At any remaining free choice every branch realizes the entire parent spectrum. This gives access even to a price selected in the future.

## Finite controls

[Checker](check_truncated_potential.py) · [receipt](check_truncated_potential.txt). Run with assertions enabled using `python -B check_truncated_potential.py`. The tests use the same three price inputs and rank selector as the [old checker](check_rung_differences.py), with independent path traversal, price enumeration and checks on both complements. In all 17,739 original hosts **A equals K and the endpoint never occurs**. The large permutation checks selected routes only.

The additional tests compute maximum-total pairs from all paths, maximum linkages by packing rung supports, and minimum separators by enumeration. They recompute the child spectrum inside the retained graph and continue on every positive cut. Tied pairs are identified only when their ordered open supports and prices agree. In the weighted test cuts use original vertices. Private subdivision vertices are not additionally enumerated as separators. Disconnected graphs contribute only their terminal component or no cut. Across the two price schemes on all labelled six-vertex graphs, there are 62,899 positive cut tests, including 9,302 with strict restriction and 3,190 having a further positive cut. The depth is at most two in that family. Counts include tests in cached subproblems, once per vertex set per input graph. The tests concern elementary identities and incidence losses, with no dyadic exclusion. No Lean certification is claimed.
