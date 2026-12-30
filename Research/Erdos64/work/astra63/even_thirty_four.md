# Uniform 34-cycles by four-contact interval tests

30 December 2026 UTC. This is a finite computer-assisted proof.

**Theorem.** A nonempty finite family of disjoint 34-cycles with a perfect matching across the cycles, at most one edge per pair of cycles, gives a simple physical dyadic cycle.

## 1. Rank patterns

Use the [even factor proof](even_center.md) with \(k=34,m=17,a=18,r=8,D=[1,14]\). Use distinct distances in every eight consecutive assignments. This ensures some odd gain since only seven gains are even. One may start with a fictitious history of seven distinct letters for choosing exits only. There are fourteen eligible exits. Every eight-set has symmetric width at least 36. Under the assumption that no dyadic occurs, the [checker](check_even_thirty_four.py) obtains
\[
         E=[1,6]\cup[8,9]\cup[18,20],\qquad
         \Delta=[1,10]\cup[18,20]\cup[39,41]
\]
with integer intervals. Assume all fourteen exits are blocked. The even and odd classes then have at most eight and eleven indices respectively by the positive-difference test.

Adjoin index zero in the even class for one additional link, the actual edge entering the terminal polygon from its predecessor. Its individual return would be a backtrack, so we do not test it alone. Its contribution in a parity sum is zero, and together with any one earlier exit it gives the ordinary suffix. In any four indices of even total parity take the two disjoint sections of the path between successive pairs in index order. Use their four links to the terminal, including its incoming edge if index zero is used. As in [the joined interval test](even_thirty_eight.md#2-joining-through-the-terminal), there are two disjoint terminal arcs which make one simple physical circuit. Its parity is the sum of the four bits even if the two sections individually pair up unlike colors. This follows by taking the symmetric difference of the suffix circuits on the matching edges. The labels at the terminal contribute the sum of the four socket bits irrespective of their pairing.

Take such indices \(i<j<l<h\). There are two runs of assigned internal distances with lengths
\[
                 p=j-i-1+[i=0],\qquad q=h-l-1 ,
\]
where the bracket is one if the condition holds, else zero. The number of other nonterminal turns is \(c=4-[i=0]\). Indeed when the entering link is used the predecessor has its assigned turn still. All terminal arcs and outgoing seam charges together cost between 4 and 34.

Put \(\psi(x)=52\lfloor x/8\rfloor+\sum_{g=3}^{2+(x\bmod8)}g\), with an empty sum zero. This is a lower bound on the gains of x consecutive assignments. When \(\max(p,q)\ge8\) the two sections, with their arbitrary nonterminal turns, supply a guaranteed symmetric radius
\[
        36+\psi(\max(p,q)-8)+\psi(\min(p,q))
\]
by taking an end block of eight in the longer run. Their center before the terminal charge is \(18(p+q+c)\). Thus if the distance from \(18(p+q+c)+19\) to a dyadic, plus 15, is at most the displayed radius, **every** possible terminal charge gives a hit. The total price has even parity by the choice of indices.

Enumerate the even subsets of E with pairwise differences in \(\Delta\), adding zero for the entering link. Enumerate the odd sets normalized by subtracting their minimum, giving zero and a subset of \(\Delta\) with the same difference rule. Keep fourteen actual blockers in total, and test all positive translations of the odd set up to one more than the largest even index, requiring no collision. This last translation represents every larger one, since then all even indices come first and each selected path section lies within one color. Even in a test using all four indices of one color the lengths are invariant.

Of 10,685 index patterns, fourteen survive the radius tests. All even indices are before all odd indices, all positive even indices lie in \([1,6]\), and there are at least five such indices. Between the extreme odd pivots the number s of assigned internal angles is six or seven. When s is six every index from one through six is even.

## 2. Angle sets and prefix tests

Call S the set of s distinct distances in that odd section. Write \(w_1,\ldots,w_z\) for the assigned angles read backwards from the terminal to the largest even index z. These are all distinct as \(z\le6\). The two sections have disjoint sites by §1. Angles can agree in different sections.

Use the [balanced signs test](even_core.md#1-the-allowed-r-subsets) for a simple even circuit with unknown corners. For an ordinary test with c unknown angles, add \(18c\) and both signs of some j from zero through sixteen to the known prices, asking that both choices be even and avoid all dyadics. For a joined test with c unknown nonterminal angles, add \(18c\) and one total terminal shift from 4 through 34, or else require that both 3 and 35 work. Indeed with any actual terminal charge in \([4,34]\), the two balanced shifts differ by at most 32. At least one lies in that interval unless they are 3 and 35. These are necessary conditions for avoidance.

The [checker](check_even_thirty_four.py) uses the following tests.

* Require the ordinary test on S with three unknown turns. Require also the joined test on S with four unknown turns from combining it with adjacent even indices. At least one such pair exists.
* For each even index j require the ordinary test on its full length-j prefix with a terminal angle in D outside the whole length-z prefix and one further unknown pivot. The terminal choice follows the seven preceding distinctness exclusions. Also require the joined test with S and this prefix, leaving three unknown corners.
* For any two positive even indices \(i<j\) require the joined test with S and \(w_{i+2},\ldots,w_j\), leaving four unknown turns. The list between those pivots can be empty. When \(j=i+2\) this supplies one of several different extra distances, a convenient initial filter.

Across the eight remaining choices of s and of the even index set, all surviving assignments have **every distance in S and in the length-z prefix odd**. The tests used here do not need to fix one set of simultaneous angular endpoint choices.

## 3. The final contradiction

At any interior even pivot its two angles between the closing edge and the two directions of the old path cannot both be odd when its original assigned angle is odd. Indeed on an even polygon these two angle parities sum to the original one.

For \(s=7\), S must be all the odd values in D. In the joined test with two consecutive even indices no one of the four pivots can have even distance. The checker tries each even distance as fixed and leaves the other three arbitrary. At least three consecutive even indices occur, so the middle one must use two odd pivot angles across the consecutive-pair tests. Its old angle is odd as well, impossible.

For \(s=6\) use pivot three. The full even suffix of index three joined to the odd section has three assigned odd angles beyond S and leaves three unknown pivots. No one of the three can have even distance. In particular pivot three uses odd distance towards the terminal. Now join the odd section with the interval between indices three and six. It has two extra assigned odd angles \(w_5,w_6\), and no one of its four pivots can have even distance. Thus pivot three uses odd distance away from the terminal too. The checker verifies both local tests for arbitrary choices of the indicated odd sets and a fixed even angle. Again this contradicts the old angle \(w_4\) being odd.

Thus the simple quotient path can always extend, impossible indefinitely. The [receipt](check_even_thirty_four.txt) gives the arithmetic and enumeration counts. Use Python 3.10 or later with assertions enabled. The graph argument is written.
