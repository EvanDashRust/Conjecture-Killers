# Longest paths with all possible ends trivalent

One proposed route to #64 is to retain the vertices of one longest path, use all rotations, and apply full degree wherever an end can occur. This works as a necessary test. The test alone fails even with an added connectivity condition and with **all** spanning paths.

## A scalable physical obstruction

There are arbitrarily large 2-connected simple dyadic-free graphs F, of degrees two and three, with these properties simultaneously.

* They have spanning paths and the two ends of **every** spanning path have degree three. Thus they pass the endpoint condition on every longest path, with arbitrary changes of order and of both ends.
* The bivalent sites have pairwise graph distance at least five. Attaching one common new vertex to them makes a 3-connected graph. In particular every nonempty set avoiding them, with complement of size at least three, has at least three distinct outside neighbors.
* In the version below there are \(72a\) bivalents on \(18+504a\) sites for any power of two \(a\ge16\).

The graph with the new vertex need not be dyadic-free. These are countermodels to the endpoint implication only. They have linear incidence loss.

### The skeleton

Take two disjoint copies of the following seven-site graph R. Its vertices are \(0,1,2,8,9,10,13\), with edges
\[
              01,\ 12,\ (2,10),\ (10,9),\ 90,\ 98,\ (8,13),\ (13,1).
\]
In each copy add two sites u,v and join 2 to 8 through u, and 10 to 13 through v. Add three edges between copies joining corresponding sites 0,u,v. This is a simple 3-connected cubic skeleton K. In one copy of R, completing 2 to 8 by a path of length six and 10 to 13 by a disjoint path of length three gives a separate fourteen-site test graph J. Its natural order is \(0,1,\ldots,13\). Of the spanning paths of J starting at 0, the other ends and their multiplicities are
\[
                        1:2,\quad 2:1,\quad 8:1,\quad 9:2,\quad 10:1,\quad 13:1 .
\]
In particular none ends in the strict interior of a completing path. This small table follows by direct enumeration in the [independent check](rotation_verify.py), which also checks K. The [discovery probe](rotation_probe.py) branches on missing edges at possible ends of one rooted path. The small table uses all rooted spanning paths independently of rotations.

### Long links

Use the seven-site graph in [sharp three-port gain](sharp_three_port_gain.md) with edges
\[
                    05,06,13,16,24,25,34,36,45 .
\]
Ports 1 and 2 have precisely the path lengths 3 through 6, including a spanning path. Site 0 is left bivalent, at distance two from each port. The graph has no dyadic and adding a common vertex to its three ports makes it 3-connected. These finite facts are checked directly.

To replace a skeleton edge by a chain of n tiles put n private copies in series, with single edges joining successive output and input ports, plus one edge at either end to the old two sites. Its through prices are all integers from \(4n+1\) to \(7n+1\). Replace the eight edges from u,v to R by chains with \(n=a\), and the link between the two sites 0 by a chain with \(n=64a\). Keep the two direct links between the u's and the v's. This defines F.

### All cycle lengths

A cycle internal to a tile is safe. Any other cycle that uses a chain traverses the whole chain, since there are only two exits. It gives a simple skeleton cycle, as the old sites themselves cannot be repeated. A cycle with no chain is in R, of length five or six.

A skeleton cycle omitting the 0 link uses either zero, two or four of the eight short chains. In one copy it uses both or neither at each center. If it crosses copies, it uses both direct links, and in each copy one of the two chains at each center. With \(k=2,4\) chains the price is strictly between \(4ka\) and \(8ka\), since every skeleton cycle has at most 18 edges and the price is at most \(7ka+18\). With the 0 link it is strictly between \(4\cdot64a\) and \(8\cdot64a\), since \(7(64+8)a+18<8\cdot64a\). The endpoints of these open intervals are consecutive dyadics. This certifies **all** orders, without checking only a finite prefix.

### End condition

There is a spanning path using both copies in the order of J (one reversed), the central chain and a spanning passage at every tile. Consider any spanning path. A missed edge from a center to a chain forces an endpoint in the nearest tile, since only its far end remains as a possible attachment. The same applies at R.

If either direct link between centers is used, at each of its two ends at least one of the two other incident edges is missed. This forces both endpoints into tiles adjacent to the centers. No further endpoint is available. In particular all five chain attachments at each R must be used, since their adjacent tiles are different from these endpoint tiles. This is impossible by parity of a path cut at R, which has no endpoint in it.

Thus neither direct link is used. The central chain connects the copies and is traversed in full. In each copy the remaining path is a spanning path starting at 0. Each completing corridor, including its center and its two chains, has just two possible attachments to R now. If this path ends in a corridor it must use just one of these attachments, by parity. Replace that corridor by the internal vertices of the corresponding path in J in their order from the used side, stopping one edge short of its unused attachment. Use the entire other completing path. This would give a rooted spanning path in J terminating internally, contrary to the table. The actual other endpoint must lie in R away from 0, hence has full degree three.

### Connectivity and lost incidences

The distance condition follows from two edges to leave a tile internally from its spare, one edge between tiles and two more to reach another spare. For 2-connectivity first subdivide the nine indicated edges of K, once per tile. Replacing subdivision sites by these 2-connected tiles with distinct attachment sites preserves 2-connectivity. Indeed upon deleting a tile site the tile remainder stays connected to at least one end and the skeleton has a bypass. Deleting an old site leaves each incident chain attached at its other end.

For the common new vertex, first join it to every subdivision site. This graph is 3-connected. If the new vertex is removed use 2-connectivity of the subdivision. When it survives, deleting at most two old or subdivision sites leaves the surviving old sites connected, by the vertex and edge connectivity of K and bridgelessness after one old-site deletion. Some intact chain still joins them to the new vertex. All surviving subdivision sites are its neighbors. Replace each subdivision site by the tile with all three attachments. Such an expansion preserves 3-connectivity. With two exterior deletions the connected tile stands in for the original vertex. With one inside and at most one exterior deletion both the surviving outside and tile remainder are connected and at least one link survives. With two inside, each remaining component meets a port by the augmented tile test. This proves the assertion after all expansions.

## What a completion has to overcome

Joining a new vertex to **two consecutive spares** in a chain makes a dyadic. One spare reaches the outgoing port by lengths 2 and 3, the next similarly from its incoming port. With the intertile edge this includes length six, hence length eight through the new vertex. The lower-bound condition on end degrees therefore cannot substitute for enforcing the third incidences of the internal sites.

Run `python -B rotation_probe.py 4 14 --mode all` to rediscover J, and `python -B rotation_verify.py` for the independent graph checks and [receipt](rotation_verify.txt). The latter checks all 618 skeleton cycles and their price inequalities as well as the two small graphs. The scalable proof and finite check received a separate reading. No Lean replay.
