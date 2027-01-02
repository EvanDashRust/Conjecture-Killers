# Counting bounded-price trees, with old path vertices retained

2 January 2027 UTC. This is a local price test for the [successive ear construction](cheap_branches.md). The distinction from [an unrestricted contact count](expander_foot_count.md) is that even the **longest path used in a counting argument** must now fit a price cap. We charge short alternatives by how many can actually be installed at that price.

## 1. A fixed amount of paid material

Take an actual simple dyadic-free graph X. Fix distinct terminals u,v and a base u,v path of length r. In at most h steps adjoin paths with distinct endpoints in the previous graph, all interior vertices new, one path at a time. Here h is a fixed positive integer. Every adjoined ear has length at most \(4r\). Write B for the current graph, called the base below, with only the specified edges.

Every ear is a full subpath of some actual u,v path in the graph up to and including that ear. Indeed adding a formal edge vu makes the initial path into a cycle, allowing a parallel pair. Each new ear preserves 2-connectivity in that convention. A cycle through the marker and an edge of the latest ear gives the assertion, since its open sites at this stage have degree two. Use the actual path after deleting the marker. Thus B has at most \(h+1\) covering terminal paths, one for each stage including the start. For the newest ear Q there is a chosen path R through it. The graph before Q is written \(B^-\).

Suppose the number of distinct lengths of simple u,v paths in X through price \(C_h r\) is at most k, where
\[
        C_h=10^6(h+1)^2,\qquad k\ge2,\qquad
                          1\le t,\quad kt\le r .
\]
The following counts are local to B. A path using B plus at most \(10^4(h+1)kt\) extra edges fits the cap, since \(|E(B)|\le(4h+1)r\).

## 2. Local leaves

Take a tree meeting any one u,v path in B only at leaves, with all leaf-to-leaf lengths at most \(1000(h+1)t\). It meets the path in at most
\[
                             2+2k^3                              \tag{1}
\]
different vertices. The same statement applies to the number of different contacts of the path with a connected open set disjoint from the path whenever a tree of that diameter can be used for the contacts. One may keep a single leaf edge per chosen contact.

Use the [two extreme leaves](expander_foot_count.md#2-a-single-component) a,b in path order. Take the tree path of length l from a to b. For another path contact x let j be the coordinate at which its branch meets this tree path, with branch length w. Then both
\[
                   j+w-(x-a),\qquad l-j+w-(b-x)
\]
are possible increments on the terminal path of B, where path sites denote true coordinates. There are at most \(k^2\) pairs of increments. Within an equal class, w and \(j-x\) are constant. Roots on the tree path are strictly ordered as x increases. At \(2k\) such contacts pair them successively to get k vertex-disjoint tree turns of positive increment \(2w\) on disjoint closed intervals. Their prices add at the same u,v path. The k turns together use at most \(1000(h+1)kt\) extra edges. Taking initial sublists gives \(k+1\) distinct prices inside the cap, which is impossible. This proves (1).

A consequence used at a vertex x of Q is the following. When many different open Q sites have prescribed first neighbors off B in a common ball of radius \(100(ht+t)\) of \(X-V(B)\), use a breadth-first tree in that ball. Append the sites as leaves. The bound (1) applies to R and hence to these sites. No degree bound on a first neighbor enters this argument.

## 3. Short powered paths on the current and older levels

Let I be an interval of at most t internal sites of Q. Work with any list of paths of power-of-two length \(\le 2t\), including length one, with two different ends on B. Their open parts miss B, are mutually disjoint, and the paths use different edges off B. An edge of length one must be a genuine extra edge, absent from B. Suppose that each end in \(B^-\) can be reached from I at cost at most \(5t\) by a route missing \(B^-\) until that end. Then the list has size
\[
                           O_h\big(k^4\ln(2t)\big).              \tag{2}
\]
Routes from I need not be disjoint. For the estimate of the old labels, fix one vertex of I and connect within I first. A breadth-first tree off \(B^-\) to the predecessors of the old labels, appending one leaf per distinct label, has diameter at most \(12t+2\). Applying (1) on each of the at most h covering paths before Q, with just those leaves retained, shows that at most \(O_h(k^3)\) different older labels occur. At a fixed power p the records with both ends old therefore number \(O_h(k^3)\). Indeed two equal pairs would give a dyadic, or a repeated edge if \(p=1\). The simple graph at that power is dyadic-free by lifting individual cycles on the private open paths. Use the [hereditary linear edge bound](radial_label_rank.md#1-prescribed-physical-connections-inside-each-component) in this projected graph.

For records with exactly one old end y, reach the chosen u,v path R from y on a fixed path in \(B^-\), stopping at its first R visit z. The path can be trivial. Its open part avoids R, and z is outside the interior of Q. Concatenate the power path from x on the open Q to y with the fixed approach to z. These are physical paths, each used separately.

For fixed y and p this gives different terminal prices at different x, since only the R span from x to z varies and z is always on the same side. Again a repeated endpoint pair at that price is impossible. There are therefore \(O_h(k^4)\) such records at p.

Finally consider records with both ends on the open Q. At a fixed p there are at most k different spans s, by substitution on R. For each such span, \(p\ne s\), by doubling a power or simplicity. In coordinates on Q use the intervals \([a,a+s]\). Take the least remaining start a and charge to it all starts in \([a,a+s]\), then repeat. The selected closed intervals are disjoint. There are fewer than k selected ones since k such changes add up with common nonzero increment \(p-s\), using at most \(2kt\) extra edges.

In one charged group the starts \(a+b,\ 0<b\le s\), give different attainable increments \(2p-2b\). Use the record at a, return along Q for \(s-b\) steps, then use the record at \(a+b\). The touching case uses zero return steps. This is one simple path between the two extreme tips with no other Q vertices outside the indicated interval. Thus there are at most \(k+1\) starts in a charged group. This proves \(O(k^3)\) records at each p with both ends new, finishing (2) on summation. No arithmetic test was performed on records at two different prices on the same open support.
