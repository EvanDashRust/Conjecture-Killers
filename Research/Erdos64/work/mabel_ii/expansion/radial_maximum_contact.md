# Power service on a maximum owner passage by using the omitted contacts

2 January 2027 UTC. This strengthens [the two-contact service test](radial_exterior_contact.md). Its lower bound on the distance can now be replaced by the same type of bound on the **maximum**. The additional information is that losses in the through network lead to other actual P contacts. These contacts can be tested with reversed approaches inside nested parallel decisions. An unspecified loss of a star need not provide such a path.

## 1. Result and menus

Use [the physical hypotheses](radial_interior_contact.md#1-setup), including \(g=g_0\ge10^5,\ T\le B\), with two or more contacts allowed. Take different contacts p,r in order on P and any maximum simple proper p,r passage F through W with price m. Let h be the number of W contacts strictly between p and r. Then F has power arms to y at all but at most
\[
                   \boxed{\displaystyle
             1500m/g+1500\big(1+(1+\log_2 n)h\big)}             \tag{1}
\]
internal positions. They have the same real last decorations, fixed approaches and privacy with matched conflicts as in [signed service](shared_signed_service.md#1-a-local-replacement-for-congruence). None uses any P vertex after its start. In particular any consecutive pair of contacts of W with maximum at least \(10^6\) admits service on more than \(0.98m\) positions independently of how many other labels lie on either side. The requirement concerns the maximum of **ordinary** passages off y, and all the prices used below are within its controller T or the controller for another genuine pair.

Write S for the set of savings from the whole tested J, including zero. Use
\[
            a,b\in S-S,\quad a\ne b\quad\Longrightarrow
                                           |a-b|>g.             \tag{2}
\]
For each pair of distinct P contacts of W all proper prices through W give members of S on subtracting from their P spans. Thus their differences and their negatives belong to \(S-S\). The two prices in a single difference have the **same endpoints**, but the two differences in (2) need not.

## 2. The nature of the exceptions

Run the [exterior-contact proof §§2–3](radial_exterior_contact.md#2-external-labels-along-an-arbitrary-passage), **taking the specified maximum F** in place of a shortest passage. The two savings at any site with an approach to an exterior contact have a difference changing by twice the position, independently of the approach price. Thus the bound \(2+4m/g\) for such sites is valid on F. Remove the private parts at all h intermediate contacts, and the components off F seeing earlier or later contacts, just as there. Form the through core K with y absent. F remains and is maximal on K.

At most
\[
                     d\le 2(1+\log_2 n)h+2+4m/g                 \tag{3}
\]
internal bivalents of K fail to have direct or private full decorations to y. Choose available decorations for the others. Call these d sites exceptional. Each has a path in the original W to an **extra contact** \(z\ne p,r\), internally off K and all of P. In detail, a loss at removal of an intermediate part has that part leading to its own P contact. A loss at removal of exterior contacts has the deleted path to one of them. A site charged through a hanging part can be joined to that lost site inside the part and hence to its contact, erasing loops if needed. No disjointness of these extra witnesses is required.

Root the [reduced decomposition](../../astra63/clean_strands.md#decomposition-and-clean-pieces) at the terminal marker of K. An occurrence is dirty when it contains an exceptional site **strictly inside**. Put j for the number of exceptional sites first appearing there as internal skeleton vertices or series joints, and k for the number of dirty children. The total of the j values is d. A site with no clean decoration has already been counted in this list. Keep the actual choices of F. Every visited portion is maximizing on its own expansion since it can be substituted holding the rest of F fixed. Where unused child prices are needed use maxima too.

## 3. Parallel steps on the dirty descent

Consider an uninterrupted run of visited dirty occurrences with \(j=0,k=1\), in each of which F visits its dirty child. At each parallel decision i in the run let \(a_i<b_i\) be its endpoints on F in edge coordinates measured from p. Let \(l_i\) be the price of any fixed path in an unused alternative between them. We prove that for two such decisions i before j', each corresponding coordinate is either identical or differs by more than \(g/2\).

Find one F site t strictly between the inner endpoints and a route to an extra P contact z missing F after t, also avoiding the unused alternatives of both decisions. Indeed the selected child at the inner parallel decision is dirty and is not parallel itself by reduction. Its open part is connected. In a series child the internal joining sites connect the interiors on both sides, and at a rigid child the skeleton remains connected after deleting the two terminal sites, with no further link directly between them. Every internal expansion reaches a surviving skeleton site. A single edge cannot be dirty. The selected passage in this child has an interior point. Thus an exceptional site in that child has a path inside its open part to an interior F site, stopping at the first hit. Combine with its extra witness from §2. This supplies the required t, z and a price c.

For each of the two decisions, the ordinary p,r saving
\[
                            S_i=b_i-a_i-l_i
\]
is in \(S-S\). To reach z from p, one can instead follow F to \(a_i\), cross the unused alternative to \(b_i\), return along F to t and proceed to z. Its price is \(a_i+l_i+b_i-t+c\); from r the reversed construction costs \(m-b_i+l_i+t-a_i+c\). These are genuine simple paths through W between the indicated P labels. The approach from t enters neither of the alternatives. For comparison the unreversed prices are \(t+c\) and \(m-t+c\).

Put
\[
         D_i^+=l_i+a_i+b_i-2t,\qquad
         D_i^-=l_i-a_i-b_i+2t .
\]
We have
\[
                   D_i^++S_i=2(b_i-t),\qquad
                   D_i^-+S_i=2(t-a_i).                         \tag{4}
\]
Most importantly \(D_i^+-D_{j'}^+\) is **one difference**, between the two actual p,z choices, and \(D_i^--D_{j'}^-\) is one r,z difference. Likewise \(S_{j'}-S_i\) is one p,r difference, since the common maximizing price cancels. Thus (2) applied after subtraction in (4) gives the claimed coordinate spacing. Only a four-price test was used. No single arm traverses both alternatives.

Successive parallel decisions in this run have different endpoint pairs. Indeed between them is a series or rigid opening whose selected path contains at least two links. At least one coordinate therefore advances by more than \(g/2\). Across all the runs and successive pairs their charged flanks are disjoint in F edges. They are outside the next parallel suboccurrence of the same run and cannot contain another visited dirty branch there. Consequently the number of parallel decisions in these runs is at most \(2m/g\) plus the number of runs.

## 4. Rigid steps and the count

If d is zero use [clean signed service](shared_signed_service.md#clean-pieces) directly on F. Suppose \(d\ge1\). In the full dirty tree there are at most d leaves and d branching nodes, with total child count at branching nodes at most \(2d\). At most d further unary occurrences have \(j>0\). A visited unary occurrence omitting its dirty child terminates the visited dirty branch there, costing at most d such terminations by the full leaf bound. Thus outside the runs of §3 there are at most \(3d\) visited dirty nodes, with k total at most \(4d\). There are at most \(1+4d\le5d\) runs. The count in §3 is at most \(2m/g+5d\).

A rigid decision in a run has an advance equal to the price on F outside its sole dirty child. Advances at least \(g/2\) cost at most \(2m/g\) decisions by disjointness. At smaller advance use the [rigid unary argument](shared_signed_service.md#clean-pieces). Here are the checks. By [the four-path identity](../../astra63/two_differences.md), every internal link of a band has weight at least \(g/2\), since twice its price is in \((S-S)-(S-S)\) by the fixed outer extension. Any internal link other than the continuing link f is compatible with f on a route in that opening by [the three-edge calculation](../../astra63/large_gcd_service.md#a-rigid-unary-step). Maximality excludes it. Thus f is the unique interior link, with one band and the \(K_4\) skeleton. Writing w for the price of f and a,b for the two prices approaching it from the initial terminal, both are below \(g/2\), by compatibility and maximality. We have \(w+a-b,w+b-a\in S-S\). Their difference has magnitude below g, so \(a=b\), giving \(w\in S-S\).

These w values decrease strictly along one run and are g-separated by (2). More precisely they are in the price interval from the final selected child's price to the first node price of that run. The lengths of these intervals sum to at most m by the same flank accounting as in §3. Hence there are at most \(m/g+5d\) small rigid decisions. This calculation did not need the dirty child to have two different internal prices.

No two consecutive decisions are series. Thus the number of series decisions within the runs is at most \(5m/g+15d\). In total the number of visited dirty nodes is at most \(10m/g+33d\) and their summed k at most \(10m/g+34d\).

## 5. Returning to the specified maximum

As in [the dirty-tree selection](shared_signed_service.md#exceptional-bivalents), split F into clean passages. At a series decision group consecutive clean children, breaking at exceptional joints. There are at most \(1+j+k\) groups. A parallel decision contributes at most one chosen clean child. At a rigid occurrence let t count selected internal band links and s selected seam links of weight at least \(g/2\). The [seam argument](../../astra63/damaged_gcd_service.md#large-modulus) gives at most \(3(t+s)+2\) selected links, since F is maximizing without any forbidden link. Summed over visited dirty rigid decisions, \(t+s\) costs at most \(2m/g\) for clean links on disjoint portions of F and at most the summed k for dirty links. The total number of clean pieces is therefore at most
\[
             4(10m/g+33d)+4(10m/g+34d)+d+6m/g
                          \le100m/g+300d .
\]
Each clean piece has all its internal bivalents decorated, and its own maximizing traversal is the one already used. The [clean signed bound](shared_signed_service.md#clean-pieces) loses at most \(100m/g\) internal positions in sum. Drop every junction as well. All offers retained inside a piece avoid both its poles, so the different pieces have the stated simultaneous privacy. Our total loss is at most \(200m/g+300d\), which by (3) proves (1).

The maximum guarantee concerns the entire through core with its chosen endpoints. An arbitrary passage avoiding an assigned pole does not inherit maximality. The extra contact in §3 must be reachable in the **original** test with all affected prices covered by (2); the present argument makes no assertion of the same strength for arbitrary damaged networks.

[The contact regression](radial_contact_sums_check.py) and [receipt](radial_contact_sums_check.txt) check differing exterior labels, true nested reversal routes, both signed identities and the final charge coefficients.
