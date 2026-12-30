# A mixed polygon factor from length 1566

30 December 2026 UTC. Take a finite nonempty family of disjoint polygons of arbitrary integer lengths in \([2m,3m]\) for a common integer \(m\ge783\), and a matching covering their vertices between different polygons, at most one edge per pair. There is a physical dyadic cycle. Unused edges do not matter. This finite theorem allows unrestricted intermixing of even and odd lengths and uses no order comparison.

## 1. Two separate turn histories

Use a parameter r below with \(3(m-2r)\ge C=\lfloor3m/2\rfloor+2\). Arriving in an n-cycle take either direction to an exit at shorter distance
\[
                  \lfloor n/2\rfloor-g,\quad m-2r\le g\le m-1 .
\]
The prices including one departing matching edge are \(n/2+1\) plus or minus g for even n, and plus or minus \(g+1/2\) for odd n. Thus every letter has two distinct exits. On a simple quotient path impose the following rules on the subsequences of turns of each kind, ignoring intervening turns of the other kind.

* Every r or fewer consecutive even-polygon letters are distinct. Each full r-block has an odd g.
* Every \(r+1\) or fewer consecutive odd-polygon letters are distinct.

At least r letters are permitted at any arrival. When the previous \(r-1\) even-polygon turns all used even values of g, the r odd values of g are permitted. Otherwise use the distinctness count. There are at least \(2r\) exits leading to different neighbors.

The arithmetic verified below gives the following forcing rule for a simple quotient circuit with a consecutive run of assigned turns as above and up to three other turns. If the run contains r even polygons or \(r+1\) odd ones, then a dyadic occurs unless **all** polygons are even and its physical parity is odd.

Follow a longest such path. All \(2r\) candidate exits are blocked by earlier polygons. Write H for the number of path sites strictly between a blocker and the terminal. The H are distinct positive integers. A suffix circuit has \(H+1\) assigned turns including the candidate, and one arbitrary pivot. At \(H\ge2r-1\) the rule applies by counting, so all those suffixes are purely even with odd physical parity. Some such H exists. Every shorter suffix then uses only even polygons as well. Thus every blocker at \(H\ge r-1\) has odd parity. Any two of those give an even circuit through their two pivots and the terminal by the [common edge parity rule](even_center.md#3-two-classes-at-a-blocked-terminal). Its assigned interior has length equal to the H difference minus one. The rule therefore makes all these differences at most r, giving at most \(r+1\) such exits plus \(r-2\) earlier ones. This is impossible.

## 2. Required arithmetic

Take r consecutive even-subsequence gains or \(r+1\) consecutive odd-subsequence gains. We construct a price interval centered on the sum of their polygon centers, with radius u satisfying
\[
                        u\ge2m,\qquad 3u\ge(r+9)C .
\]
Its lattice is step two for an even block and step one for an odd block. Once built, appending a turn by either sign increases the radius by its gain by overlap, except in changing the even block to step one at the first odd polygon. Then the two translates occupy complementary parities, so take their intersection of ranges. This loses at most \(3m/2\) in radius. One may append every even turn before this change. Each other assigned turn pays for its center by three times its gain. Thus the final radius times three covers the entire center. In the switch to step one, the loss in three times the radius is at most \(9m/2\le3C\), the first odd polygon costs at most C in center, and the three arbitrary turns cost at most \(3C\). The initial slack is at least \(8C\) even for a starting block of \(r+1\) turns. The radius remaining after that first odd turn still exceeds every individual gain. The interval reaches a doubling, enough for a dyadic in the stated cases. All choices are private on a simple quotient circuit.

We invoke the elementary pair and index moves in [long even polygons §§3–4](long_even_factors.md) and [odd polygons §3](uniform_odd_factors.md), giving the parameters explicitly. Put \(l=m-2r\).

When two neighboring g values occur, first take them as one pair, with width \(w=1\) in differences. After i pairs let \(v=\min(w+1,2r-1)\). Choose \(1\le u'\le v\) with
\[
             r-2i>u'\lfloor 2r/(u'+v)\rfloor+\min(u',2r\bmod(u'+v)).
\]
Take a further pair of difference between \(u'\) and v by the cited pair test, and increase w by \(u'\). Stop at \(w\ge r+2i\). Put \(a=r-2i\). In the odd case discard one unpaired gain for now, leaving a. The odd case always has neighbors by pigeonhole.

For \(0\le h\) and \(2(h+1)\le a\) use the checks
\[
       m-a+h(h+1-a)\le w+1,\qquad
       2m-2a+1+(h+2)(h+1)/2-h(2a-h-1)/2\le w+1 .
\]
These are the joining tests in the cited proofs for unit-spaced even-block gains and doubled odd-block gains \(2g+1\) respectively. In the first case subset sums of g give a step-two price interval of radius their central width. In the second, subset sums of \(2g+1\) give a unit-step price interval of radius half their central width. With \(H=h+1\) a lower bound for both radii is
\[
                     w+(a-2H)l+a(a-1)/2-H(H-1).
\]
Indeed each pair contributes its difference and the remaining middle gains dominate the middle entries of \(l,\ldots,l+a-1\). Restore the discarded odd gain by overlap.

Without neighbors, the r even-block gains are at most two progressions of step two. Remove an odd end gain e and keep a progression of size \(A=\lfloor r/2\rfloor\). For even j with \(2\le j<A/2\) require
\[
            m-(j+2)A+j^2+2j+2\le0.
\]
This is half the upper bound on the gap from j to \(j+2\) in §4 there. With \(J=j+1\) the progression and e therefore supply a full subset-sum interval of width at least
\[
                 (A-2J)l+A(A-1)-2J(J-1)-(m-1).
\]
Require this at least \(2m\). After absorbing the other gains the radius is at least \(r(m-r-1)-2(j+2)m\), since the two endpoint losses were at most \((j+2)m\) each.

## 3. Parameter check

The [integer checker](check_mixed_even_odd_bank.py) verifies both radius requirements for \(783\le m<2400\). For \(m\ge2400\) set \(r=\lfloor m/6\rfloor\). As in the large case of [long even polygons §3](long_even_factors.md), the pair procedure with \(u'=\lceil v/4\rceil\) stops by \(\lfloor r/10\rfloor\) pairs. Thus \(a\ge .8r\). Use \(h=18,\ j=14\). Substitution of \(6r\le m\le6r+5,\ l\ge4r,\ A\ge(r-1)/2\) verifies the inequalities for \(r\ge400\). In particular the neighboring bound is at least \((.8r-38)4r+.8r(.8r-1)/2-342\), exceeding \((r+9)(9r+9)/3\). The [receipt](check_mixed_even_odd_bank.txt) concerns arithmetic only.
