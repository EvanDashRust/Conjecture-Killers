# A return within eleven steps of the actual joint

Use the [arbitrary-access tree theorem](free_failure_tree.md) including its full embedded setting. For a sparse cut C containing the losses let \(T=A-C\), and let D be the return core on T in \(X-C\). Take distinct sites \(x_i\) of D with pairwise disjoint paths \(R_i\) from different \(a_i\in T\), meeting T only at the start, and at each \(x_i\) one hanging component \(V_i\) outside D in \(X-C\). All its exits are to \(x_i\) and C. No cost bound on \(R_i\) or \(V_i\) is imposed. We give a written consequence of the new tree theorem, using the earlier marked-path theorem.

## What survives after another cut

For **any** further set \(Q\subseteq D\) of \(o(m)\) sites let \(D'\) be the return core for \(C'=C\cup Q\). Discard the \(o(m)\) rails hitting Q. On each remaining rail let \(x'_i\) be its last site in \(D'\), possibly its start. Apart from \(o(m)\) exceptions, the suffix from \(x'_i\) to \(x_i\) has length at most ten. If it is nonempty every edge on it is a bridge of the new hanging component with its entrance restored.

Indeed \(D'\subseteq D-Q\), and an excursion outside \(D'\) cannot return at a different site. Thus the prefix is entirely in \(D'\). If \(x'_i\ne x_i\), the rest of the rail together with \(V_i\) is in one component at \(x'_i\) hanging off \(D'\). Different such joints have different components. As in [the earlier logarithmic-depth proof](one_exit_frontier.md#moving-a-mark-to-logarithmic-depth-without-an-initial-change), every block traversed by the suffix fails. The descending open component at that block includes \(x_i,V_i\) and has edges to at least two distinct original C labels by host connectivity. It also has an edge to Q, or an old T path through \(x_i\) could not leave it twice. In detail, the open component contains no A site, since it is off \(D'\) and avoids \(C'\). An old T path there avoids C and a second visit to the entrance, hence needs another exit. The three different labels exclude a successful fold by the one-defect comparison.

The prefixes are private approaches to the new joints irrespective of their prices. Apply the arbitrary-access theorem at \(C'\). This gives the assertion on the suffix. The quantifier is for each chosen cut or cut sequence. No single list of exceptional rails is asserted to work simultaneously for all cuts.

## A packing of marked returns

Suppose there are \(\Omega(m)\) such rails with lengths \(\ell_i\ge12\). On each choose any one mark at distance \(r_i\) from its source along the rail, with
\[
                       1\le r_i\le\ell_i-11.
\]
Then there are \(\Omega(m)\) vertex-disjoint paths with two distinct ends in T in D meeting these marks. Otherwise the [marked-path theorem and trimming](long_access_cut.md) give a further cut Q of size \(o(m)\) hitting all such paths. No intact marked site can be in \(D'\), so the conclusion for the suffix is impossible.

In particular choose \(r_i=\ell_i-11\) everywhere. Pair paths by the [first foreign rail construction](long_access_cut.md#a-large-packing-meeting-s). This yields \(\Omega(m)\) pairwise vertex-disjoint T ears internally outside T. Each has an assigned original owner with its a site as one end and its **mark in the interior**. The entire assigned rail is disjoint from other retained ears. From \(x_i\) follow its last eleven edges backwards up to a first hit of the assigned ear, possibly starting at a hit. This is an internal site because all these rail vertices are off T. This additional link has length at most eleven and the resulting enlarged ear supports are disjoint. Each still misses every old \(V_j\).

If the assigned component is already a successful W, the spare can now be reached from the main ear at a cost of at most twelve with only the spare in the module. If a different body hangs there, all its first-hit arms remain available as alternatives after appending this bounded additional link. At both ends of a fixed main ear the two resulting prices to a chosen label sum to at least its length. For on-A labels the two passages are separately genuine A-ears. In this construction the main traversal itself need not have any change of price.

For an optional lower bound, start with a system of rails minimizing total length among disjoint approaches to the prescribed joints with those prescribed starts and pairing. Each rail prefix is shortest among paths with those endpoints avoiding the other rails and all T sites other than its own start. The portion of the owner's new ear from its start to the mark has just these avoidance properties, so its length is at least \(\ell_i-11\). This statement uses the minimizing system's lengths. One cannot assume previous lower bounds on arbitrarily chosen rails persist after reminimization.
