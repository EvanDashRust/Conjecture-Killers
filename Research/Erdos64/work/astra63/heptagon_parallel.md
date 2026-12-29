# Parallel seams on heptagons

**Theorem.** Every nonempty finite simple cubic graph with a spanning factor of **induced** seven-cycles has a simple cycle of length a power of two. There is no pairwise restriction on the number of seams joining its seven-cycles.

Compare [the heptagon path](heptagon_path.md) and [the chorded case with simple quotient](chorded_heptagons.md). Here we retain the actual sockets used by a blocked extension. An attempted continuation has a second chance because a blocking assignment at the current site need not be compatible with a blocking assignment just one site farther. The [finite check](check_heptagon_parallel.py) imports arithmetic from [the earlier checker](check_chorded_heptagons.py). The [receipt](check_heptagon_parallel.txt) tests the final closed set. This is a computer-assisted argument, without Lean verification.

## Returns to earlier heptagons

Suppose there is no dyadic, where a dyadic is a power of two of size at least four. Use the factor cycles as sites, with sockets numbered around each site modulo seven. The remaining edges, called seams, form a loopless multigraph on the sites and use each physical socket just once. Start with a seam and grow a path of different sites.

At a site the turn from a given incoming seam to either exit at cyclic distance one, two, three gives respective price sets \(A=\{2,7\}, B=\{3,6\}, C=\{4,5\}\), including one outgoing seam. These are independent choices on any circuit with different sites, including a digon. The price on every such circuit misses all dyadics. For h letters write q for the **imbalance**, the number of C minus the number of A. Then the minimum price is \(3h+q\) and the maximum is \(6h-q\).

Impose on the word of internal turns so far and after any contemplated exit the following two requirements.

1. The imbalance of each contiguous segment is at most one.
2. Every eight consecutive letters either have a full interval between their extreme prices, or contain a price interval \([l,u]\) with \(u-2l\ge5\).

Any obtained interval of width at least four extends fully on adding any further turn, since the price gaps are at most five. For \(l\ge3\) and \(u-2l\ge-2\), the interval hits a dyadic.

A return at distance r is an exit to a pivot r steps back along the path. We allow \(r=1\). The suffix circuit uses the forward turn e at the pivot from this new seam to its original departing seam, followed by the last r letters including the attempted exit. It has \(q\le2\). For \(r\ge8\), the **first** eight of those r letters must have a full interval. Otherwise an interval of the second kind, even after paying three in twice-minimum minus maximum for the remaining history suffix and three for the pivot, would hit a dyadic. Hence the whole circuit has a full interval. With D the power just below its minimum, missing \(2D\) requires \(2(3h+q-D)<3q\). Since \(D=3h\) is impossible, we get
\[
                 q=2,\qquad e=C,\qquad D=3h+1=3r+4=4^k.
\]
In particular \(r\ge20\). Call such a return long. Its r letters have imbalance one. A long return cannot use an A exit.

### When another exit also returns

For two different pivots at distances \(r>s\), the middle circuit uses both exits and the original path between the pivots. Its turns are the farther pivot's forward turn, the \(r-s-1\) old turns between them, the nearer pivot's **backward** turn to the original arriving seam, and the mutual distance between the exits at the terminal. Thus \(h'=r-s+2,\ q'\le4\).

If the larger return is long and \(s\ge2\), then \(r-s-1\ge8\). Indeed for \(s\ge8\) the power \(S=3s+4\) satisfies \(S\le D/4\), and otherwise \(s\le7\). The middle circuit contains the full initial eight-letter interval of the long return. For \(2\le s\le7\), \(3h'=D+2-3s\) lies between \(D-19\) and \(D-4\). For \(s\ge8\), \(3h'=D-S+6\). In each case the middle sum contains D, since its interval includes \([3h'+4,6h'-4]\).

Thus in the presence of a long return every other return uses either that same pivot or the predecessor. At the long pivot, both forward turns for a pair of returns have to be at distance three. Those two sockets are adjacent. The digon with the two exit sockets therefore requires them to be at mutual distance three. There are at most two returns there.

For the predecessor the digon test allows only \(A,C\), \(C,A\), or \(B,B\). In particular the two exits of a single type cannot both lead to the predecessor. If they did, their mutual distances there and at the terminal would be \(1,2\), \(2,1\), or \(3,3\), contradicting the same test.

Consider now a nonempty union of complete exit pairs by type, **all** returning. If there is a long return among any of the contemplated exits, the union must consist solely of the B pair. Indeed a whole A pair cannot be covered. The C pair cannot both use the long pivot, since their mutual distance is one. Suppose instead one C exit goes there and the other to the predecessor. The forward turn of the latter at the predecessor is A, at distance one. Write b for the old turn distance there and g for the backward turn distance, so \(g\le b+1\). In the middle circuit we replace the final two turn distances \(b,3\) of the long suffix by \(g,1\), reducing the imbalance by at least one. The middle retains the first eight history letters and has \(3h'=D-1\), so its interval contains D. This excludes the C pair too. A B pair includes a long return only when the old history already had a suffix of imbalance one.

## A finite extension rule with one more step available

Use states \((a,w)\), where a is the maximum imbalance of a suffix including the empty suffix and w is the last seven letters, or the entire shorter history. The empty state is \((0,\varnothing)\). Appending a turn of socket distance d replaces a by \(\max(0,a+d-2)\), rejecting values above one. On reaching eight letters check condition 2 above and then discard the oldest letter. This implements both history conditions.

Form all states reachable this way. Start with all of them in a set U to be reduced by the tests that follow. At **every** state label the terminal's incoming socket zero. Call each of the six other exit sockets *legal* if its letter gives a permitted transition, and *preferred* if in addition the next state is in U. The preferred sockets comprise complete pairs. Compute them even at states outside U.

A state with no preferred exits or with just the B pair and \(a=1\) is called uncertain. At any other state, if all preferred exits return, **all** returning legal exits are short by the preceding argument.

Here is the enumeration of a short pattern. Use any subset of the legal sockets containing all preferred ones. Give each selected socket a pivot distance \(1\le r\le\min(7,|w|+1)\) and a pivot socket p. At the pivot normalize the old outgoing socket to zero and, when present, the incoming socket to its turn distance read from w. This uses reflection. Exclude these occupied sockets. Multiple assignments at one pivot have to use different sockets. Check the exact suffix circuit for each return and the middle circuit for each pair, using a digon with the actual socket distances for equal pivot positions. Keep only patterns for which these sums all miss. This is an upper bound on possible patterns.

Discard uncertain states from U. At another state in U, take **every** such short pattern, including those with more than the preferred sockets. Regard the other legal exits as reaching new sites. One such exit x must pass the following test, or we discard the state.

* Move to the next state by x. This intermediate state need not be in U, but must not be uncertain. At it, form the short patterns for **just its preferred sockets**, as would be necessary if all those sockets returned.
* No such second pattern is compatible with the first. To test compatibility, first forbid reusing any socket of the earlier returns. At the old terminal, normalize with x as outgoing and the original incoming socket at the required positive turn distance. No other old normalization changes. Next check the following additional circuits, requiring that all miss in a compatible pair of patterns.
* Take one return in the first pattern and one in the second which reaches a pivot strictly earlier than the old terminal. Use the connecting edge between the two terminals together with these two return edges and the old path between their two pivots. This is a circuit on distinct sites, a triangle when the pivots coincide. It uses the distance between x and the first return at the old terminal and the new return's distance at the new terminal. Use the earlier pivot's forward and the later pivot's backward turn as before, or the two actual sockets at their common pivot.

Apply these discard tests simultaneously, then repeat with the smaller U to stability. [The program](check_heptagon_parallel.py) begins with 1,596 states and leaves 687, including the empty state. No optimality of U is needed. Run it with assertions enabled and the imported checker in the same directory.

Now at any state in this final U we can extend along a preferred exit if it goes to a new site. Otherwise take exactly the returning legal exits as the first pattern. The test supplies a legal x not among them, so its destination is new. At the next site the preferred exits cannot all return. Otherwise those returns are all short and give a compatible second pattern, since the two actual patterns do not reuse sockets and no actual circuit gives a dyadic. Thus one more move reaches a new site and a state in U. The path can grow indefinitely from its initial seam, contrary to finiteness.

The proof supplies no result here for internal chords in the presence of parallel seams, or for missing sockets.
