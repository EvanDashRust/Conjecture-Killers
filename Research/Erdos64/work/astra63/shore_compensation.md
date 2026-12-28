# A change of three-port shore can pay the missing unit

Continue in the finite no-hit setting of [cut compensation](cut_compensation.md) with a cut \(\{e,f,g\}\), g nonbare. Here f may be an ordinary bare edge. Let S be one nonsingleton shore of this cut, with the full physical realization of its internal slots. Its exposed sites are \(x,y,z\) on e,f,g respectively, and the other shore T has corresponding sites \(x',y',z'\), permitting all three there to coincide in a singleton. By 3-connectivity the three on S are distinct. All degrees on S are at least two and off the three they are at least three. Write
\[
              J=L_S(x,y),\quad L=L_S(x,z),\quad K=L_S(y,z).
\]
Each path can visit the third site.

**Finite exclusion.** The following three facts cannot hold together:
\[
               [2,5]\subseteq J,\qquad 3\in L,\qquad 4\in K .      \tag{1}
\]
The last two conditions can instead be \(2\in L,3\in K\). No assumption that S has order at most a table cutoff is needed. This pays the missing unit by a change inside a shore, even if every interface on f is an ordinary edge.

## Proof

Use as donor \(S^*\) the seven-site graph with pentagon \(5,0,6,4,3,5\) and extra paths \(5,1,3\) and \(6,2,4\). Mark \(1,2,0\) on e,f,g respectively. It is simple and dyadic-free, with exactly the three marked bivalents. Its three menus are \(J^*=[3,6]\) and \(L^*=K^*=[2,6]\). This is mask 439472 of [spare](spare.md), also obtained directly by the two arcs of the pentagon with the optional triangle corners.

Delete g, change the marker to one edge and substitute the donor, keeping f exactly as before, including any identifications. The comparison graph has order
\[
                            n-m+7-|S|<n ,
\]
where m is the open order of g, at least six, and \(|S|\ge3\). It is simple. On S the contacts are distinct, so even when T is a singleton the two cross edges cannot coincide. The remaining f joins have their old multiplicities. At each e or f attachment at least one incidence is supplied, including the case of an original high contact on S being replaced by a bivalent contact in the donor. The only possible bivalents are the two g ends, now \(0,z'\). In a singleton T the site \(z'\) has exactly the two surviving crossing directions. These checks also apply if either surviving direction uses an identification at the donor end, in which case the other piece has disjoint private interior.

The comparison misses all dyadics. A crossing cycle uses the marker and f, and its \(S^*\) cost in \([3,6]\) can be reduced by one on S, exactly compensating restoration of the two-edge marker. The T turn is unchanged, as is the price through f. Only one route in each shore is used, so the unused g contact need not be avoided. The resulting cycle would be a simple dyadic in H.

Consequently the comparison has a \(0,z'\) interval of raw excess at least three. These passages use either e or f. On a passage using e choose the old S price 3 on L, restoring the original two-edge marker. The increment (new minus old) lies in \([2,6]-1-3=[-2,2]\). Through f choose the old K price 4, giving the same range \([2,6]-4\). Now use the common interval calculation of [cut compensation](cut_compensation.md) with \(t_0=2\). Closing by the unchanged g would give a physical simple dyadic. This proves (1).

For \(2\in L,3\in K\) both increments instead belong to \([-1,3]\). Use \([a+1,2a+c-3]\) on the numerical closing step, of excess \(c-5\ge-4\) and nonempty by \(w\ge5\). The same proof applies.

## General statement

One can use any simple dyadic-free donor with three distinct bivalent contacts and all remaining degrees full, of order less than \(|S|+m\), satisfying
\[
                        J^*\subseteq J+1 .
\]
Choose an old L price for each new \(L^*\) price, and an old K price for each new \(K^*\) price. Suppose the increments \(L^*-1-L\) and \(K^*-K\) with these choices lie in a common range \([d_-,d_+]\) with
\[
 a-d_-\ge1,\qquad d_+-d_-\le w,\qquad c+2d_--d_+\ge-5 .
\]
Then \([a-d_-,2a+c-d_+]\) is the required closing interval. No inclusion of full menus on the two turns involving g is required.

For example, if both real cut slots are nonbare, neither seven-site graph on the list in [spare](spare.md) can occur as either shore. Choose as f a contact at distance two from the marker contact, which always exists, and use (1). Among the eight-site rows only the choice with both nonmarker contacts at distance three from the marker escapes this particular test.

Two further applications keep the geometry explicit.

* With the seven-site donor, assume \(J\supseteq[2,5]\), take any \(l\in L,p\in K\), and put \(b=\max(l+1,p), d=\min(l+1,p)\). Constant old choices give \(d_-=2-b,\ d_+=6-d\). Thus \(2b-d\le c+3,\ b-d\le w-4\) cannot both hold. In particular if \(w\ge7\) take l,p shortest. They differ by at most two. Hence \(b-d\le3\), so \(2b-d\ge c+4\) and \(d\ge c-2\).
* When S has exactly three bivalent contacts, S itself with the labels x and z exchanged is a donor. If \(K\subseteq J+1\) and every J price is within two of some K price, then the increments on L equal minus one and those on the other turn lie in \([-2,2]\). Thus this directed comparison is impossible. The same reasoning applies if the contact degrees start higher but all required donor contacts will be full after reattachment except possibly the marked g end.

No exclusion of every larger three-port is claimed.
