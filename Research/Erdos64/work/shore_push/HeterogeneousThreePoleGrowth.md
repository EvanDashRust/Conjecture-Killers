# Independent template choices at every site of a full substitution

Fix K. At every vertex independently choose **any** nontrivial 2-connected cubic three-pole of order at most K with three distinct bivalent ports and a simple cubic 3-connected hub cap. Replace every vertex in each successive round, with arbitrary port bijections. For sufficiently many full rounds on an initially simple cubic 3-connected skeleton the resulting graph has a physical dyadic avoiding any one specified edge. The proof covers adversarial mixture of different templates in the same round. Its local metric estimate also applies to every intermediate pole whether or not it has any internal dyadics.

**Weighted equality.** In one template assign arbitrary nonnegative weights w_v to its vertices. Endpoint weights count. Write F(w) for the largest of the three shortest port-pair path costs, H(w) for the smallest of their three longest costs. By 2-connectivity a path for either other pair can pass through the remaining port, so H≥F. The equality locus consists exactly of weights supported on at most two of the ports (including the zero vector).

The combinatorial input is that a path between any two prescribed ports may also visit *any three specified vertices* of the pole. In its cubic 3-connected cap prescribe the two corresponding hub edges. Put indicator weight one on the requested sites not already forced and zero elsewhere. The adjacent-edge theorem gives a cycle capturing at least ceil(k^(4/5))=k for k=1,2,3. Deleting the hub leaves exactly the needed path. The same calculation even works for k=4. [Liu, Yu and Zhang, Theorem 1.1(a)](https://arxiv.org/pdf/1708.08865#page=2)

Let s,t realize F. If the H-pair is the same, all its paths are shortest. If the H-pair differs, name it s,z after possibly exchanging s,t. Every s–z path visiting t already costs at least F up to t and at most H in total. At equality its s–t prefix is shortest and all weights *strictly after t* are zero. For any two positive vertices x,y use the above cyclability to visit t,x,y on an s–z path, omitting redundant requests. Thus x,y occur together on a shortest s–t path. In the same-pair case just request x,y. The statement also holds for a single designated positive site.

Let d(s,x) be shortest vertex-weight cost including both ends. Each positive x owns the interval [d(s,x)−w_x,d(s,x)] in [0,F]. Prefixes of shortest paths are shortest: a cheaper prefix yields a cheaper walk to t, and erasing loops of nonnegative cost can only reduce it. The interiors of the owned intervals of any two positive sites are disjoint because they occur together on a shortest path in one order. Hence the sum of **all** vertex weights is at most F. Every s–t path costs at least F, so all positive sites must occur on every such path. Deleting an interior site leaves a connected graph, hence only s,t can be positive. Conversely if positive support lies on at most two ports, choose a pair containing the support for F; every other pair can visit both positive sites for H. This proves the equality statement, including zeros and the case of two different extremizing pairs.

**A uniform power inequality.** For any β>2 there is p>1, depending only on K and β, for which every admissible template satisfies

    H(w^p) >= β^(1−p) F(w)^p

with coordinatewise powers. Normalize nonzero weights by max w=1. At an equality point F=H≥1. For each port pair choose a maximizing path for the weights at hand. The Shannon entropy of its normalized weights is at most log 2 at an equality point, since there are at most two positive coordinates globally. In a neighborhood of the compact equality set every path of total at least F has entropy at most log β: otherwise a convergent normalized sequence and a fixed path subsequence contradict continuity there, using 0 log 0=0 and F bounded away from zero. For such a path of total s with normalized weights q_i, Jensen gives sum(w_i^p) ≥ s^p exp((p−1) sum q_i log q_i) ≥ s^p β^(1−p). The maximizing path of each pair has s≥H≥F. Off this neighborhood the compact normalized set has H>F, with H≥1 since every port pair can pass through a site of maximum weight. Uniform continuity as p decreases to one proves the desired inequality there, including F=0. Only finitely many labeled templates of bounded order occur, so take one p working for all of them.

**Growth through independently varying children.** For a physical expanded three-pole let A be the largest port-pair minimum augmented toll (ordinary length plus one), B the smallest port-pair maximum augmented toll. Treat a bottom unexpanded site as A=B=1 for routing. When a parent template has children with values A_i,B_i, actual concatenation along each simple template path gives

    A_parent <= F(A_i),     B_parent >= H(B_i).

Each used child is entered once at distinct ports; independent simple routes have disjoint interiors. The number of vertices in the assembled path is the sum of the child augmented tolls. With h full levels the power inequality and monotonicity inductively give

    B >= β^((1−p)h) A^p.

Independently there are at least 3^h actual sites. The cap stays simple cubic 3-connected under cubic vertex splicing. With all ordinary sites except two indicated ports at unit weight, the same adjacent-edge circumference theorem gives B≥2+(3^h−2)^(4/5), for every terminal pair. Choose 2<β<3^(4/5). The two bounds give

    B/A >= (B/β^h)^(1−1/p) -> infinity

uniformly over every choice of every template and incidence bijection. The strict interval between 2 and 3^(4/5) is essential to this estimate.

**Exact physical cycles.** Fix h=h(K) large enough for B≥3A. At the bottom h levels the final host decomposes into genuine three-poles of order at most K^h and a cubic 3-connected quotient. Every turn satisfies max augmented toll ≥3 times its minimum. Thus every quotient cycle meets the hypothesis of [the signed doubling theorem](ThreePoleDoublingBalance.md), and the quotient order tends to infinity with any additional full levels. This proves the marked conclusion. Alternatively the effective unmarked argument at the end of [the levelwise result](UniformDepthThreePoleGrowth.md) uses a long sign-even quotient cycle directly. Growing terminal ratios alone would not give exact simple lengths without the bounded menus and the actual independent lifting.

The equality statement is a written proof for all K. As a separate finite diagnostic, run `uv run --with z3-solver python work/shore_push/rigid_turn_polytope.py --support 4 6 8 10 12`. It tests the nine possible choices of the two extremizing pairs by linear rational feasibility, after enumerating physical simple terminal paths. The [saved output](rigid_turn_support.log) includes the four archived small three-poles and the rooted 3-connected caps in those catalogues. It is not needed as a premise. These graph results have no new Lean kernel replay.

Missing for a general decomposition are highly unequal child depths, bare junctions within the substitution, and unbounded primitive atoms. In particular this does not turn every bounded-degree graph into a full substitution on a cubic skeleton.
