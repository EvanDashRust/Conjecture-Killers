# The two wings share a budget of eight

1 January 2027 UTC. A written strengthening of [the four individual path bounds](sixth_boundary.md#2-consequences). It uses the original ordering of the 25-site support S in [the fan calculation](sixth_fan.md). The ambient assumption is still a free-center radius-six failure and the existence of a five-site path in its last sphere.

## 1. Simultaneous maxima

Let the A wing have the two height-three sources 9,19 and the C wing the two sources 15,21. For a source x let \(U_x\) be its descending part, and \(H_x\) the induced graph on that part with x restored. Mark the inside ends of the horizontal exits of that part. Define \(m_x\) to be the maximum length of any simple path from x to a mark in \(H_x\). Every one of these maxima is in \(\{3,4,5\}\). Then
\[
        \boxed{\max(m_9,m_{19})+\max(m_{15},m_{21})\le8.}
\]
In particular either all four maxima are at most four, or the whole wing opposite a five has both maxima exactly three.

Take any two sources x and y on opposite wings. At each select a maximizing inside path and one horizontal edge leaving its final site. The issue is whether these two particular exits can be used together. Fix **one** assignment of ascending parents outside S. The inside end of the chosen exit at x has only x as possible first destination, and the outside end goes to z or to the height-four parent of x. The same is true at y with its own parent. Thus each of the two selected edges crosses between the required classes in this very assignment, regardless of which ascents it gave. Use the two resulting crossings in the fan, and choose an available crossing at each of the other two sources.

The [five surviving words](sixth_boundary.md#2-consequences) all have disjoint open arms. In case of a finish at the height-four parent, add its edge to z. These two new finishes cannot conflict since the old parents are distinct and the open arms miss S. Each of the selected routes now costs six from the inside exit to z. Their parts beyond the inside ends miss both descending parts, since every vertex on the two rising portions is assigned to its target, whereas the two descending parts have their own unique destinations. Therefore both originally chosen maximum paths can replace their inside portions together.

We obtain a simple x,y connection through z of cost \(m_x+m_y+12\). The other way goes two steps from x to A and two steps from C up to y, with [a price from two to seven](sixth_bank.md) from A to C. Even the options touching B are compatible. There is no repeated site between the two ways except their ends. The true cycle lengths include
\[
                   [m_x+m_y+18,\ m_x+m_y+23].
\]
If the two maxima sum to nine or ten this contains 32. The pair was arbitrary, proving the inequality.

## 2. A wing at three is a forest below its two sources

Within one \(H_x\) use depth measured from x, with x at zero and every mark at three. This equals three minus height. Every edge is on a simple x-to-mark path by [the edge coverage proof](short_boundary.md#4-every-edge-is-involved), which used only the full boundary property and thus applies to each of the four sources. When \(m_x=3\), no horizontal edge is possible, since every such path is shortest.

Depth-one vertices have just the root above them. Each depth-two site has a unique parent since two would make a square with x. Every depth-three site is a mark, since any path covering an incidence at it must finish there. Suppose one has two different parents P and Q. The parents have different parents themselves by square exclusion. Q has at least two children since it has degree at least three, a unique parent, no horizontal edge and no outside exit at depth two. Follow the root path to P, go through the shared child to Q, and take a different child of Q. This is a simple five-edge path to a mark, impossible. Thus every site other than x has a unique parent and \(H_x\) is a tree. Every vertex at depth one or two has at least two children. Every leaf needs at least two distinct horizontal exits for its full degree.

If all \(m_x\le4\), every simple x-to-mark path is nondecreasing in depth with at most one horizontal edge. Indeed an upward step would require at least five edges in total. In particular every horizontal edge occurs as the sole horizontal step of some such path.

## 3. The exit arms below a depth-one vertex

In the tree case fix a depth-one site v. Use one common choice of ascending parents outside S. From each leaf below v use **all** its horizontal exits, continuing each to z, including the last old parent edge when needed. In this fixed assignment all these routes enter z by **one and the same edge**.

Indeed take exits at leaves a and b of two different children of v. Their tree distance is four. If their z arrivals had different last edges the two upward tails would be disjoint before z. They cannot touch the interior tree, by their destinations. Closing through the tree gives a simple cycle of length \(6+6+4=16\). There are at least two child groups with exits, so comparison with any other group forces agreement within each group too. This conclusion does not require the entry edge to be the same for different assignments.

In particular all the exits below v are of one type under the chosen assignment. A type 0 reaches the old parent, whereas a type 1 has an open height-four vertex outside S. Thus at any tree source where both types occur together they require at least two distinct depth-one sites. The count below v alone already gives at least four leaves and eight exit edges. For leaves at distance two a common exterior neighbor would make a square. For leaves at distance four, sharing a neighbor is not excluded by this argument.

## 4. A common vertex independent of all parent choices

In fact the height-four statement gives a fixed bottleneck, even if the last edge varies with the assignment. The following argument also applies without the tree assumption.

Fix **any** source x and any depth-one site v of its descending part. Group the exits ab under v by the depth-two child P in a descending path \(v,P,a\), retaining only exits for which such a path exists. The groups of inside sites are disjoint since a common a for two different P would give a square through v. Suppose at least two groups are nonempty.

Consider all strictly ascending paths from each outside end b to height four, stopping there. Take paths only up to the first hit of S, allowing a hit at height four. There is always a continuation to z, by the proved destination condition, using the old parent edge in case of a finish there. Then **one vertex belongs to every one of these paths**, over all represented exits under v and all possible choices of ascent.

Indeed any two disjoint paths from different groups give a 16-cycle. The ascents end at distinct height-four sites, so extend each by its edge to z. Both miss the descending part, as none of their sites could have a route to x. The two six-edge reaches from the distinct inside ends now join to the four-edge path through v. No other simultaneous choices are needed.

Nor can two disjoint ascending paths from the same group exist. Take a path of any different nonempty group. If it misses both, use it with either one. Otherwise follow it up to its first contact with their union, then take the suffix of the path met. This gives a path from the other group disjoint from the untouched one. The argument includes a first contact at the initial site. By directed vertex Menger, allowing cuts at either end, absence of two disjoint paths implies a single common vertex. All paths here take strictly increasing heights. In the tree case the cut cannot be at height zero since each leaf has two different outside neighbors.

This is a restriction on actual first hits and simultaneous resources. It does not force that common vertex to be the original height-four parent or identify the old endpoints of two different branches.

## 5. Only heights three and four survive in the tree case

In the depth-three tree of §2 fix v as in §3. Every common vertex in §4 has height at least three. Moreover, if a common vertex has height three then **each leaf has a forced height-two site for all its exits and ascents**, and these sites are different for sibling leaves.

To see this, take two different exit edges whose inside ends have tree distance \(d\in\{0,2,4\}\). Take arbitrary admissible ascents from their exterior ends. If their first common vertex has height h, the two initial pieces up to that vertex together with the exit edges and tree path form a simple cycle of length
\[
                           d+2+2h .
\]
The ascents avoid the entire descending part. In case d is zero the two exterior ends are distinct by simplicity. Consequently the forbidden first meetings among heights zero through four include

| Inside relation | Forbidden h |
|---|---|
| Same leaf | 1, 3 |
| Different siblings | 0, 2 |
| Different child groups | 1 |

Height zero cannot be common to everything since one leaf has two distinct neighbors. A common site at height one would give a first meeting at one between different child groups by choosing distinct exterior ends, again possible by the two exits per leaf.

Suppose a common site has height two. Any two paths from sibling leaves must then first meet at one. Fix one path from a sibling. All exits of the other leaf must therefore rise through its height-one vertex. Two different exits of that leaf give a square. This excludes height two.

Finally suppose a common site has height three. For two distinct exits of one leaf the first meeting must occur at height two, since zero is impossible and one and three are forbidden. Comparing choices with a fixed path from a different exit shows that the height-two vertex is forced for the leaf, even as the paths vary. If two siblings had the same forced vertex, the preceding height-two argument using just those siblings would give a square. This proves the assertion. No fixed choice of simultaneous ascending parents is needed for this local cycle test.
