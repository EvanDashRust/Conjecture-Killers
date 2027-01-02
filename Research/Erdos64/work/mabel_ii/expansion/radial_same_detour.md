# The detour diverges for one actual pair of labels

2 January 2027 UTC. This strengthens [the close-label detour argument](label_detour.md). The distinction matters when different pairs can have very different distances. The proof uses the same guarded signed-distance inputs. There is no separate growth or degree hypothesis.

## 1. Statement

Use the hypotheses and notation of [the local theorem](label_detour.md#1-statement-and-price-input). For distinct actual labels x,y write \(d_{xy},p_{xy}\) for the extrema of the proper route lengths at **that pair** through Z, including the two real incidence edges. Let \(D=\min d_{xy}\). For every fixed R there is a constant \(C_R\) such that
\[
             \boxed{\quad
             \bigl(\forall x\ne y,\ p_{xy}\le R d_{xy}\bigr)
                     \ \Longrightarrow\ D\le C_R(1+z+h).\quad}   \tag{1}
\]
The exterior connection length h has the original meaning. In particular a growing separation with \(z+h=o(D)\) forces the largest **individual pair ratio** to diverge. No common bound on \(\max d_{xy}/D\) is assumed.

## 2. Only the selected span is used

Work on a denial sequence. Keep \(B=z+\lceil\sqrt D\rceil\) and the [smallest open test](label_detour.md#2-a-minimal-open-test-now-minimizing-sites) U. Retain the s,t geodesic Q at the new minimum \(d_*\ge D\) of any proper passage in U. The assumption passes to every restriction for every pair that still has a passage. In particular the maximum between s,t through U is at most \(R d_*\), even if \(d_*/D\to\infty\). Use \(d_*\) as the rail scale in place of D, and \(R d_*\) in place of P. The losses B and exterior cost h are \(o(d_*)\).

The [rung argument](label_detour.md#3-rungs-and-long-returns) applies at this scale. Its cycle upper bound needs only the s,t maximum because both sides of the insertion are Q tails. The [two-rail reduction](label_detour.md#4-the-short-return-components) also works. In the no-label part the x,y maximum again extends to s,t and is at most \(R d_*\). In the one-label part let r be its label, distinct from s in the first orientation. Write m and p for the extrema of x-to-r paths in the small connected test. The original argument gives \(m\ge\kappa d_*-o(d_*)\). The same physical prefix, of length at most \(d_*+o(d_*)\), extends every such path to a simple s,r passage through U. Thus
\[
             p\le p_{sr}\le R d_{sr}
                       \le R(m+d_*+o(d_*))=O_{R,\kappa}(m).
\]
At \(r=s\) use the other orientation with t. The signed comparison on the small test gives an interval of excess \(\Omega(m)\), hence \(\Omega(d_*)\), by fixing its tolerance small in terms of \(R,\kappa\). The two selected passages for the closure may belong to very unequal scales. Their interval excesses add exactly and only \(o(d_*)\) fixed cost is added, including the one possible exterior route. The contradiction therefore gives the same bounded separators at this new scale.

## 3. Choose an omitted component even without exceptional damage

Take the same [fixed \(q\) and union S of cuts](label_detour.md#5-retaining-the-route-while-dropping-the-exceptional-component), so \(|S|=O(1)\). Each component of \(U-S\) has its Q sites in a span at most \(2d_*/q\). There are at most \(|S|+1\) components meeting Q, and at least one for large \(d_*\). Among those meeting Q choose E with the **greatest number of U losses**, allowing zero. Retain S and the other Q-meeting components, omitting all of E and all components not meeting Q. In this retained ordinary graph, even restoring every true label incidence, there are at most B low ordinary sites:

* If E contained at least \(|S|\) U losses, it paid every possible new loss at S.
* Otherwise the retained Q-meeting components contain fewer than \((|S|+1)|S|\) U losses in total, or zero when S is empty. Adding \(|S|\) still costs at most B since \(B\to\infty\).

Every component of this retained **ordinary graph before adding labels** is a connected induced proper subset of U. Its low count with all its true label incidences is at most B, since other ordinary components have no edges to it. By minimality it therefore sees at most one distinct label. Upon restoring all these incidences and s,t there can be no path from one label to another. Such a path would yield a first section between two different successive labels through one ordinary component. This proves the desired separation without estimating any path through a sequence of different labels. In particular no new exterior edges are required in the retained graph.

The rest of [the final split](label_detour.md#5-retaining-the-route-while-dropping-the-exceptional-component) uses only s,t. Take the first occurrence on Q of the component of t and the last preceding occurrence of the component of s. Join by the original Q segment of price \(w\le 2d_*/q+2\). Its open part misses both end components. All choices on the two end passages concatenate simply and properly, so their individual maxima are at most \(R d_*\). Their two minima sum to at least \(d_*-w\). The same signed estimate gives an interval of excess at least \(\gamma(d_*-w)-w-h-o(d_*)>0\) after closure by one true exterior route. This proves (1).

For a receiver with \(a=o(b)\) and \(e=o(b)\) the low-union exterior gives \(h\le a\), and \(D\ge b-a\) in every component outside it. Thus in **each such component** one pair of original low-path contacts has proper maximum divided by proper minimum tending to infinity, uniformly by subselection. Both extrema can use the same two outside links in the terminal graph by [the two-approach test](radial_label_spine.md#5-an-actual-gap-gives-the-required-separation).

[Local controls](radial_spine_check.py) and [receipt](radial_spine_check.txt) include 760 checks of the retained component loss budget. They concern the finite interface only.
