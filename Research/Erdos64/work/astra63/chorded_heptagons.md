# Heptagon factors with arbitrary residual chords

**Theorem.** Suppose a finite nonempty simple cubic graph has a spanning factor of seven-cycles. Between any two distinct cycles of the factor there is at most one edge. Then the graph has a simple cycle whose length is a power of two. Seams internal to a heptagon are allowed.

This extends the cubic case of [the ordinary heptagon argument](heptagon_path.md). We do not assume girth seven or rule out nearby triangles. The proof uses the [finite turn check](check_chorded_heptagons.py), with its [receipt](check_chorded_heptagons.txt), and an argument eliminating all sufficiently long returns.

## A path in the site graph

Suppose no dyadic occurs, where dyadics here have size at least four. Call the heptagons sites and their matching edges to other sites seams. The site graph is simple. All sockets are numbered cyclically modulo seven. An internal chord must have distance two, since distance three closes a square. Two disjoint chords must span disjoint triangles. In the only other case their starts are consecutive in the common cyclic orientation and they make a square. Thus there are at most two chords, with the two-chord possibility \(02,35\) up to relabeling. Call a site ordinary with zero or one chord and special with two.

A turn price counts the chosen internal passage and one outgoing seam. On a simple site circuit any independent choices add to a physical simple cycle length. Use the following letters.

| Letter | Price set | Socket distance |
|---|---|---:|
| A | 2,7 | 1 |
| B | 3,6 | 2 |
| C | 4,5 | 3 |
| F | 2,6,7 | 1 |
| G | 3,5,6 | 2 |
| J | 3,4,6,7 | 2 |
| E | 3,4,5,6,7 | 2 |

The first three are always available at the indicated distances. For an ordinary site with chord \(02\) also use F on \(34,45,56\), G on \(35,46\), J on \(13,16\). The special site's sockets are \(1,4,6\), giving E on \(16,46\) and the interval \([4,7]\) on \(14\). The finite check uses all simple paths to verify these choices. At a special site with any arrival we can always take an E exit. E is recorded as J when saving a path history. The full E is available during any of the fresh continuations below.

For a word of h letters, let q be the sum of the socket distances minus \(2h\), its **imbalance**. Its minimum price is \(3h+q\), and its maximum is \(6h-q+b\) with \(b\ge0\). Each E contributes one to b. All individual gaps are at most five. An interval \([l,u]\) of width at least four in a partial sum can therefore be extended with all remaining terms through their extremes without gaps. If \(u-2l\ge-2\) and \(l\ge3\), the interval already contains a dyadic.

Begin with any seam from an ordinary site. Follow through fresh special sites by E until reaching an ordinary site. A first repetition, including a return to the initial site, is impossible while the internal turns are all E. A pivot of any turn type and at least one E give a full interval with maximum at least twice the minimum minus two. By the same argument a graph with only special sites is impossible. Thus we have a simple path between different ordinary sites. Its history comprises only the old internal turns. It initially consists of zero or more copies of J.

Keep extending from an ordinary terminal. For each allowed exit try to go to the next ordinary site, using only E at fresh special sites. If an unvisited ordinary site is reached, save the new terminal turn and one J per special site. The finite rule permits appending J at all times. Otherwise stop at the first old site reached, whether ordinary or special. Repeating a fresh special site, or returning to the terminal itself, would again make a circuit with only E turns apart from one pivot. A stopped exit is called a return. It gives a simple suffix circuit, with the new part using k fresh special sites for some \(k\ge0\).

Different attempted exits have disjoint fresh interiors in the absence of a dyadic. Otherwise stop two at a common special site minimizing the sum of the two travel distances. The two initial paths meet only there and at the terminal. The meeting site offers at least \([4,7]\), the terminal at least one of A, B, C, and any intervening sites give E. These sums always hit. For zero, one or two intervening E's this follows respectively by eight, sixteen, sixteen. With three or more the interval inequality applies. These arguments concern only the actual initial segments, not an independent use of two overlapping paths.

## Required history conditions

We will use histories with the following properties, imposed also after a proposed exit letter.

* Every contiguous part has imbalance at most one.
* Every six consecutive letters either have a full sum interval between their extremes, or have an interval \([l,u]\) of width at least four with \(u-2l\ge5\).

A return hits a pivot r steps back on the existing path, \(r\ge1\). If \(k=0\), then \(r\ge2\) by simplicity of the site graph. The suffix circuit consists of a pivot turn between the new arrival and the previous outgoing seam, the last r letters including the new exit, and \(k\) copies of E. We can use the plain A, B or C price at the pivot even if it has chords. The circuit has \(h=r+1+k\) and \(q\le2\).

If \(r\ge6\), the first six of those r letters must have a full interval in a missed circuit. Indeed an interval of the second kind has sufficient excess when the remaining segment of the history and the pivot each cost at most three in twice-minimum minus maximum. Hence the whole circuit sum is full. When \(k>0\), E alone makes the interval full.

In any such full miss one must have
\[
                 q=2,\quad b\le3,\quad
                 D=3h+1=3(r+k)+4 \text{ a power of four}.           \tag{1}
\]
Indeed writing D for the power just below the minimum, \(2(3h+q-D)<3q-b\). The cases \(q=1\) and \(q=2\) with the shortfall \(3h+q-D\) equal to two both require \(D=3h\), impossible. This leaves (1). In particular the pivot distance must be three, the r letters have imbalance one, and \(k\le3\).

## Two returns

The pivots must be different. If coincident, use the circuit made of the two fresh portions. With \(k,k'\) fresh sites respectively, \(k+k'\ge1\) since direct parallel edges are absent. This circuit is full because of E. The two endpoint distances are at most three each, so (1) gives distance three at both ends and \(k+k'=3\) by \(3(k+k'+2)+1\) being a power of four. If both are positive, each forward turn at the pivot was also at distance three by (1), impossible for all three pairs of sockets there. Otherwise one return uses three E's, and the direct return must have forward distance one. Indeed the other two distances between these three sockets are both three. Equation (1) for the augmented return gives \(3r+13\) a power of four, so \(r=1\) or \(r\ge17\). But a direct return needs \(r\ge2\), and then its full interval and forward distance one contradict (1).

Suppose the farther pivot is r steps back and the nearer s, \(r>s\). Write k and j for the respective numbers of fresh sites. Use the middle circuit, with
\[
                        h'=r-s+2+k+j .
\]
It traverses both fresh portions, one turn at the terminal between the two departures, the forward turn at the farther pivot, the backward turn at the nearer pivot to its **earlier** seam on the path and the \(r-s-1\) old turns strictly between the pivots. Its imbalance is at most four. All physical choices are on different sites.

We show \(r<6\). Otherwise put \(D=3(r+k)+4\ge64\) by (1). If \(s\ge6\), then \(S=3(s+j)+4\) is another power of four. Since \(j\le3\) it cannot exceed D. At equality \(r-s=j-k\), so \(j\ge1\) and \(h'=2+2j\) is four, six or eight. The middle interval is full by E. At four sites the imbalance is at most three, since \(j=1,\ k=0,\ r-s=1\). It hits sixteen. At six or eight it hits 32 using the imbalance bound four.

In all remaining cases \(r-s-1\ge6\). For \(s\ge6\) this follows from \(S\le D/4\), and otherwise from \(r\ge17\). Thus the middle contains the first six history terms from the farther return, so has a full interval. It includes \([3h'+4,6h'-4]\).

* If \(s\ge6\), then \(3h'=D-S+6+6j\). Since \(64\le S\le D/4\), the interval contains D.
* If \(s\le5,\ j=0\), then \(s\ge2\) and \(3h'=D+2-3s\), giving D.
* If \(s\le5,\ j>0\), (1) gives \(s+j=4\). Now \(3h'=D-10+6j\). This gives D at \(j=1\) and \(2D\) at \(j=2,3\).

This proves that when there are at least two returns, each has \(1\le r\le5\), with \(r\ge2\) if direct and \(r+k=4\) otherwise.

## Finite rule for extending at ordinary sites

Use states \((a,w)\), where a is the maximum imbalance of a suffix of the history including the empty suffix, and w is the last five letters or the entire shorter history. Start at \((0,\varnothing)\). To append a letter X replace a by
\[
           a'=\max(0,a+\operatorname{distance}(X)-2).
\]
Reject if \(a'>1\). On reaching six letters of \(wX\), impose the six-letter test above and drop the first letter. This ensures both required history conditions by induction.

Enumerate reachable states using these transitions with the six letters \(A,B,C,F,G,J\). Iteratively remove any state where appending J is impossible or leaves the current set. Also remove it if for any ordinary site and incoming socket the following test fails. The ordinary arrivals up to symmetry are a bare site at 0 and the once-chorded site \(02\) at \(1,3,4\).

Take all exits for which the prescribed letter leads to a state in the current set. Use F,G,J where listed above, and A,B,C otherwise. Fail with no exit. For one exit, fail if the new suffix maximum is one and the new letter contributes at most three to b in (1). This is a conservative allowance for a long return at the sole exit since (1) requires both conditions. In every other case a simultaneous obstruction requires all listed exits to return at short distances.

For every listed exit enumerate short returns with \(r\le |w|+1\) and the above bounds. Try all pivot forward sockets relative to its old outgoing socket zero, excluding the existing incoming socket if present. By reflection that incoming socket can be taken at the old turn distance, read off from the history. Use only the ordinary arc prices A,B,C at that pivot. Keep only returns without a suffix hit. Fail if there exists a simultaneous assignment of kept returns to all exits with different pivot distances and **no** hit on any middle circuit. In the middle use the mutual distance of the actual terminal exits and the backward distance at the nearer pivot, computed from its proposed forward socket and old incoming socket. Only A,B,C are necessary at these turns too.

The [control](check_chorded_heptagons.py) carries out these tests. The surviving closed set has 6,127 states including the empty history. Thus at an ordinary terminal the available exits cannot all return. Advancing to a new ordinary terminal saves an allowed transition and any number of further J transitions, still in the closed set. Starting from the earlier initial path and continuing gives a contradiction to finiteness.

This is a written argument with an essential finite calculation. It does not treat arbitrary parallel seams or missing sockets in the chorded case. No Lean replay is asserted.
