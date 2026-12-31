# Alternating position colors and a linear omission obstruction

31 December 2026 UTC. A finite reduction for arbitrary ends in the [two ordered rails](permutation_rungs.md) and a negative test for a stronger proposed selection. There is no degree or cycle hypothesis on the rail-and-rung union.

## 1. Two aligned subfamilies suffice

Call two linear orders aligned when each name has the same rank parity in both, counting anew on the names under consideration. The two parity classes then alternate in each order. Every pair of orders can be partitioned into **two** subfamilies each aligned in its own induced orders.

Indeed, let A be the binary adjacency matrix of the inversion graph and \(d=A\mathbf1\). The system
\[
                       (A+\operatorname{diag}d)x=d
\]
is solvable. Every kernel vector z has \(z^{\mathsf T}(A+\operatorname{diag}d)z=d^{\mathsf T}z=0\) by symmetry and zero diagonal of A. This is the required image condition. Partition by the bits of x. At each vertex the number of neighbors in the opposite part has parity given by d, so each part induces only even degrees. In the inversion graph on an induced part the degree parity is the difference of the two new rank parities, as it counts the symmetric difference of the predecessor sets.

Consequently a linear lower bound on an arbitrary-end simple path for aligned orders would give one for all orders by taking the larger part. Expanding the suppressed intervening rail sections preserves simplicity. If an even aligned order is needed, add a single final name to both orders when the larger part is odd. Extend the rails only at their ends and use one extra rung. Removing the new part from a traversal leaves at most two relevant old paths. The same reduction to even orders holds for the arbitrary-end problem with cyclic rails, as cutting out two formal wrap edges from a simple cycle leaves at most two paths.

## 2. A stronger condition fails

One might require an arbitrary-end path using every name in **at least one** of the two alternating parity classes, permitting the other class to be chosen freely. Even the asymptotic version allowing \(o(n)\) exceptions is false. Moreover an actual linear number of rungs may have to be omitted by every simple path, even without prescribed ends, in these very same examples.

Use the following 16-name packet, P in order from 0 to 15 and Q in order
\[
                  0,7,8,9,10,11,6,1,2,3,4,5,12,15,14,13 .
\]
Each rank has the advertised parity. This packet has two local properties checked by [the elementary enumeration](check_aligned_rung_obstruction.py).

* With every even name selected and an arbitrary subset of the odds, an interior closed circuit is forced at every incoming phase on the two rails.
* With at most one missing name, the same is true, without specifying any mandatory parity.

To see exactly what is enumerated, take a simple path in a larger arrangement in which this is a contiguous packet on each rail, and suppose neither endpoint lies in the packet. Inside the packet retain just the names whose rung is traversed. At each retained contact exactly one of the two neighboring rail portions is used. At every other contact the same state continues through. Thus on each rail there are two possible phases. Either pair consecutive retained names starting with the first or start with the second, leaving the first to go outside the packet. Any unpaired last name goes outside too. The internal paired sections and the selected rungs give a graph on retained names of degree at most two, including the possibility of doubled edges. A component entirely of degree two gives a genuine interior circuit. It cannot occur in a simple path. The check tests all \(2^8\) choices in the first assertion, and 17 choices in the second, each at all four phase combinations. Reversing both orders, with the new P labels again in numerical order, interchanges the required parity.

Concatenate s packets of the first kind and s with both orders reversed, using private single edges for the rungs and keeping the same sequence of packets along both rails. The resulting \(n=32s\) orders are aligned. In each parity class at least \(s-2\) names must be missed, since at most two packets contain a path endpoint. Across the whole family at least \(2(2s-2)\) rungs are missed, so even an unprescribed path uses at most
\[
                              7n/8+4
\]
rungs. The [receipt](check_aligned_rung_obstruction.txt) records the local checks and also tests the two-class reduction through eight names. This construction does not challenge a positive absolute lower coefficient. Its 16-site packets are obstructions only to the indicated stronger goals.
