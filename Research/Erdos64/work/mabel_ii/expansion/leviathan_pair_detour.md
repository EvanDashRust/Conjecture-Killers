# A same-pair detour with no restriction on the number of labels

2 January 2027 UTC. This sharpens [the all-pair detour comparison](label_detour.md). Its earlier conclusion compared the greatest proper price in an open region with the smallest, which can belong to entirely different pairs. Here there is one pair with a large ratio, with no upper bound on the number of actual labels, even relative to the distance. The proof uses [the signed interval on free labels](label_signed.md#1-statement) and the [connected interval input](label_detour.md#1-statement-and-price-input). Use [the deepest mixed center](leviathan_mixed_block.md#2-a-deepest-node-seeing-two-classes) with each label in a separate class.

## 1. Result

Let Z be connected, with all its indicated incidences to actual labels L, \(|L|\ge2\). Use only edges touching Z. Require the graph including the labels to be simple, dyadic-free and of order strictly below the numerical one-defect cutoff N. Count z sites in Z below degree three with those incidences. For distinct true labels x,y let \(d_{xy}\) and \(p_{xy}\) be proper path minimum and maximum, the nonempty open part staying in Z. Define \(E_{xy}\) to be the greatest upper endpoint minus twice the lower endpoint on a consecutive interval of those proper prices. Put \(D=\min d_{xy}\).

For every fixed \(R\ge1\) there are \(c_R>0,\ C_R<\infty\), independent of L, such that
\[
        \boxed{
              p_{xy}\le R d_{xy}\text{ for all }x\ne y
             \quad\Longrightarrow\quad
              \max_{x\ne y} E_{xy}\ge c_R D-C_R(1+z).}          \tag{1}
\]

In a common simple dyadic-free host suppose every such pair admits an actual exterior path of price at most h missing Z. Then the bounded-ratio premise implies \(D\ll_R 1+z+h\). Indeed a proper interval of excess at least h closes at a dyadic on that same pair. Equivalently at \(D\to\infty,\ z+h=o(D)\), the maximum of the **individual** ratios tends to infinity. Neither the closings nor the original proper paths for several pairs have to be used simultaneously.

## 2. Keep just two true arms and a shortest center connection

At the deepest mixed center use the connected open set U with all its label incidences as in the cited proof. Every open component off the center sees at most **one** distinct label. All but at most one ordinary site of U retain every Z incidence. At least two labels remain. For every remaining pair denote the restricted extrema by \(d'_{xy},p'_{xy}\); these still satisfy \(d'_{xy}\ge D,\ p'_{xy}\le R d'_{xy}\).

Choose any two different remaining labels x,y with specific incidences and projections v,w onto the center. Keep a path of length l from v to w shortest inside the center, with \(l=0\) allowed. For a direct arm keep the incidence edge alone. Otherwise keep the whole indicated open component at the joint with its incidences to that joint and to its unique label. Use these choices for both ends. They are separate since the labels are different. The only vertices of this connected test that might now be low are x,y, the \(l+1\) sites on the center link and at most \(z+1\) other original or inherited losses. No deletion of an arbitrary high-degree label was hidden in this count.

Every simple x,y path in this test is a proper path in the original Z problem. In particular, if d,p are its terminal extrema, \(d\ge d'_{xy}\ge D,\ p\le p'_{xy}\le R d\). Apply the connected signed estimate at \(\eta=\gamma/(2R)\). Thus
\[
                  E_{xy}\ge (\gamma/2)d-C(l+z+4).               \tag{2}
\]

## 3. A single scale on the retained block

If some such choice has \(Cl\le\gamma d/4\), (2) gives (1) directly. Otherwise projections of different labels never coincide, the center is a block B, and every such choice has \(d<4Cl/\gamma\), increasing C to at least one. Write \(c\) for its circumference, taking \(c=2\) at a bridge. The distance of two B vertices is at most c by 2-connectivity or the bridge convention. Therefore for **all** different labels remaining,
\[
                     p'_{xy}\le R d'_{xy}
                          \le 4RC c/\gamma .                    \tag{3}
\]
On the other hand \(p'_{xy}\ge c/2\) for every such pair. Use the indicated two arms and any B path between their different projections visiting the longer arc of a longest B cycle. For this path take disjoint approaches from v,w to distinct sites on the cycle, stopped at first hit, allowing trivial approaches. They exist by vertex Menger applied in B. The two arms outside B have no other contact with this path or with each other. The bridge case is immediate. Consequently
\[
                              d'_{xy}\ge c/(2R).
\]
We have \(P'=\max p'_{xy}\le R'D'\) with \(D'=\min d'_{xy}\ge D\) and \(R'=8R^2 C/\gamma\). Use the [free-label interval estimate](label_signed.md#1-statement) on U with tolerance \(c_{\rm free}/(2R')\), where \(c_{\rm free}>0\) is its distance coefficient. The charge is only for \(z+1\) open losses and its fixed constant. Its resulting prices all lift on the chosen pair, proving (1).

The two comparisons are on genuine subgraphs of the given strict-order graph. The proof calls no order test after increasing the host or adjoining a nonexistent edge. It gives no conclusion for a specifically nominated pair.
