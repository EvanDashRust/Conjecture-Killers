# Pass 924 — Leviathan: repeated cubic arms have private spare contacts and three independent true smaller-order tests

This attacks the actual repeated three-edge arms from Pass923, rather than their formal prices. Work in the edge-slack-reduced true vertex-minimum one-defect H (Pass869: no edge joining two vertices of degree >=4, with the same order). The statements about actual geometry apply in this representative; one must recompute the thin-ball geometry if using it for BC-WEAK. The physical finite arguments below do not invoke a signed theorem.

## 1. Private spare contacts

Take m>=10 actual arms
```
s -- v_i -- b_i -- y
```
with disjoint interiors and common distinct ends s,y. Here v_i are the cubic clean ordinary leaves of Pass923, with distinct ordinary parents p_i; p_i are outside all the v,b and s,y (automatic in that setting for a connected ordinary region of order >2). All v_i have exactly these three neighbors s,b_i,p_i. Since y has degree at least m, the no-high-high condition forces each b_i to have degree <=3. Exclude the unique defect if it is a b_i (at most one arm). Each remaining b_i is therefore cubic; let c_i be its third neighbor other than v_i,y.

* The c_i are distinct: if c_i=c_j, the two b sites and y would form a C4 with that common neighbor.
* No c_i is a v_j with j different from i: that would give C4 through y,b_i,v_j,b_j. The definition excludes v_i. None is y. At most one c_i=s, since two would make C4 between s and y with the corresponding b's.
* If c_i=b_j, then c_j=b_i, a paired spare edge. Two distinct such pairs give internally disjoint length-four s-y passages s-v_i-b_i-b_j-y through the pairs. They produce C8. Thus at most one pair occurs; omit its two arms.
* If c_i=p_j for any two indices (including i=j), there is a genuine length-four s-y passage s-v_j-p_j-b_i-y. For two such records with disjoint index support the passages are internally disjoint, giving C8. The records i→j have outdegree and indegree at most one, since c and p are both lists without repetitions. A loop consumes both at its index. A family of ordinary directed edges of indegree/outdegree at most one with no two disjoint index supports has at most three edges: if it has opposite edges on one pair those already exhaust the two indices; otherwise its underlying simple graph has maximum degree two and every two edges intersect, so it is a path of at most two edges or a triangle. If a loop occurs no other edge can occur. Thus at most three such records; omit the originating arms. This argument uses the original full list before omissions, counting the needed reference paths with their original physical geometry.

After at most seven omissions (one defect, one direct s contact, two paired b's and three parent collisions), there is a residual list in which p_i,c_i are all distinct from each other and from all its v,b,s,y, and in fact c_i is not in the original v,b,p lists except for a possible original defect b whose arm was omitted. Omit its one possible colliding arm too if necessary; this costs at most one additional since c_i are distinct. With m sufficiently large retain at least m-8. Every edge p_j c_i between distinct residual lists (including equal i,j) is absent: it would give a true length-five path s-v_j-p_j-c_i-b_i-y; a third indexed original intact arm disjoint from this gives C8. This remains valid for same-index p_i,c_i. A direct s-y edge was already excluded by any original length-three arm (C4). All subsequent operations use only this cleaned list.

The significant point is that the enormous owner now owes a genuinely separate spare contact c_i for each cubic b_i, **none even adjacent to any retained ordinary parent**. Earlier counting of v_i at one high hub did not establish this second private bank.

## 2. Three actual admissible surgery types, selected independently

Use a nonempty subset I of the cleaned list, with |I| <= m-3, so both true hubs retain at least three incident edges even if every selected arm disappears. For each selected index remove v_i,b_i. Keep p_i,c_i,s,y and their entire remaining incidence data. Independently choose one of three replacements:
```
D: add edge p_i c_i (no new vertex)
S: add a new vertex w_i adjacent to p_i,c_i,s
Y: add a new vertex w_i adjacent to p_i,c_i,y.
```
The D edge is genuinely absent initially by §1, and all these new edges are simple: p and c are private distinct endpoints and the w's are fresh. Each p_i,c_i loses exactly one incidence and receives one in compensation; their degrees remain unchanged, including a possible original defect there. The hubs remain full, and each fresh w has degree three. No v_i or b_i was the original defect. Thus this is an actual smaller admissible graph even with arbitrary mixtures. If connectedness is part of the comparison, the resulting graph need not be connected: a component containing no defect is an ordinary min-degree-three graph, or the comparison can first use minimality across all admissible graphs. Under the true minimum convention every graph of smaller order with at most the one defect and all vertices of degree at least two has a dyadic cycle: the original reduction uses precisely this comparison for any such connected component. There is at least one component of positive order. A disconnected graph cannot evade it.

Consequently **every** choice of nonempty I and these three independent replacement types creates a forced dyadic simple cycle. Lift the cycle to H by using the true four-terminal arm at every selected occurrence. It cannot visit any replacement star twice since it is a simple cycle. The exact prices of the permitted legs are
```
                 new     old    saving
D: p-c             1       3       2
S: p-s             2       2       0
S: c-s             2       3       1
S: p-c             2       3       1
Y: c-y             2       2       0
Y: p-y             2       3       1
Y: p-c             2       3       1
```
For example the old p-c path is p-v-b-c; the old c-s path is c-b-v-s. All old replacement path interiors are within their own removed pair v_i,b_i, and no intermediate hub or other terminal is used. Distinct visited replacements have disjoint interiors, and shared hubs are real cycle vertices, visited at most once. Even if the smaller cycle consists only of new legs and retained vertices, the lift is a simple physical cycle. In particular a zero-total-saving witness would be an old dyadic. Thus a witness of power D0 lifts to a real old cycle of length D0+t, with 1<=t<=2|I|. This permits **every** mixture rather than only simultaneous identical contractions. At most four of the saving legs can use a hub, since each hub has two incidences on the smaller cycle.

For a singleton choice i, write H_i=H−{v_i,b_i}. Then the three independent comparisons force the following disjunctions, using actual paths in H_i and allowing independently selected powers:
```
D: p_i-c_i path of length D0-1.
S: either p_i-c_i or c_i-s path of length D1-2.
Y: either p_i-c_i or p_i-y path of length D2-2.
```
These are simple actual physical paths; none uses the old removed arm. The absent zero-saving possibilities p_i-s and c_i-y of dyadic-minus-two are forbidden by the original graph. In particular do not replace D0,D1,D2 by one common power.

## 3. Additional true predecessor exclusions from untouched arms

A simple p_i-c_i path in H_i cannot have length T-3 for any power T: its real three-edge old route closes that cycle. If the outside path also avoids s,y and one other intact arm's interiors, it cannot have length T-7, since the exterior p_i-v_i-s-(that arm)-y-b_i-c_i has exact price seven. For p_i-y and c_i-s paths the corresponding original three-edge closures exclude T-3; a second five-edge closure through an untouched arm excludes T-5 when the opposite hub and that arm's interiors are avoided. For a path missing all vertices of the original arms except the specified endpoints, and distinct indices i,j, the exact closure price pairs are
```
p_i to p_j: 4,6   (via s or via y)
c_i to c_j: 4,6   (via y or via s)
p_i to c_j: 5,7   (via a single hub or both hubs with another arm)
p_i to c_i: 3,7   (local route or both hubs with another arm)
```
The second p-c closure requires a third arm outside the path; it is genuinely simple. A cross same-index price five is NOT asserted: it would repeat v or b. A short path of length L can meet at most L+1 distinct interior pairs, so if enough untouched arms remain, one can select a disjoint one, provided the other required hub exclusions hold. No claim is made that an unrestricted long witness must avoid those hubs.

## 4. Status

A large repeated length-three arm bank is not merely a collection of independent prices: under true degree reduction it forces a second matching of private spare contacts with all cross parent-spare edges missing, and a product of three genuine smaller-order tests per selected arm. This leaves a concrete table of forbidden and compelled actual path lengths from those contacts. The dyadic exponents of different witnesses may differ, and the short-exterior/damage guards from Pass920 are still substantive. It is not yet an absolute upper bound on m, so BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass924.js) and [receipt](check_pass924.txt) test the directed parent-collision cap, private-arm cleanup, exact leg prices, simple-cycle lifts in mixed surgeries, and the additional untouched-arm closures on physical fixtures. These checks are finite and do not assume that the fixtures themselves are true minima.
