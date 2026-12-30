# An open pair on the opposite shore, including the unbalanced case

30 December 2026 UTC. A written consequence of [one high in a bare graph](one_high_bare.md). Here A has just one high site, and B has one or two. We use B as branches. Among the four bivalents, there is a pair that can receive **one external selected incidence each** with all used branches full and each middle having selected degree zero or two, counting the extra bits. That is, at least one pair is open for this orientation in [the quadratic terminology](four_port_quadratic.md#4-every-balanced-one-high-instance-has-a-matching-of-open-port-pairs). The two positions may belong to different parts.

In particular when the parts have different sizes, all four low sites are in B. At least one pair therefore has the [projected donor](four_port_donors.md) with no overhead, provided the order hypothesis there holds. In the balanced case at least one pair is open separately in **each** orientation, by exchanging the roles. The pair or its orientation in these statements is not prescribed.

## 1. Three tested symbols

Use the quotient, controls and notation of [the one-high proof](one_high_bare.md#4-a-free-row-and-four-low-bits). We have \(D=4\), with tested symbols \(1,\ldots,4\) and anchor 0. For scalar values p on the high coordinates and R on the control coordinates, consider a nonzero functional satisfying

* p has weight two,
* every high-row bit list T has weight zero, three or four.

Let Z be the four low values. Then \(|Z|\ge2\), since otherwise the full selection read on ordinary Y rows and the contacts indicated by T would violate the one-free condition, discarding at most one incidence at a bivalent column with odd count. Nonemptiness is witnessed by the two selected incidences at h before any such repair. If \(|Z|=2\), its support gives the desired pair. Indeed a low row on the support receives the third contact, and a low column of odd count receives the second.

Suppose there are three tested symbols on whose pair masks every constant shift \(L_j\) vanishes. Take the three pair masks in turn with all R zero. All four T bits agree at each high row. The three low words sum to zero by linearity. Their total weight is at most eight since each coordinate occurs at most twice. One must have weight two.

The three symbols exist unless two shifts are four-sets each containing 0 and omitting **different** tested symbols. Indeed a four-set omitting 0 vanishes on every tested pair, and a shift omitting one tested symbol vanishes on all pairs avoiding this symbol. There are at most two controls.

## 2. Two different shifts through the anchor

In this remaining case the two controls are in separate groups, each with two responsive low labels, by [the grouping result](one_high_bare.md#3-different-four-element-sets-cannot-interact). We show that a perfect matching of pairs is open in the B orientation.

Within either group the two control bits map invertibly to the changes in its two Z bits. Otherwise, at p zero a nonzero choice in its kernel with the other control bits zero violates the one-free test, taking this high row as free. The other high row's bits and low bits are unaffected by the choice.

Fix a group whose four-set contains \(0,a,b,c\), with m the omitted tested symbol. For any p choose its unique control bits setting the two Z bits to zero, and write \(T^0(p)\) for the four T values at this choice. This is linear and depends only on the a,b,c bits. On every weight-two p, \(T^0\) must have weight one or two. Otherwise also zero the two Z bits of the other group and take that other high row as free. The projection would have only one possible defect.

The sum of the four T forms is this group's shift. Hence on the three inputs \(ma,mb,mc\), writing a pair for its two-bit support, \(T^0\) has odd weight and therefore is a unit vector. These unit vectors are distinct, since summing any two inputs gives another weight-two input. One of the four T positions has zero coefficient on the control bits, and its form is an edge on \(0,a,b,c\). This position is one on at least one of the three inputs. Call it position 0, and reorder a,b,c and the other positions so that the three unit vectors are \(e_0,e_1,e_2\), respectively.

Changing the control bits changes T by any even word on positions \(1,2,3\), with different changes corresponding to different two-bit changes of Z. This follows from the three distinct nonzero coefficient rows there. The available nonzero changes giving weight zero, three or four in T are as follows. The entries in the right column are pairs of **positions** in T.

| Tested pair | Allowed changes from \(T^0\) |
|---|---|
| ma | 12, 13, 23 |
| mb | 23 |
| mc | 13 |
| ab | 23 |
| ac | 13 |
| bc | 12 |

For example \(T^0(ab)=e_0+e_1\), needing change 23 to make weight four. The other entries follow by addition.

Of the three possible nonzero changes, two give a singleton Z and the third gives 11. Thus at most two tested pairs prevent a singleton, and any two such pairs intersect. Each **specified** singleton is available either at three tested pairs or at the two disjoint pairs ma and bc. Hence for each singleton there is an input offering that singleton in this group and some singleton in the other group. The choices coexist by independence of the groups. Every such input gives an open low pair with one position from each group.

The resulting bipartite graph on two positions per group has no isolated vertex, so it has a perfect matching. This proves the last case. All open-pair claims here are individual incidence selections. No simultaneous use of the two selections of a matching is asserted.

The [local checker](check_open_low_pairs.py) and [receipt](check_open_low_pairs.txt) independently enumerate the six-input table in both groups, including all permutations of the nonzero changes on the two low bits. They also check the local color rule of [the symbol argument](five_symbol_pressure.md). Neither proof requires that enumeration.
