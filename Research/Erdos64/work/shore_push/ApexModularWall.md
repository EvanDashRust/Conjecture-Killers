# A physical countermodel to arbitrary arm-length calibration at one hub

Take any finite simple cubic base, including K4 or a honeycomb torus. Replace every edge by a private path of 31 unit edges. For every internal site at position i=1,...,30 add a private path to one common new apex, of length l_i. With the following symmetric list either orientation of a base edge gives the same graph:

```
13 5 3 10 17 6 7 14 15 24 11 12 25 17 22
22 17 25 12 11 24 15 14 7 6 17 10 3 5 13
```

This finite simple graph contains no dyadic cycle at **any** length. Its original branch sites and every subdivision site of the base now have degree three. The common apex has large degree. The internal sites of its private arms have degree two, so the graph is a countermodel to a proposed portal argument, not to Erdős 64.

Set S={0,3,6,7,12,14,22,24} modulo 31. Its differences fill the group, and its sumset misses 1,2,4,8,16, the entire multiplicative orbit of two. The listed l_i satisfy l_i+i and l_i-i in S modulo 31. Any simple cycle avoiding the apex consists of full base links and has length zero modulo 31; an unused apex arm cannot be partly traversed in a cycle. A simple cycle using the apex uses exactly two distinct arms and a simple path in the base subdivision between their ports. Full intervening links have zero residue. Departures along the two end links contribute signed port positions modulo 31. If both ports are on the same link, a direct intervening interval |j-i| also has this signed form, and a complementary outside route still uses full intervening links. Thus every cycle through the apex has residue in S+S. The argument allows every number of base vertices and does not depend on a bipartition.

`apex_modular_wall.py` constructs a clique in the modular sum graph and checks every combination of the two signs and every pair of positions. The exact first witnesses and completed small searches are in `apex_modular_wall.jsonl`. One can reproduce this witness by `python work/shore_push/apex_modular_wall.py 31`. The shift obstruction uses the actual physical arm lengths. Filling those arms to minimum degree three entails additional physical routes which the numerical certificate does not include.
