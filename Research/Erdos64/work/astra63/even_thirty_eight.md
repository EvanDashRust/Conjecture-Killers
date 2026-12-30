# Uniform 38-cycles by joining two intervals at the terminal

30 December 2026 UTC. This is a finite computer-assisted result with the path construction and joint physical realizations proved in writing. It has no minimum-order assumption.

**Theorem.** Suppose a nonempty finite family of disjoint 38-cycles has a matching between different cycles covering every vertex, with at most one matching edge between any pair of cycles. Then the graph contains a simple dyadic cycle.

## 1. The two classes are almost consecutive

Use the [even polygon argument](even_center.md) with \(k=38,m=19,a=20,r=9,D=[1,16]\). Take distinct distances in every nine-term assigned window. Since exactly eight allowed gains are odd, this ensures at least one odd gain per window. Begin the rule with eight fictitious different distances if necessary, counting only physical angles in price tests. Thus there are sixteen candidate exits at every step.

Every nine-subset has symmetric width at least 51. For nine assigned turns and one arbitrary corner the even case always gives a dyadic by the exact [one-corner check](even_core.md#1-the-allowed-r-subsets). In particular exclude index eight in E. The [checker](check_even_thirty_eight.py) gives the following necessary lists of possible exceptions by the radius calculation.
\[
  E=[1,7]\cup\{16,17,36\},\qquad
  \Delta=[1,9]\cup[15,18]\cup[35,37]\cup[74,75].
\]
All intervals are integral. Even blocker indices belong to E and all positive differences in each parity class belong to \(\Delta\). Direct subset tests give at most seven even blockers and at most ten odd blockers. Any six even blockers have indices within \([1,7]\). When there are at least nine odd blockers they have span at most nine, by normalizing the first index to zero.

Suppose all exits are blocked. Thus there are at least six even and nine odd blockers. The odd interval of the path between the earliest and latest odd pivots has q internal assigned turns, where \(q=7\) or 8. If \(q=7\) there are exactly nine odd blockers, so all seven even indices occur. If only six even indices occur then the ten odd indices have to be consecutive. In either case every even blocker index is smaller than every odd blocker index. Thus the interval between any two even pivots and the odd interval are **vertex-disjoint**. The same holds for the entire path from any even pivot to the predecessor of the terminal.

## 2. Joining through the terminal

With the odd interval use both of its closing seams. With an even interval take its two closing seams, allowing one of them to be the actual incoming path edge at the terminal when using a full even suffix. In that latter case the predecessor turn retains its assigned angle. There are four distinct contacts around the terminal 38-cycle. Of the two pairings made of disjoint arcs between consecutive contacts at least one joins the two path intervals to a single circuit. The other sites have no repeated visits. The total cost t of the two terminal arcs including their outgoing seam charges satisfies \(4\le t\le38\). No independent long-arc choice at those visits is assumed.

The combined physical circuit is even. Its matching-edge parity labels from [the even path proof](even_center.md#3-two-classes-at-a-blocked-terminal) sum to the sum modulo two of its two constituent returns. The return of two odd exits is even, and that of two even exits or a single even suffix is even too. Pairing the four terminal sockets differently preserves this parity. All the other turn choices therefore contribute independently on a single even circuit.

The checker stores all sums of the known angles, each d adding either \(d+1\) or \(39-d\). To test a simple even return with c further arbitrary angles, add \(20c\) and both signs of some integer \(0\le j\le18\), requiring both signs to work. Indeed the c further signed gains can be balanced by opposing their partial sum one by one and then negated together. Here and below a successful avoidance test requires even parity and absence of every dyadic.

For a joined circuit also add t. Thus as a necessary test one may try one extra cost from 4 through 38 on top of the \(20c\) shift. If \(c>0\) allow instead that both extra costs 3 and 39 work. Indeed both \(t-j,t+j\) must work. At least one belongs to \([4,38]\) unless these are precisely 3 and 39, since their separation is at most 36. This tests a superset of the possible angular configurations.

## 3. Testing the extreme odd interval

Let S be the set of q assigned angles of the odd interval. Its two pivot angles are temporarily unknown. Require the simple return with those two and one terminal angle. There are at least six out of seven consecutive even indices. Thus there is a pair of adjacent even indices, giving a joined test with S and four unknown pivots. There are at least three pairs at distance two, or five if all seven indices are present. Each adds one internal assigned angle to this test. Those extra angles at different positions are distinct by the nine-term rule.

Next fix both odd pivot angles and call the enlarged list T. Require the simple return with one unknown terminal angle. Let A be the set of possible angles for one pivot in a joined test with two adjacent even indices, using T and leaving the other pivot arbitrary. Every three consecutive even indices impose the following condition on the assigned angle at the middle site.

* Its two pivot angles, using either side of the path together with the closing socket, both belong to A. Thus the assigned angle is the circular distance to zero of a sum or difference of two members of A.
* Its assigned angle itself extends T in a joined test with two arbitrary further pivots, using the two outer even sites.

Let R be the set of allowed distances meeting both requirements. The number of such middle sites is at least two, or five if all seven even indices occur. Again the assigned angles there must be different. These tests exclude all \(q=8\) cases.

## 4. Seven internal turns

There remain 31 candidate choices for S and the unordered pair of odd pivot angles when \(q=7\). Write \(w_1,\ldots,w_7\) for the assigned angles read backwards from the terminal, starting at its predecessor. They are distinct members of D. The pivot of index i is the site of \(w_{i+1}\), so \(w_3,\ldots,w_7\) must belong to R.

For each \(j=1,\ldots,7\) require the entire prefix \(w_1,\ldots,w_j\) to pass the joined test with T and one further arbitrary pivot. It must pass the simple return test too, with a terminal angle from D outside the prefix and one arbitrary pivot. For each \(1\le i<j\le7\), test the intervening angles \(w_{i+2},\ldots,w_j\) together with T and two arbitrary pivots. An empty interval here is legitimate.

Finally give each even pivot j its actual forward angle \(f_j\), using the outgoing path edge towards the terminal. Require the full even suffix with that pivot to satisfy its simple return test at some terminal angle outside all seven assigned angles. Also require its joined test with T, now without any unknown pivots. For \(j>1\) require \(f_j\in A\). For \(j<7\) the backward angle \(b_j\) is the nonzero circular distance to zero of \(f_j+w_{j+1}\) or \(f_j-w_{j+1}\) and it belongs to A. The index-seven backward angle is never used.

Require every intervening interval for \(i<j\) to pass the joined test with the fixed angles \(b_i,f_j\). None survives. These conditions allow the terminal costs to vary between tests, and even allow different suffixes to ask for the same exit. The impossibility therefore also applies to the actual simultaneous configuration.

The [receipt](check_even_thirty_eight.txt) gives the finite counts. Run the checker under Python 3.10 or later with assertions enabled. The obstruction to blocking all exits extends the path indefinitely, contradicting finiteness.
