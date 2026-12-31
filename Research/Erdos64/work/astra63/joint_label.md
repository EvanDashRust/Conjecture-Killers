# Every surviving joint side has a unit switch at a fixed actual label

31 December 2026 UTC. This removes the exceptional trivial-arm alternative in the unit-switch part of [Vivian 596](https://github.com/EvanDashRust/Conjecture-Killers/blob/45ebeaa2/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-596.md) and pays for the number of sides at a single joint. There is no claim that a selected unit pair includes a power or ends at the same label as the power chosen earlier.

## 1. Total loss at a joint

Use the settings and physical power cleaning of the cited pass. Thus \(l=\log_2(2n)\), \(l^4\le t,\ t^{45}\le n\), the original low count is at most \(n/(t^6l^3)\), \(n\le N\), and the original vertex expansion is at least \(1/t\). Write K for the deleted set of \(O(t^{28})\) actual sites. The graph \(J=G-K\) has expansion at least \(1/(2t)\). Use the family of **unmarked** small sides U with **unmarked** joint z obtained in that proof, of total order at least \(n/(t^5l^2)\). All tests below are at n sufficiently large. Each U has order at most \(4t\). It has one or two incidences to K on different interior bases, and one or two to z. The joint is the only exterior J neighbor of U. No joint belongs to any of these sides by connectivity of J and the bound on their orders.

At a fixed z the **sum** of the orders of its attached sides is at most \(2t\). Otherwise take the first partial sum strictly above \(2t\), which is at most \(6t\) and less than half of J. Its outside J boundary consists just of z, contrary to expansion. Thus \(|U|\le2t\) individually.

There are at most **two actual K incidences in total** on the sides at z. Indeed keep their union with all edges at those sides and with z, and identify only their K ends at a single site. There are no duplicates by the cleaning. The order is at most \(2t+2<N\). With three or more such incidences the merged site is full, so the one-defect test applies after pruning z if it is a leaf. A new dyadic would open to a path joining different unmarked bases in J of length \(D-2\) for \(4\le D\le 16t\) a power of two. This path can visit z, but that joint is itself unmarked. Such a path is excluded by the actual cleaning in Pass 596 §1. The same K label at the two ends would give a true old dyadic. This proves the claim and bounds the side multiplicity at one joint by two.

## 2. A switch on every side

Choose the actual K label for the unit switch separately from any power test. With only one distinct K label h use the two-end argument of [Pass 596 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/45ebeaa2/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-596.md). Trim leaves among h,z in the side. Their inward tips cannot coincide by the one-defect comparison, so the [unit theorem](spare_unit.md) applies.

For two distinct K labels let x,w be their different bases in U. If z has only one incident edge into U, let b be its inward tip. **Choose as x a base different from b.** This is always possible. If z has two incidences choose either base. Use only the K incidence at x to its actual label h and all the incidences at z. The degree conditions and the possible final trimming are independent of whether this label appeared in a power test.

After removing the h lead and the unused incidence at w, x still has degree at least two and w is at worst one spare. At two incidences z is already a suitable terminal. At one, remove its lead to b. If \(b\ne w\) the roots x,b now have degree at least two and only w can be an extra bivalent. If \(b=w\) and w is still of degree at least two, it itself is a valid second root. Otherwise w has become a leaf. Prune it and use its unique neighbor r as the second terminal. The case \(r=x\) would give a nonempty smaller one-defect graph with only x potentially low, pruning x once more if a leaf. There must still be a site besides x since x lost only h and w from its originally full star. At \(r\ne x\) both roots have degree at least two and every other star is full. The unit theorem gives the switch in all cases. Restore the true removed leads in order. Both prices then run from the same h to the same z through U.

## 3. Common targets

The joint order bound gives at least \(n/(2t^6 l^2)\) different joints. Choose one of their sides each and fix the label and lower price a of a unit switch from §2. Each price is at most \(2t+1\), so there are \(O(t|K|)\) types. One actual h and one a support
\[
                        \Omega(n/(t^{35} l^2))
\]
distinct joints. Every simple path between two of those joints in J must avoid the interiors of **all** these sides. Thus for every dyadic D it avoids the positive lengths among
\[
                        D-2a,\quad D-2a-1,\quad D-2a-2.
\]
The same set of joints may carry power-price information with a different labeling. This proof does not add two independently chosen labels at a single joint. It permits grouping the unit prices without first selecting the powered K incidence.

The [finite checks](check_joint_label.py) and [receipt](check_joint_label.txt) test the choice at coincident tips and the bound on union size. They concern local bookkeeping and do not certify the one-defect theorem.
