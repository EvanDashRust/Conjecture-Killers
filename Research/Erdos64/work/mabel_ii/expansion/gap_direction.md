# Detecting a lower-end price gap by one cycle-space direction

1 January 2027 UTC. This is an elementary graph lemma at arbitrary degrees. It gives a local order test in a [series receiver](ring_receivers.md) without assuming the entire maximum price is comparable to the tested gap.

## 1. Finite statement

Let X be a connected simple unweighted graph with distinct terminals x,y. Suppose a and b are consecutive attainable simple x,y path lengths with \(a<b\). Put \(g=b-a\). Let \(\Lambda\) be the least length threshold at which the simple cycles span the binary cycle space. Then
\[
 \boxed{\displaystyle
     2\lfloor b/2\rfloor-2\max(0,a-2)>a
                    \quad\Longrightarrow\quad
                          \Lambda\ge g+2 .}                       \tag{1}
\]
In particular \(b\ge3a+2\) suffices. Integer edge prices can be used by keeping the physical subdivisions.

Take a path P of price b and use coordinates \(0,\ldots,b\) on it. Let a proper P-ear between coordinates i and j with \(i<j\) have price h. If \(h<j-i\), replace just this interval. Since the path price decreases and there are no prices between a and b, we obtain
\[
                      i+(b-j)+h\le a .                          \tag{2}
\]
In particular both endpoints of every such shortcut are within \(a-1\) of one of the two extremes.

Let v be the site at \(i_*=\lfloor b/2\rfloor\). Every path from either end to v has length at least \(i_*-\max(0,a-2)\). Read its successive P visits. Ordinary steps pay the absolute difference of their coordinates. If any shortcut occurs, after the **last** one there is still coordinate distance at least \(i_*-(a-1)\), and the shortcut itself costs at least one. Without a shortcut the cost is at least \(i_*\). This proves the assertion without supposing that the P visits are ordered. Consequently, under the left side of (1), no x,y path of length at most a contains v. This conclusion would not follow just by looking inside the central induced interval of P.

## 2. Propagating the lower prices

Call an edge available if it occurs on a simple x,y path of price at most a. Every cycle of length at most \(g+1\) meeting an available edge consists entirely of available edges. Indeed take a witnessing path. Any missing designated cycle edge is on a section between consecutive path contacts along the cycle. Such contacts exist and are distinct by the common edge. Replace the indicated portion of the path by this section missing the old path internally. The new path is simple and its length increases by at most \(g-1\), since the section has at most g edges and replaces at least one edge. It still has length below b, hence at most a.

A mixed simple cycle always exists. Choose an unavailable edge on P at v. The surrounding segment between two consecutive visits to a fixed price-a path lies on a mixed simple cycle with that path. There is an adjacent color change on this mixed cycle. Test parity on the available incidences at that site. The mixed cycle gives a nonzero value. Every cycle of length at most \(g+1\) gives zero by the propagation just proved. This proves (1), also when every edge of P is unavailable.

## 3. Physical scale

Under [the short generator bound](ratio_frames.md#2-a-short-generator-protects-a-point-even-after-restricting-the-graph) in a dyadic-free 2-connected graph X of order \(w\le 2N\) with z low sites we obtain
\[
               b\le 3a+1+C\big(z+w^{1/q}\log^{p/q}(2w)\big),     \tag{3}
\]
where \(p=1/(1-\delta),\ q=1+p>2\) with the cited uniform inputs. In particular a gap of size at least L with \(b>3a+1\) and \(z=o(L)\) costs
\[
                              w\gtrsim L^q/\log^p(2L).
\]
The logarithm in w can be replaced by that in L since it otherwise suffices to test \(w\le L^q\). No order comparison entered the geometric test. The bound concerns gaps of large ratio and gives no estimate on all gaps of size L at unbounded lower price.

## 4. A local warning

Take a path of length \(3a-4\), \(a\ge4\), and add the two chords joining 0 to \(2a-3\) and \(a-1\) to \(3a-4\). All x,y paths have lengths a or \(3a-4\). In particular every path vertex is already available at price a, by using the two chords separately or jointly. Using the two chords jointly visits the central section backwards. Its length is \(1+(a-2)+1=a\). Thus the middle-site obstruction cannot simply be asserted all the way to ratios below three. This example has no full-star premise. It explains the qualification on (1), without refuting its rank conclusion.
