# A large rotation forces a cyclic normal subgroup

31 December 2026 UTC. This criterion applies to simple undirected Cayley graphs of **arbitrary finite groups**. It uses polygon turns in just one parity class. This avoids collisions from a reflection stabilizer, and it allows an auxiliary directed seam system with two different edges at a single socket. The argument is independent of comparisons at a minimum.

## 1. Statement

Use an inverse-closed generating set without identity and of size at least three. Choose one of two rotation systems.

* Take a noninvolution generator x of order k. Let \(H=R=\langle x\rangle\).
* Take distinct involutory generators a,b, with \(k=2\operatorname{ord}(ab)\), and let \(H=\langle a,b\rangle,\ R=\langle ab\rangle\).

Take any further generator y outside H and put
\[
 h=|R\cap y H y^{-1}|,\qquad
 M=\begin{cases}k/2&k\text{ even},\\ k&k\text{ odd}.\end{cases}
\]
Then **each** of the following conditions suffices for a physical dyadic cycle.

1. \(M\ge969\) and \(h\le2\).
2. \(M\ge3200\) and \(h\le\sqrt{k}/50\).

Thus in the indicated size ranges, avoidance forces a nontrivial cyclic normal subgroup in \(\langle H,y\rangle\). In the second range it forces one of order greater than \(\sqrt k/50\), provided that quantity is at least two. Indeed if \(h>2\) then \(R\cap yHy^{-1}\) is the unique subgroup of R of its order. Conjugating by \(y^{-1}\) puts a generator of it inside H, hence inside R because all members of \(H-R\) are involutions. Thus y normalizes this very subgroup. H also normalizes it, since R is normal in H. This argument imposes no involution requirement on y.

In particular in a cubic Cayley graph of a finite nonabelian simple group, dyadic avoidance would require all noninvolution generators to have even order below 1938 or odd order below 969, and the product of any two distinct involutory generators to have order below 969. The same single-generator restriction holds for a generating set consisting of two inverse pairs of noninvolutions. In these cases \(\langle H,y\rangle\) is the whole group and an outside generator exists, since H is cyclic or dihedral.

## 2. An exit count

Each left coset of H is a k-cycle using the chosen rotation system. In the two-involution case the rotation subgroup has index two, and the edges alternating a,b give the polygon. If the two involutions commute, k is four and no theorem is needed. Use the y edges as directed exits. Two contacts \(g u,g v\), \(u,v\in H\), lead into the same polygon if and only if \(u^{-1}v\in y H y^{-1}\). In the two-involution case, for two positions of the same parity \(u^{-1}v\) is a rotation. Hence among exits at the same parity of polygon indices, different contacts separated by cyclic distance less than \(k/h\) always lead to distinct polygons. This holds for all contact pairs in the single-generator case.

Choose r so \(8r<M\), with the additional inequality \(8r<k/h\) for even k or \(4r<k/h\) for odd k. On even polygons permit the first \(2r\) positive distances d with \(M-d\) odd. On odd polygons permit distances 1 through \(2r\). At either parity label a distance by its **odd** gain
\[
           g=M-d\quad(k\text{ even}),\qquad
           g=M-2d\quad(k\text{ odd}).
\]
These form \(2r\) consecutive odd integers in \([M-4r,M-1]\). Each passage has prices \(A\pm g\) with \(A=M+1\) in the even case. In the odd case use **twice the physical price**, giving \(A=M+2\). Each price includes one departing seam.

Follow a simple path of polygons by directed y exits, requiring every at most r successive internal gains to be distinct. At a terminal at least \(r+1\) distances remain eligible, each with two sockets. On even polygons all these positions have a common parity, and their pairwise distances are at most \(8r\). On odd ones the bound is \(4r\). Thus all \(2r+2\) targets are distinct. At most one is the predecessor. This leaves at least \(2r+1\) opportunities regardless of whether the backward y edge would itself have been permitted.

## 3. Why the path continues

For any r distinct gains let T be their sum. We verify below that their subset sums contain all integers in a central interval \([l,T-l]\) whose width W satisfies
\[
                      W\ge M,\qquad 3W\ge(r+3)(M+2).             \tag{1}
\]
Consequently the prices of these r turns contain a step-two interval centered at \(r A\) of radius W. Every further assigned gain extends the radius by its full amount by overlap on this lattice, contributing at least its center to three times the radius. An arbitrary corner can be taken at the shorter arc only, at cost at most \(M+2\) in the chosen units. This includes the case where two different seams use the very same contact, so the turn consists of a single site and the charge is just the seam. Thus at most three arbitrary corners are allowed in (1). If the resulting price is even, the interval reaches a doubling on the correct parity and gives a power. In the odd-polygon case this is automatic in doubled units. Actual cycles here visit at least \(r\ge6\) different polygons, so their physical dyadics are at least four.

Take a longest admissible path. A blocked exit to an earlier site has index j equal to the number of polygon sites strictly between that site and the terminal. These are distinct positive indices. At \(j\ge r-1\) the suffix has \(j+1\) assigned turns with one arbitrary pivot at the far end. Thus all such closures would need odd physical parity on even polygons. Two of them with index difference at least \(r+1\) make a circuit through their two pivots and the terminal with at least r intervening assigned turns. This circuit is even by adding the two suffix parities, using the seam sign rule of [the even argument](even_center.md#3-two-classes-at-a-blocked-terminal). A coincident contact contributes zero to turn parity as required. Traveling a directed seam backwards in this test is allowed in the physical undirected graph. The three unknown corners are precisely the two pivots and the terminal. All other turns retain their two actual options. This contradicts (1).

Hence at most \(r-2\) short indices and \(r+1\) other indices can be blocked, too few. This proves the exit criterion conditional on (1).

## 4. Centered intervals

Put \(D=M-4r\). When there are two neighboring odd gains (difference two), apply [the pair test in the long even proof](long_even_factors.md#3-two-neighboring-gains-are-present) to their indices in the list of \(2r\) consecutive odds. Starting with one reserved pair and width \(i=w=1\), while \(w<r+2i\) take \(v=\min(w+1,2r-1)\) and any \(1\le u\le v\) satisfying
\[
                 r-2i>u\lfloor 2r/(u+v)\rfloor
                                   +\min(u,2r\bmod(u+v)).
\]
Another disjoint pair of index difference between u and v is available. Increment i by one and w by u. As in that proof, choosing one member of each pair yields a step-two progression of width at least \(2w\) in odd-gain sums, centered at half their total. There remain \(a=r-2i\) distinct odd gains. With \(J=q+1,\ 2J\le a\) check
\[
                   M-(q+2)a+q^2+2q+2\le w+1 .
\]
This is [the odd cardinality join](uniform_odd_factors.md#3-an-integer-argument-for-kge241), using the upper list ending at \(M-1\) with gaps two. At each remaining cardinality the index moves work since gaps are at most \(2(2r-a+1)\le2(w+1)\). For that upper list the sum of the least \(q+2\) minus the sum of the largest q, divided by two, is the left side displayed here. The convexity and symmetry argument there joins the two parity classes to give central width
\[
                    W\ge 2w+(a-2J)D+a(a-1)-2J(J-1).             \tag{2}
\]

If no neighbors occur, the selected indices form at most two progressions of difference two, since there is at most one unit of slack after accounting for all the gaps. Keep one progression of \(a=\lceil r/2\rceil\) entries, cutting a longer one if needed. Its gains have gap four. The j-element sums fill one congruence class modulo four from the sum \(\sigma_j\) of the j smallest to the sum \(\tau_j\) of the j largest. The classes cycle through all four as j increases. With \(J=q+3,\ 2J\le a\) require
\[
                    M-(q+4)a+q^2+4q+9\le1.
\]
This bounds \((\sigma_{q+4}-\tau_q)/4\) above by one using the upper list ending at \(M-1\) in steps of four. The same convexity and symmetry give overlap or adjacency within each class from cardinalities q to \(a-q\). Thus all integers from \(\sigma_J\) through \(\tau_{a-J}\) occur. Require their interval width to be at least M by the sufficient inequality
\[
                (a-2J)D+2a(a-1)-4J(J-1)\ge M .
\]
All remaining gains can be added independently without gaps. The total gain is at least \(rD+2r(r-1)\) and the loss at either end is at most JM. Hence use
\[
                             W\ge rD+2r(r-1)-2JM .               \tag{3}
\]

## 5. Sizes

The [integer checker](check_cayley_exits.py) verifies those conditions, including (1), with \(8r<M\) for all \(969\le M\le2560\). See the [receipt](check_cayley_exits.txt).

For \(r\ge320\), \(8r<M\le r^2/32\), the pair procedure stops with \(a\ge .8r\) by the [large case of the same pair test](long_even_factors.md#3-two-neighboring-gains-are-present), which uses only r and the index range in reaching that stopping time. For the neighboring case use \(q=\lfloor r/9\rfloor\). Indeed \((q+2)(a-q)\ge (r/9)(.8r-r/9)>M+2\). In (2), \(a-2J\ge .57r\) and \(a(a-1)-2J(J-1)\ge .60r^2\). These give (1) already at \(M=8r\) and the inequalities improve with M. In the other case take \(q=\lfloor r/8\rfloor\). Then \((q+4)(a-q)\ge 3r^2/64>M+9\). The width before adding remaining gains exceeds M by \(a-2J\ge r/4-6\) and \(D>M/2\), with the other terms nonnegative. Finally (3) is at least \((3r/4-6)M-2r^2-2r\), giving (1).

For criterion 1 in §1 use \(r=\lfloor(M-1)/8\rfloor\) beyond the finite table. Here \(M\le 8r+8\le r^2/32\). For criterion 2 use \(r=\lceil\sqrt{32M}\rceil\), which gives \(8r<M\) from \(M=3200\). The distance bound \(8r\) for even k or \(4r\) for odd k is strictly below \(50\sqrt k\). Thus all required inequalities hold. The argument concerns true polygon cycles and does not supply a bound on groups having only short generator orders.
