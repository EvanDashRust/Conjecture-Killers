# Price spread near a private leaf of the access tree

2 January 2027 UTC. There is a restriction even if one permits large prices at all pairs using a chosen contact. Either the other pairs already have large adjusted excess, or an actual two-contact arm has large minimum. This uses the same tree for all pairs, not independent upper bounds on the costs of reaching individual contacts.

## 1. A single owner's own prices

In [AccessTree](AccessTree.md) fix the old hull F at a, and a connected ordinary component Z outside F with at least two contacts M. Use the true incidences of Z into F. Write
\[
     m=\min_{x\ne y\in M}\big(\tau_{xy}+d^Z_{xy}\big),\qquad
     H_{xy}=\tau_{xy}+P^Z_{xy}-m .
\]
Here d and P are the least and greatest **proper** prices, and \(\tau\) is the true least joint access in F. Thus m is the first price visiting this Z, even if other owners are activated earlier. Indeed delete the other owners and apply [PathVariation §7](PathVariation.md#7-every-site-in-one-owner-not-just-the-first-price), or use unimodality on a minimum witness for the first vertex of Z. All prices of routes using one Z passage and its least joint flanks are prices of genuine terminal paths. Let \(H=\max H_{xy}\).

Use the access tree with parameter **this m**. All Z prices dominate its distance, hence the nonexpanding map of AccessTree §4 works on Z. For a fixed \(x\in M\), write \(h_x\) for the pendant length for x on restricting the tree to M. Use half the whole distance at two names. For three or more names one may use the possibly smaller length in the full old tree. In particular \(2h_x\ge m-a\). For a degree-two ordinary contact in F and at least three names one has \(2h_x\ge m-\mu(x)\).

## 2. An actual arm, with no charge for arity

Fix x and put \(H_x^0=\max_{y,z\in M-\{x\},\,y\ne z}H_{yz}\), using zero for an empty list. If \(h_x>1+H_x^0/2\), there is a connected open set U in Z with just two actual contacts x,v in the test, and
\[
       d_U(x,v)\ge h_x-H_x^0/2,\qquad
       P_U(x,v)-d_U(x,v)\le\max_{y\ne x}H_{xy}.                \tag{1}
\]
Every U site keeps its full Z-test star. The same real continuation from v works for **all** these prices. With two labels take \(U=Z\) directly.

For three or more, remove x and in Z with its remaining labels take the return core K on \(M-\{x\}\), the union of those labels and all simple paths between distinct ones. Every such path splits at label visits into proper portions. Each portion has adjusted excess at most \(H_x^0\), so its image lies within \(H_x^0/2\) of its endpoint tree segment. These segments miss the open pendant at x. Every K site is therefore at graph distance at least \(h_x-H_x^0/2\) from x. In particular no ordinary neighbor of x is in K.

Each component off K has exactly one joint in K. For a direct verification, add one formal root adjacent to each remaining label. K with this root is the nonbridge block at the root: after deletion of the root each retained edge lies on a path between two of its neighbors, and conversely those paths close with the root. All remaining labels are in the same block at the root by connectedness of Z. Equivalently, in this block any two distinct core sites can be joined to two different labels by disjoint arms inside the core. An excursion connecting them would therefore be part of K. This is a topology argument only.

Take a component U containing a neighbor of x. Its joint v is ordinary, since Z is connected and K contains ordinary sites. Its only other exterior contact in the original test is x. Every simple x,v transit through U extends by one fixed path in K from v to a first real label y, giving a proper x,y passage. This proves both inequalities: the true maximum minus minimum on one pair does not exceed the greatest price on it minus its tree distance. No return through a second owner is used.

## 3. Explicit finite consequence

Assume the Z test is simple, dyadic-free, of order at most the one-defect cutoff N, and has at most one ordinary site low. Write k for the number of distinct prices in the private arm. Then
\[
                           P_U\le40 k^3.                        \tag{2}
\]
Use [ComponentPrices §2](ComponentPrices.md#2-a-bound-on-the-maximum-with-a-charge-for-every-additional-label) with just the two labels. To check the one-joint qualification, a component off the chosen longest through path with only one contact would have to contain the possible low site. Otherwise adjoining that contact and if necessary pruning it as a leaf gives a forbidden strict smaller graph. Even that exceptional component uses only one contact in the count. The remaining components have the same pendant-tree and one-shorter-powered-passage bounds as there. The graph is used with all interior stars, and no direct contact edge is needed.

Consequently, without any assumed access ratio,
\[
                    \boxed{m-a\le 80(H+1)^3+H+2.}              \tag{3}
\]
Indeed if the arm test fails at x then \(2h_x\le2+H\). Otherwise (1) and (2), with \(k\le H+1\), suffice. The same proof at a degree-two old ordinary contact replaces \(m-a\) by \(m-\mu(x)\) for three or more names. At two names one need only use the direct estimate \(m-\tau_{xy}=d^Z_{xy}\) and the corresponding pair bound. No conclusion about the *location* of an interval of consecutive prices follows from (3).

Using instead the additional written [Astra ordinary linear estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/linear_terminal_unbounded.md) on U with its two contacts (at most three total low sites), the right side of (3) becomes \(O(H+1)\). This version carries that theorem's rail, tripod and tree dependencies. No bound on the number of labels of Z appears in either statement.

## 4. Reuse at a cycle basis

When the full owner boundary is present in a 2-connected graph X supporting an exterior, let s be an upper bound on the cycle lengths generating its cycle space. The two-contact arm of §2 has a true exterior bypass if there is an outside connection of x to a different contact of Z: join it to K, avoiding U. Thus \(d_U\le s-1\), by the nonzero incidence parity at x on the U edges. A short generator of odd parity contains a true U traversal and at least one edge off it. For three or more contacts this gives
\[
                       H_x^0 \ge 2h_x-2(s-1)
\]
if the right side is positive. Indeed failure of the arm hypothesis already gives \(H_x^0\ge 2h_x-2\). This is a statement about high prices **not using x**. Choosing a large s can make it vacuous.

These conclusions do not bound H above. On a real owner with an unbounded detour ratio it is possible that even the first alternative at every leaf has ample slack. A narrow part of the whole list need not be the complete menu through the return core, so §2 cannot simply be applied after discarding all expensive options.
