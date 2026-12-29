# A two-label obstruction to using only the stem menus

29 December 2026 UTC. Written control for the repeated-label problem. The following construction has many internal bivalents. It is **not** a counterexample to Erdős–Gyárfás, an admissible leaf in the full-star comparison, or a proposed replacement for real slots.

There is an absolute beta>0 with the following property. One can attach a bounded induced 2-connected cell by a single edge at every vertex of an arbitrarily long bare stem. Each cell has an internal bivalent joint and two other sites with direct unit edges to the same two exterior labels, one to each. The cells come from finitely many types occurring periodically. Every two distinct sites within each cell admit passage lengths differing by one. The access from each stem site to each of the two real labels contains an integer interval of width at least beta times the largest price in that access. Nonetheless all simple cycles avoid every power of two. Arbitrarily many disjoint copies of the stem and its cells can use the **same two exterior vertices** at once and still avoid all powers.

Thus recurrence of actual names, bounded variation at every pair, a fixed positive relative width, and the availability of simultaneous replicas do not alone force a hit. The full-degree condition on other sites in a genuine leaf is consequential.

## 1. A periodic set of coordinates

Use the Haight–Ruzsa difference-basis theorem, as stated and proved in [Nathanson, The Haight–Ruzsa method for sets with more differences than multiple sums, Section 6 Example 1](https://arxiv.org/pdf/1604.03015#page=9). For some positive integer m there is a set C modulo m with C-C equal to the whole group and |4C|<m/10000. Write jC for the j-fold sumset allowing repetitions. Fix such an m once.

Take a large power of two Q>=1024m and let D be the set of residues x modulo Q for which x/Q is within circle distance 2/m of some c/m with c in C. By the triangle inequality

    |4D| <= (16Q/m+2)|4C| < 18Q/10000,      |2D| <= |4D|.

Translate D by a residue t so that A=D+t satisfies

    (2A union 4A) intersect {0,1,2,3,4} = empty.              (1)

Indeed each prohibited residue rules out at most j|jD| translates for the j-fold sum, and the total is less than Q.

Put W=floor(Q/(2m)). At every integer i choose an integer a_i in [Q,2Q) such that

    a_i + i + [0,W] and a_i - i + [0,W] lie in A modulo Q.  (2)

Choose the data periodically with period Q. To see existence take c,d in C with (c-d)/m within circle distance 1/(2m) of 2i/Q. Choose a_i so that (a_i+i-t)/Q is within 1/(2Q) of c/m modulo one. The corresponding negative sign lies within 1/(2Q)+1/(2m) of d/m. Adding any allowed offset preserves the radius 2/m for both signs. Only the *resulting* modulus Q is required to be dyadic.

## 2. The physical graph

Let T be the largest power of two at most W/32 and set h=6T. Choose Q sufficiently large that T>=4. Use two actual exterior vertices y,z common to every copy. At each site i of the unit-edge path attach a new joint x_i by one edge. Create two sites u_i,v_i adjacent respectively to y,z by one edge each. Inside that cell use three internally disjoint u_i,v_i paths:

* Two short paths of lengths h and h+1.
* A long path with midpoint x_i and both halves of length a_i-2.

On each long half choose T of its edges not incident to x_i. Retain each edge and put a separate two-edge bypass in parallel to it through one new site. Thus each half can independently gain any integer from zero through T. The graph is simple, and each cell, including its bypasses, is 2-connected. The joint has precisely two internal incidences. Within a cell every pair of distinct sites admits a unit change. Link them disjointly to different sites of a triangle by the two-fan property, stopping at first triangle contacts, and vary the triangle arc.

A route from stem site i across its own leaf to either label, avoiding the other label, has menu

    a_i+[0,T]  union  a_i+h+[0,T+1].                       (3)

It uses one long half, with an optional short path to the opposite port. In particular all increments from a_i are at most 7T+1, and (3) contains an interval of width T. For fixed m this is at least a positive constant times the maximum in (3) uniformly for large Q. Each site has its own private supporting leaf. Different choices at one stem site need not be disjoint within that leaf.

## 3. Every simultaneous cycle test

First ignore both exterior labels. The only cycles are within individual cells since the stem and the attachment edges are bridges there. A bypass triangle has length three, and the two short paths make an odd cycle of length 2h+1. All remaining cycles take the long path with its optional changes and one short path. Their lengths are

    2a_i - 4 + h + [0,2T+1].

They are greater than Q and belong to 2A-4 modulo Q by (2), using one plus sign and one minus sign at the same i. They cannot be dyadic by (1).

Any passage between the labels with no interior label, or a cycle visiting just one label, uses one of the following geometries after the labels are removed.

1. Two different stem positions i<j in one copy yield a length
   a_i+a_j+j-i+[0,14T+2], as an upper envelope for the true options. This is greater than Q and lies in 2A modulo Q by (2).
2. A single cell between different labels uses either short path for a cost in {h+2,h+3}, or the long path for a cost in 2a_i-2+[0,2T]. The long case costs more than Q and belongs to 2A-2 modulo Q. A single-label cycle cannot be confined to one cell, since there is only one spoke to each label in that cell.

Indeed a single passage cannot leave a cell into the stem and return to the same cell, as its attachment edge would repeat. It cannot change stem copies without a label. A cycle using only one label is therefore excluded by the first test. A cycle visiting both labels is the sum of two of these passage prices. Two short ones sum to an integer strictly between 8T and 16T. Two long ones lie modulo Q in 4A-e for e in {0,2,4}. A short plus a long lies in 2A-e for e in {0,2}, since even the largest combined positive offset is at most 14T+2+h+3<=W. Every sum involving a long passage exceeds Q. A power of two above Q must be zero modulo Q, excluded by (1).

This tests all actual simple cycles, even between different replicas. The numerical choice (2) by itself would not prove realizability on full ordinary leaf bodies. Here the explicit unarmed degree-two sites on the pipes and bypasses are the missing condition. The construction also explains why an argument using only lower-density sumsets on a repeated pair of labels needs more than a nonconstant bounded menu.
