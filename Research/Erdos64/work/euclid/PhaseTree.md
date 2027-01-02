# A physical near-twin tree with exact power witnesses and many missing stars

2 January 2027 UTC. **Unconditional construction, Level 4.** This falsifies the proposed impossibility of the repeated binary **price tests alone** in a strong form. It is a genuine graph family. It fails the ordinary open-star and minimum-order hypotheses. No assertion is made of a counterexample at minimum degree three.

## 1. What holds simultaneously

There are simple 2-connected graphs of girth five with every degree two or three, no path on three consecutive degree-two sites, and **no cycle of power-of-two length**. Each has an actual tree of two-contact subgraphs with the following features at a common scale \(Q\to\infty\).

* There are \(\Theta(Q)\) full binary levels, each fork using two actual unit leads on each alternative. Successive forks may have intervening networks. All fork and immediate child maxima lie between Q and \(1.05Q\). The graph has order \(\exp(\Theta(Q))\), circumference \(\Theta(Q)\) and longest free path length \(\Theta(Q^2)\).
* At every fork the two alternatives have price sets with symmetric difference **exactly ten**. One has the power \(Q/2\), the other Q, with no other powers. Each has the whole five-price interval centered on its power. The two paths at any two chosen opposite prices are independently usable in a simple cycle. No power occurs in their sum. The individual fork bodies, the main child bodies and the internal parallel decisions specified below also have all three prices \(P-2,P-1,P\) at some power P.
* Throughout these specified bodies the true terminal minimum is \(O(\sqrt Q)\). The actual prices have maximum gap \(O(\sqrt Q)\) including zero, a positive linear count, linearly many starts of every fixed run in every fixed positive prefix, and longest interval width \(\Theta(\sqrt Q)\). There are \(\Omega(Q)\) genuinely missing prices in runs of length \(\Omega(\sqrt Q)\). All ancestor positions and child choices come from this very same finite graph. In particular the reflected holes of [TwinMenus](TwinMenus.md) are possible in this setting.

The point is to give even the competing power witnesses and the interval tests simultaneously with true edge lengths. Each downward move uses private open supports. The construction has a **positive proportion** of bivalents, so it does not meet the full input to the ordinary comparison. Some of the small pieces are equal-price hexagons. Those cannot serve as full ordinary bodies.

## 2. The pieces

Take b a power of two at least 256, \(h=b^2,\ Q=64h,\ R=Q/4,\ a=3b/8,\ w=b/32\). Write \(k=\log_2(Q/b)\) and
\[
         A=\bigcup_{j=0}^{2^k-1}[jb+a,jb+a+w]_{\mathbb Z},
          \qquad J(p)=[p-2,p+2]_{\mathbb Z}.
\]
Use as successive heights 0 and all integers i in \([1,h]\) divisible by eight with \(i\bmod b\le b/64\). Differences between heights are at least eight and at most b. There are \((h/b)(1+\lfloor b/512\rfloor)\) positive heights. The construction also works with the smaller finite controls \(b=128,\ h=128,256\) used in [the receipt](check_phase_tree.txt), with Q and k adjusted by the same formulas.

A fixed length t can be realized with one edge at each port. When \(t>4\) use a lead of length one, or two if t is divisible by four, then a hexagon between opposite sites, and recurse on the remaining length after subtracting the lead and three. The final path has length at most three when starting with \(t\ne4\). Each hexagon offers only the price three. All ordinary fixed lengths in the construction avoid four. For the long ones this follows from the displayed parameters and the size of the initial padding below. In particular the rail length from one height to the preceding one is their difference minus two, at least six.

For a list of r positive changes and desired minimum d, use a chain of r independent choices. A change of one uses paths of lengths two and three, a five-cycle. A change m divisible by b uses a direct edge and a fixed network of length \(1+m\) as above. After each choice use a unit edge, including the last choice. Start with a fixed length \(d-2r-j\) where j is the number of unit changes. Thus the minimum is d and all subset sums of the changes are available above it. Every internal cycle is a five-cycle, a hexagon, or has price \(m+2\), which is not dyadic for \(m=b2^i\) here. These elementary networks have just one incidence at either exterior pole.

For \(A-c,\ c\in\{0,6\}\), use d equal to \(a-c\), w unit changes and the k changes \(b,2b,\ldots,2^{k-1}b\). The initial fixed length is at least five since \(a-6\ge 2(k+w)+w+5\) in our range. For a desired \(J(p)\) use d equal to \(p-2\) and four unit changes. Again the initial padding exceeds four. Each elementary choice has contacts of degree three after the leads and joins. In the fixed networks each nonterminal hexagon contact also has degree three. The internal degree-two strings have at most two sites.

## 3. Exact recursive specification

A parallel combination always uses fresh interiors sharing just the two indicated terminals. A wrapper of cost \(2d\) means adding a separate fixed network of cost d on each side. It creates new exterior ports. In the formulas below the same notation denotes a network and its actual set of transit prices. A plus constant is such a wrapper, and a union at a decision is a parallel combination.

At height zero take two alternatives
\[
                              B_0=A\cup J(Q).
\]
At height i with previous height j and gap \(g=i-j\) take **one fresh copy of the following for each** \(P\in\{Q/2,Q\}\):
\[
\begin{split}
 E&=(A-6)\cup J(R-2),\\
 D_i&=(E+2)\cup(B_j+2g-4),\\
 C_{i,P}&=J(P-2)\cup(D_i+2).
\end{split}
\]
Finally form
\[
                B_i=(C_{i,Q/2}+2)\cup(C_{i,Q}+2).              \tag{1}
\]
The two E alternatives, the high alternatives at C, and the two initial alternatives at \(B_0\) are the elementary pieces of §2. Every other union uses the indicated positive wrappers, with \(g-2\) on each side between D and the previous B. Thus the two poles of each decision have degree two there, and degree three when used inside a larger network. The root has bivalent ports whose neighbors are trivalent. It follows that the degree-two induced graph has components of order at most two, and all other sites are trivalent. Each edge lies on a path between its network's two terminals. The full root is 2-connected since a parallel combination of two such internally disjoint branches remains connected on deletion of one site. In the interior of a branch each surviving site still reaches at least one of its ends, which are linked by the other branch.

In coordinates at \(B_i\), the two alternatives in (1) are exactly
\[
                A\ \cup\ J(R+4)\ \cup\ (B_j+2g)\ \cup\ J(P).   \tag{2}
\]
These formulas enumerate all simple terminal paths, by series addition and the choice of one parallel branch. They give the full intersection, not just reference traversals.

## 4. Verifying every cycle

A cycle in series lies within a term. At a parallel decision it lies in one branch or uses one true passage of each. The latter is the only remaining test in addition to §2.

Call the A-derived prices low, even when the actual integer is large. In (2) each low is an element of A translated by \(2(i-l)\) for a height \(l\le i\), including zero. Each high is a power \(p\in\{R,Q/2,Q\}\) translated by \(2(i-l)+e\) where \(-2\le e\le2\) for the two large powers and \(2\le e\le6\) for R. At level zero only Q occurs as a high. Costs at C, D and E are the corresponding B contributions reduced by two, four and six respectively.

At every tested cross sum a low contribution has residue modulo b in \([3b/8-b/32-6,\,3b/8+b/32+b/32]\). A high has a representative residue in \([-b/32-8,\,b/32+6]\). Thus a low plus a high cannot be zero modulo b and is larger than b. Two lows have sum strictly between \(b/2\) and b in the sum of those residue representatives, even at b equal to 128. Hence no two lows can sum to a power either. This last strict lower endpoint matters when the sum is smaller than the modulus.

Two different high powers cannot give a dyadic. Their unshifted sum lies strictly between the larger and twice the larger, at distance at least \(R=16h\) from both ends. The two shifts together have absolute value at most \(4h+16\). For equal high powers p only \(2p\) is possible, so check the total shift.

* At B, equal R contributions have positive shifts, and the two direct large powers are different. Any earlier large contribution has shift at least \(2g-2\), so together with any current one it is positive.
* At C the direct power is P with shift at least \(-4\). Any equal one on the other side came from the preceding B or earlier, so has shift at least \(2g-4\). The sum is positive.
* At D the direct power from E is R with shift at least \(-2\). An equal one in the previous B branch has shift at least \(2g-2\), again giving a positive sum.
* At E and \(B_0\) one branch has only low prices.

This exhausts the physical cycles. The long shifts in (2) never reach the next dyadic above twice an equal power. There is a five-cycle and no shorter cycle in these graphs.

## 5. Size, agreement and the failure of promotion

At each B fork both arms contain the common terms of (2). None of these has a value in either \(J(Q/2)\) or \(J(Q)\). The A residues avoid both, and all earlier equal-scale high prices are shifted by at least \(2g-2\). Different scales are separated by the bounds of §4. The two sets therefore differ at exactly ten integers. Their unique powers are as claimed. At E the high option gives \(R-2,R-1,R\), at D the same three occur at its E option, and at C the high alternative gives \(P-2,P-1,P\). The B statement follows directly from (2). These properties do not imply all possible minimality comparisons, for example at the elementary chains.

The B maximum at i is \(Q+2+2i\) by induction, and the immediate C maximum is \(Q+2i\). In each B,C,D,E menu a fixed translate of A supplies the run and count lower bounds and controls gaps up to Q. Above Q the contributions from \(J(Q)\) at earlier heights have successive gaps \(O(b)\), since the height gaps are through b. For E the maximum is already through Q. To check the **upper** bound on consecutive width, use just the residues in §4. The union misses, for instance, every integer with residue in \([b/2,3b/4]\). This gives long omissions at all intervening periods. At \(h=b^2\), \(b=\Theta(\sqrt Q)\).

The total order is exponential in Q, because the current B uses two disjoint copies of the previous B, with \(O(Q)\) additional sites at each decision and \(\Theta(Q)\) levels. The elementary choices occupy \(O(Q)\) sites by summing the geometric changes and their fixed networks. There are \(\Omega(Q)\) bivalents even just in each bottom A network, from the hexagons of its largest change. Thus a positive fraction of all sites are bivalent. Any cycle at a parallel decision costs \(O(Q)\), and the top crossing attains \(\Omega(Q)\). A simple path of length \(\Omega(Q^2)\) is obtained by crossing a rival at maximum at every B before entering the next chosen child and continuing by a single lead on that side through C and D. The disjoint sibling interiors and distinct leads make this path simple. Conversely a shortest connection between the endpoints of any simple path has length at most the circumference by 2-connectivity. Splitting the path at successive visits to this connection gives the square of the circumference as an upper bound.

This supplies real binary alternatives at one scale, narrow relative gaps, the exact symmetric-difference budget and strong power comparisons without a forbidden cycle. It leaves open the demand that even the **elementary** pieces be admissible at their own scale. In particular an equal-price hexagon with opposite ports would violate the ordinary unit conclusion if its internal stars were full. One cannot promote this example by declaring the long paths to be full slots.

## 6. Reproduction and rejected version

Run the commands in [ComputationalChecks](ComputationalChecks.md#physical-price-example). [phase_verify.py](phase_verify.py) reads only the undirected edges and two prescribed ports 0,1. It suppresses degree-two sites by actual sums, testing every power against opposite prices before uniting parallel options. The contracted edge interiors are disjoint by induction. All series joins meet at the eliminated vertex and all parallel joins have the same two distinct endpoints. A reduction to one edge after eliminating all other sites therefore accounts for every simple cycle and all true through prices. Suppression here is bookkeeping, with no dyadic test on a single logical edge.

The first proposed phase \(a=b/4\) fails. At a fork both current A choices at minimum sum to \(b/2\). The negative control at \(b=128\) exhibits 64. The implementation and proof use \(3b/8\), and the final network uses five-cycles for the unit options. See [the full receipt](check_phase_tree.txt).
