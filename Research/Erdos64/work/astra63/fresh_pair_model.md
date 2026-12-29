# What fresh serial comparisons can still miss on a plain binary tree

29 December 2026 UTC. This is a **numerical model** extending [plain palette](plain_palette.md). It does not give physical examples or counterexamples. We include arbitrary fresh pair tests since the distinction between a required match and a prescribed length on either individual menu is particularly important for the unrestricted ascent.

## 1. The tests

For arbitrarily large h there are integer menus at all vertices v of a complete ordered binary tree of height h. With \(A_v\) at v and x,y its two children,
\[
           A_v=(2+A_x)\cup(2+A_y),\qquad
                 (4+A_x+A_y)\cap\{4,8,16,\dots\}=\varnothing .
\]
Both individual branches \(2+A_x,2+A_y\) offer a power. All node prices are between \(\Omega(h)\) and \(h\,2^{O(\sqrt{\log h})}\). Each node menu has gap \(O(h)\), positive lower density relative to its maximum, a consecutive pair and a diverging ratio of maximum to minimum. Its diameter and cardinality can be large while a specific odd offset at a power does the work of a required test.

Take any \(m\ge1\) node menus with repetitions allowed, and any \(k\ge0\) actual ordinary donor menus of maxima at most \(J=\lfloor h/\log_2(2h)\rfloor\), with repetitions. We assume the charged margin and the [explicit endpoint loss](route_trim.md#an-explicit-interval-loss) on such donors. For **every** \(0\le u\le m+k+1\) integral, the sum of all the menus plus u contains a dyadic. In particular the following hold in the same model.

* Every node offers a power, a power minus one and a power minus two.
* Every two nodes offer a pair price at a dyadic less any given seam cost 0, 1, 2 or 3.
* The comparison holds for any number of node menus in a single fresh ring, including every number of actual unit joins and up to one extra seam unit for a bivalent. The statement is about the entire attainable integer sum. No graph operation is carried out.

## 2. Assigning complementary markers

The next construction supplies a common dyadic in \(A_v+A_w\) for every two nodes, also with a prescribed outgoing branch at **one** node in place of its whole menu. It cannot always work for two prescribed branches since the two outgoing branches at one node must avoid every dyadic.

Use a power of two \(d=2^l\) between \(16(2+\log_2 h)\) and \(32(2+\log_2 h)\). Make \(d^4\) types. A type has a first and a second half each of d different labels, with the labels of all types distinct. Within a half at each type mark one fixed label as compatible with itself. For two distinct types and for **each** of the four choices of one half at each, designate one pair of compatible labels from those halves. There are no other compatibilities.

We may choose these designations so that for any set U of at most \(2d\) labels with at most \(3d/4\) in any one half, there are more than \(2l\) types having no label in U and no compatibility to any label in U. Indeed choose the designated pair uniformly and independently for each pair of types and halves. For fixed U and a type Q missed by U, the probability of no compatibility to U is
\[
             \prod_{H}(1-|U\cap H|/d)^2\ \ge\ e^{-16},
\]
where H ranges over halves of the represented types. Here \(\log(1-x)\ge -4x\) in natural logarithms for \(0\le x\le3/4\). These tests are independent over Q since only pairs from a missed to a represented type matter. For fixed U the probability of at most \(2l\) successes is at most \((d^4)^{2l}(1-e^{-16})^{d^4-2d-2l}\), by declaring an arbitrary \(2l\) candidates exempt. The number of possible U is \(\exp(O(d\log d))\). A union bound proves the assertion for large d.

Assign a type to each vertex, in order of depth. At a node each label of the first half has a designated witness leaf below the left child, and each of the second half below the right child. After that first edge the next l edges for the d labels on one side use all possible binary words, bijectively. Take one right edge next, followed by only left edges. Truncate the instructions at the leaf layer, using the vertex itself at a leaf.

At v of depth t, form a set U as follows. For each ancestor w of depth \(i=t-2r\), \(r\ge1\), include every label at w whose designated route to its leaf follows the route toward v for exactly r edges and then departs. We assign to v a type disjoint from U and with no compatibility to U, also disallowing the types of its most recent \(2l\) ancestors.

To check availability, for \(r\le l\) the contribution from the ancestor at \(t-2r\) is \(d/2^r\). The first branch is prescribed and r of the word bits are specified. These ancestors all have distinct types by the last condition. For \(r=l+1\) there is at most one contribution. For \(r\ge l+2\) there is at most one, and only if the path toward v has consecutive right edges, in the list of right turns, at depths \(t-2r+l+2\) and \(t-r+1\). Two contributing indices \(l+2\le r<s\) require
\[
                   t-s+1\le t-2r+l+2,
          \qquad s-(l+1)\ge2(r-(l+1)).
\]
Consequently the total from \(r>l\) is at most \(2+\log_2 h\). The whole set has size at most \(2d\) and no one half contributes more than \(d/2+2+\log_2 h<3d/4\). This justifies the assignment at every vertex.

## 3. Choosing the prices

Let \(W_0\) be the first power at least \(1024h\). Put \(T=\lceil C_1 h\rceil\) where \(C_1\) is a sufficiently large fixed constant, in particular \(T>10W_0\). Let W be the first power strictly above \(64(T+W_0)\). Make the following entries at the leaves, always taking unions. Every request for a given price at an ancestor of depth i means that price **minus** \(2(h-i)\) in its assigned leaf. At higher nodes always take the exact union of the child menus shifted by two.

1. Use the [adaptive ordinary requests](plain_palette.md#3-an-adaptive-labeling-matching-the-quadratic-exponent), including one power request at each leaf. Use consecutive powers starting at \(8W\). Give the root only an additional price equal to a separate power minus two by a request to just one leaf. The next two unused powers give the [odd entries](plain_palette.md#4-simultaneous-numerical-tests-for-small-donors) at every leaf, using all odd offsets through \(T+2h\), segregated by residue one or three modulo four. Thus at every node **every odd offset from one through T** occurs below one of these powers. Let P be the greatest power so far.
2. Number all compatible label pairs, including self-pairs, by distinct positive integers j through \(O(d^8)\). Put \(z_j=(2j+1)W\). Use the first power D above \(64(P+\max z_j)\). At **each node** carrying the two labels of a self-pair, or a label from a designated pair of distinct labels, assign the following prices to that label. In a distinct pair orient one label first, arbitrarily but consistently. A self-pair uses both assignments on its sole label. Give the first label \(D+z_j\), the second \(D-z_j\) and all \(D-z_j-r\) for odd \(1\le r\le T\). Follow the designated witness of Section 2 for each such request.
3. At every leaf give all even prices of residue in \([3W_0/16,7W_0/16]\) modulo \(W_0\), using every multiple part \(W_0,2W_0,\ldots,2D-W_0\). Also give all **odd** prices in this same band but only at the one multiple part \(V=W_0\lceil2T/W_0\rceil\).

This gives the asserted sizes and gaps. In particular the even entries contribute positive absolute density and the entries at V supply a consecutive pair. The smallest available modular price on any node or outgoing branch is at most \(19W_0/16+2h<3000h\), and all prices are at least \(3W_0/16\). We have \(D\le h\,2^{O(\sqrt{\log h})}\) by the number of ordinary labels and the polynomial number of types in d. All prices are below \(2D\).

### Sibling tests

Take two different outgoing branches at a vertex of depth s and use any leaf below each for one of its prices. Every pair price is greater than \(W_0\).

* Two basic entries of item 1 obey the tests in Sections 2 to 4 of [the palette argument](plain_palette.md). The special power minus two was assigned on just one leaf, hence cannot be tested against itself in this calculation. Distinct basic powers are too far from a dyadic sum for the errors of size at most \(T+2h+2\) per entry.
* For a marker from item 2 paired with a basic entry, the only possible nearby dyadic is D. But every \(z_j\) differs from every basic power by at least W, more than all the error terms. For two markers the only possible nearby dyadic is \(2D\), requiring the same index j with opposite signs since unequal shifts differ by at least \(2W\). Neither odd variant on the negative side works by parity.
* For opposite signs and no odd shift at the same j, let the two requests originate at depths i and k. The sum would be \(2D+2(i+k-2s)\). If \(i=k=s\), the requests come from two halves of the type of this one node, which have no compatibility. If \(i<s<k\) (interchanging if necessary) and \(i+k=2s\), the witness for the first label diverges from the path to the second node exactly \(s-i\) steps below the first node. That label was therefore in U when the second type was assigned. The required compatibility is impossible.

* For a pair of modular entries the residue modulo \(W_0\) lies between \(3W_0/8\) and \(7W_0/8+4h\), strictly excluding zero. A modular entry with an even basic or marker request likewise misses residue zero, since that request is a multiple of \(W_0\) up to a signed error of at most \(2h+2\). Even and odd prices cannot pair. For an odd modular entry with an odd basic entry, the contribution at V more than covers the subtracted offset, so the sum is strictly above the basic power and below the next one. For an odd modular entry with an odd marker, \(V+W_0+4h<z_j\) puts the sum strictly below D and above \(D/2\).

This completes the physical-form sibling exclusions for the numerical menus. They concern one pair of prices on one split. Choices in different tests need not be realized together.

## 4. The fresh matches

Write \(\mathcal A\) for a node menu or a prescribed outgoing branch there. A node and any \(\mathcal A\) at a second node have a pair summing to \(2D\). Indeed for distinct types take the designated compatible pair from the appropriate halves, and for equal types use a common half and its self-pair. This works even for two copies of the same node. Using a variant of the negative marker on that pair instead gives any odd offset from one through T.

With just one node and no donors, the costs 0,1 and 2 work by the ordinary power, the odd test and the incoming two-lead branch power, using the special request for the root. With two node menus and no donors the preceding paragraph covers 0,1 and 3. For cost two, one of the two menus when taken with two more units is a prescribed branch of its parent, unless both menus are the root. In the latter case take the same power minus one twice.

For arbitrary nonempty donors let B be their summed maxima. At their individual maxima through J the endpoint loss of their sum is at most \(C_2h\), with fixed \(C_2\). Choose a sufficiently large absolute \(C_3\) depending on this constant and the charged margin \(\gamma\). When \(B>C_3mh\), take one cheap modular entry on each of the m nodes. The entire fixed cost, including u, is at most \(3000mh+m+k+1\). The resulting interval has excess at least
\[
                     \gamma B+k-3000mh-m-k-1-3C_2h>0 .
\]
This gives the dyadic. Hence take \(B\le C_3 mh\) below. Let \(C_1\) exceed \(100(C_3+3001)\).

For \(m\le4\) with donors, hold cheap modular entries at all but \(\min(2,m)\) nodes. Add u and the donor menus. Every possible total is at most \(3000mh+2B+m+1<T\), and some total is odd because a donor has a consecutive pair. Use that odd offset at the one remaining node or on the pair of nodes as already shown.

We are left with \(m\ge5\) with or without donors, and \(m=3,4\) without donors. Fix any one donor price per donor and include u in this fixed cost X. Use only the modular entries in the m node menus. Each node adds a shift \(2j_i\) to its leaf entries with \(0\le j_i\le h\). If X is odd use the odd band at V in one of the nodes. Use the even bands in all others. The sum of the m chosen residue bands before the shifts gives all integers of the prescribed parity in the real interval
\[
                      [3mW_0/16+1,\ 7mW_0/16-1].
\]
For \(m\ge5\) this has length greater than \(W_0\), so we can cancel \(X+2\sum j_i\) modulo \(W_0\). For \(m=3,4\) with \(X=u\le m+1\) we can do so by using residue sum precisely \(W_0-X-2\sum j_i\), in the indicated range.

The price sum now ranges through consecutive multiples of \(W_0\). The smallest is at most
\[
                     X+2mh+2mW_0+V=O(mT),
\]
using \(X\le2B+m+1\). The largest is at least \((m-1)D\), more than twice that smallest value for large h, since \(D/T\to\infty\) by the palette size chosen in Section 3. All powers in this interval are multiples of \(W_0\). This completes the comparison.

## Scope

The marker pairs are only inserted length choices. No ordinary body is asserted to have these spectra. In particular we have not imposed every comparison on exposed **parts** of a leaf. The example shows the limitation of using integer-set tests from serial comparisons as the only added input to a pure binary argument.

[Finite controls](check_fresh_pair_model.py) and [receipt](check_fresh_pair_model.txt) exercise the marker arithmetic, divergence rule, subset sizes and residue tests. The existence of the type table for sufficiently large d is a probabilistic proof.
