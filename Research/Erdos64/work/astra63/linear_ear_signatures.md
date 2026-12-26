# A linear three-summand count for private ears of one price

Let P be a **longest simple path for its specified two ends**, of m edges. Take ears with both tips on P and interiors disjoint from P and from one another. Use at most one at each left tip. All ears have the **same** length \(p\ge1\), and each spans more than p on P. Right tips may repeat. Let e be the number of these ears. Let K be the nonnegative savings from m attained by simple paths with the same ends using P and these ears, including zero. Write \(3K=\{a+b+c:a,b,c\in K\}\), with independent choices.

**Theorem.**
\[
                        |3K|-1\ \ge\ e/4096.               \tag{1}
\]
There is no bound on p or on the lengths of unused stretches of P. No graph order, degree or cycle exclusion test is used. This is a linear bound on a sumset of **three positive-sign choices**. Such a sum need not itself be a path saving.

## 1. One cut with no logarithmic loss

For an ear i at \(x_i<y_i\) set \(s_i=y_i-x_i-p\). If \(x_i<x_j<y_i<y_j\) the reversal has saving
\[
     H_{ij}=x_j-x_i+y_j-y_i-2p.
\]
Follow P to \(x_i\), take i to \(y_i\), follow P backwards to \(x_j\), take j to \(y_j\), and finish on P. Distinct ascending tips and private interiors give simplicity. We use both identities
\[
       s_i+s_j-H_{ij}=2(y_i-x_j),\qquad
       H_{ij}+s_i+s_j=2(y_j-x_i)-4p.                        \tag{2}
\]
The second left side belongs to \(Q=3K\).

Take only ears spanning one cut between consecutive P vertices, so all left tips precede all right tips. Order the records by x and divide into consecutive groups as follows. In the remaining list choose the **last** record j of largest y, and take the prefix up through j as the next group. The pivot coordinates \(y_j\) strictly decrease from group to group.

* For each i in that group with \(y_i<y_j\), all inequalities for the reversal are strict. Use the second formula of (2). The values strictly decrease with the moving left tip, even across groups, since the pivot y never increases.
* For the others \(y_i=y_j\) use \(s_i\) instead, also strictly decreasing on this subsequence. This includes the pivots. No reversal at a repeated right tip is used.

Consequently the number across a cut is at most \(2|Q|\). This monotone charge is why no loss in the number of scales is needed below.

## 2. Width after dividing out a common divisor

For any nonempty subsystem, redefine K on that subsystem, retaining P. Set \(g=\gcd K\) and let \(M=\max K\). We prove
\[
                             e\le512 M/g.                    \tag{3}
\]
In particular \(\ell(Q)/g\ge e/180\), where \(\ell\) denotes integer diameter and the gcd of differences of Q is g.

Select disjoint closed spans greedily by decreasing length, assigning every rejected interval to a selected intersecting one at least as long. The selected savings sum to at most M by performing their forward substitutions together. Consider a selected span of length S, saving \(s=S-p\). All assigned spans, counting this one, lie in a window of length \(3S\) and their positive savings are multiples of g at most s.

If \(S<2p\), split the range of left tips (length at most \(2S\)) into at most eight half-open bins of width \(p/2\). Within one bin right tips cannot strictly increase in left-tip order. Otherwise both right tips are after both left tips, and the reversal saving
\[
              2(x_j-x_i)+(s_j-s_i)-2p
\]
is negative. Thus the spans in a bin are distinct and there are at most \(s/g\).

For \(S\ge2p\), partition the window into \(n\le26S/g\) half-open bins of width \(g/8\), using \(S\ge g\). Each chord between the two bins of an ear is nonloop. Put \(g_0=g/\gcd(g,2)\). Every span is \(p\bmod g\) and an interlacing pair satisfies
\[
                         x_j-x_i\equiv p\pmod {g_0}
\]
by (2). Here and below draw straight chords on a circle in index order, just for the endpoint comparisons.

If \(g_0\nmid p\), three pairwise interlacing chords are impossible, by the three congruences on their left tips. There are at most two actual chords per bin pair. Indeed their spans must be equal by congruence and the bin width, so distinct left tips would order both endpoints strictly, making all of them interlace. The simple graph of bin pairs has no three pairwise crossing edges since strict interlacing of bins implies that of actual tips. By [Capoyleas and Pach, 1992](https://www.sciencedirect.com/science/article/pii/009589569290003G), applied with k equal to two, it has at most \(4n\) edges, also for small n. Thus there are at most \(8n\) records.

If \(g_0\mid p\), both tips of each chord have the same residue modulo \(g_0\), and crossing chords also have the same residue. Group chords by connected components of the drawn segments, joining at shared endpoints or crossings. All endpoints within one component are in a single residue and its distinct endpoints therefore occupy distinct bins. Replace each component by the edges of the convex hull of its endpoints, using one edge for a two-point hull. The resulting components do not cross. Otherwise there would be alternating boundary points from two disjoint connected drawings in a disk, impossible by separation (paths through intermediate boundary points can be perturbed slightly inward). This remains noncrossing on merging the bins. Two hull edges from different components cannot use the same pair of bins. Their coordinate lengths are multiples of \(g_0\) differing by less than \(g/4\), hence equal. Their four endpoints are distinct and this would force strict interlacing. We have obtained a simple noncrossing graph with at most \(2n\) edges. The number of distinct physical endpoints is at most twice that, and left tips were distinct.

In either case the bound is at most \(8n\le416s/g\), since \(S\le2s\). Summing proves (3).

## 3. Two halves

Suppose (1) fails and take a failure of minimum e. Write \(q=|Q|-1<e/4096\). For any nonempty family \(q\ge3\) by taking just one positive saving. Cut after the median left tip, with \(\lfloor e/2\rfloor\) left tips in the first part. At most \(2(q+1)\) records cross, by part 1. The two wholly contained systems have sizes \(e_1,e_2\ge .49e\) and \(e_1+e_2\ge .99e\), both below e. Their menus \(K_1,K_2\) add physically on P, so \(Q_1+Q_2\subseteq Q\). Indeed the omitted opposite P interval can never be entered by a path in a system restricted to one side except as the obligatory end segment. Put \(q_i=|Q_i|-1\). By minimality \(q_i\ge e_i/4096\), and each is at least three.

Translate \(Q_i\) to minimum zero and divide both by the gcd of all differences taken within the two sets. Let A be the shorter-diameter result, B the longer. Write \(q_A,q_B\) for their excess cardinalities. The diameter of B is at least \( .49e/180\) by (3), since the common divisor cannot exceed its own. If B has gcd greater than one, A has at least two residue classes modulo that gcd. Apply the elementary integer sumset bound in each class to get
\[
                          q\ge q_A+2q_B .
\]
Otherwise apply [Lev, Theorem 5 for two summands](https://arxiv.org/pdf/0806.4580#page=4), with B last, to get
\[
     q\ \ge\ q_A+\min(\ell(B),q_A+q_B-1).
\]
The minus one accommodates equal diameters. Both alternatives contradict \(q<e/4096\), since \(e>3\cdot4096\). This proves (1).

The same proof applies to the right ends by reflection and thus counts distinct tip positions up to a factor two. A variable price changes both the second formula of (2) and the common divisor argument. The result does not give linear size of K itself or a physical concatenation of the three independent savings.

The price-one specialization can also be obtained in much stronger form for the single menu from [Chen, Hao and Shan, Theorem 1.3](https://arxiv.org/abs/2612.39949). The preceding signed argument works at arbitrary common price and is included separately for its short cut calculation and normalization by g. The [small check](linear_ear_check.py), run by `python -B linear_ear_check.py --m 9`, enumerates one or zero ears per left tip of a nine-edge path, every common positive price below nine and every larger span. See [results](linear_ear_check.txt). The program uses exact path search with the private interiors suppressed to weighted edges. It also checks the [nested variable-price obstruction](linear_signed_count.md#Scope) at three sizes.
