# Uniform price bounds on a finite two-name chain

29 December 2026 UTC. Written proof with no bound on the largest slot or arm cost and no loss at either end. It uses actual label replication. It gives a finite alternative to the price step of [the ray argument](two_name_ray.md).

Let stations lie on a path, at successive integer logical gaps \(s_i\in[1,t]\), with positive integer step lows \(b_i\ge s_i\). Use \(x_{ij},d_{ij}\) for the two sums of gaps or lows between stations \(i<j\). Each step has an interval of signed cost at most \(s_i\), with signed cost twice lower minus upper. At each station select two **different** actual label names outside the path. For each selected name give an arm of signed cost at most \(t\) with positive integer low. The two arms at one station are alternatives. All inter-station intervals obtained by adding the two endpoint arms to the intervening path avoid every dyadic. For actual replicas use each pair of stations only with different endpoint names and with disjoint supports off the named labels across replicas. Six replicas with the selected incidence names and intervals suffice. A logical application uses the chosen intervals throughout.

Write \(X\) for the total logical span. Then
\[
                    X\ge 2^{62} t
              \quad\Longrightarrow\quad
        \text{every arm low and step low is at most }2^{70}t.      \tag{1}
\]

## A bound of twelve

In any consecutive part of logical span \(L\), a set of stations pairwise more than \(20(L+t)\) apart in \(d\) has size at most twelve.

If four such stations admit four distinct names, take the six pair paths each in its own replica. At the names these give a physical subdivision of \(K_4\), with each lower greater than \(20(L+t)\) and each signed cost at most \(L+2t\). This violates [seven intervals](https://github.com/EvanDashRust/Conjecture-Killers/blob/109dba46/Research/Erdos64/work/astra63/disjoint_rails_loss.md#seven-intervals).

Otherwise choose a maximal matching of stations to incident names. Its size is at most three, and every other station uses only these named labels. There are at most three possible unordered pairs. A set of more than twelve stations therefore has four stations \(1,2,3,4\) using the same pair, in path order. Choose one name at 1 and 4, the other at 2 and 3. For pairs \(12,34,13,24\) write
\[
                  a_i+a_j+d_{ij}=P_{ij}+e_{ij},\qquad
                    1\le e_{ij}<t+x_{ij}/2                        \tag{2}
\]
where \(P_{ij}\) is the preceding power and \(a_i\) the chosen arm low. All four powers exceed \(18(L+t)\).

Any two tested paths, used on different replicas, close a genuine cycle of two paths at the two labels. Thus their two powers must agree. Indeed if different, their sum lies between the larger power and its double, at distance at least the smaller power from both. Its difference from the lower price of the two-path cycle is less than \(2t+L\). By avoidance the cycle low is itself within \(2t+L\) of a preceding power. The two inequalities contradict the size of the smaller power.

But cancellation gives
\[
            P_{13}+P_{24}-P_{12}-P_{34}
                =2d_{23}-e_{13}-e_{24}+e_{12}+e_{34}>0 ,
\]
contradicting equality. This proves the bound.

## A cheap arm in every long enough interval

Select either arm at each site. Any interval of logical span at least \(4096t\) contains a selected arm of low at most \(2^{20}t\).

Shorten the interval to have span \(4096t\le L\le4097t\). Use a maximal separated set from the preceding argument. Assign all sites to nearest centers in the physical lower coordinate, breaking ties toward earlier centers. This gives at most twelve consecutive groups of physical diameter \(\le40(L+t)\). The logical gaps between groups have total at most \(11t\), so some group has logical span at least \(300t\).

Take the first two and last two sites of the group. For the four pairs in (2) the same cancellation gives a positive integer, since the outer logical separations are at most \(t\) and \(d_{23}\ge x_{23}\ge298t\). The difference is at most \(80(L+t)+3t<2^{19}t\). If all four arm lows exceeded \(2^{20}t\) the four powers would also exceed that bound, impossible by divisibility by their minimum. This calculation requires only the local inter-arm tests, regardless of which names were selected.

## Thirteen windows

Take any origin with logical span at least \(2^{61}t\) in one direction. Use \(x\) for the positive logical coordinate from that origin. For \(j=0,\ldots,12\) choose one cheap arm as just proved in each window
\[
                      [2^{24+3j}t,\,2^{25+3j}t].
\]
The sites in every window have span at least its width minus \(2t\). For two selected coordinates \(x<y\), we have \(x\le y/4\). The low from the origin to the later arm minus that to the earlier one is at least \(y-x-2^{20}t>t+y/2\). Their preceding powers in (2), with one fixed origin arm, must therefore be distinct and increasing.

If either the chosen origin arm or the first step cost exceeded \(2^{70}t\), all thirteen powers would exceed \(2^{69}t\). Two of the chosen sites would then be separated in physical lower coordinate by at least
\[
                 2^{69}t-(1+2^{60})t-2^{20}t
                       >20(2^{61}+1)t .
\]
This holds for **every pair** of chosen sites, contradicting the bound of twelve on their interval. Thus the claimed cap holds for that origin and first step. When \(X\ge2^{62}t\) each station has such a direction, and each step is the first step in at least one such directed interval. This proves (1).

For the infinite ray in the earlier note this proof replaces the price argument outright when the station names themselves replicate jointly. In particular it applies to stations in disjoint bounded marked leaf blocks with two names each. The independent tests are on full pair intervals within the chosen slot data, and no cap on prices outside them is inferred.
