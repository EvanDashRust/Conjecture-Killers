# Direct deficit comparison for the four-port argument

Here is a shorter special case of [capacity rainbow](capacity_rainbow.md). It needs only the one-defect comparison at order N. There is no unrestricted-order tie-break in this proof.

Let H be simple, bipartite, with maximum degree at most three, no dyadic cycle and order at most N. Suppose it has at least one edge. Write \(a,b\) for the part sizes, \(m=|E(H)|\), and
\[
                           D=3a+3b-2m .
\]
Then \(D\ge4\). If \(a,b\ge2\) then \(D\ge6\). Isolates are allowed.

To see this, there can be no nonempty selection of incidences with every used first-side vertex cubic except at most one, and every second-side vertex of selected degree zero or two. Suppress the used vertices of the second side. The projection on the used vertices of the first side is simple by square exclusion. A dyadic cycle in it lifts to one of twice the length in H. If there is a leaf remove it, leaving at most one bivalent. The resulting graph is nonempty since an edge in a simple projection entails at least two used vertices and a vertex different from the exception was cubic. Its order is at most \(a<a+b\le N\), a forbidden one-defect comparison.

Write \(c_A\) for the number of cubic vertices on side A. If \(c_A>0\), use one binary variable per cubic vertex except one chosen vertex, and three independent variables on the three incidences of that vertex. Map to the b incidence parities at the other side. The preceding comparison says this map has trivial kernel. Thus \(c_A+2\le b\). This still holds for \(c_A=0\) if \(b\ge2\). Consequently \(m\le2a+b-2\), and similarly \(m\le2b+a-2\) when \(a\ge2\). Adding gives \(D\ge4\). When one part has size one, \(m\le\min(3,\max(a,b))\) gives \(D\ge4\) directly.

Now assume \(2\le a\le b\) and \(D\le5\). The nonnegative integers
\[
                   2a+b-2-m,\quad 2b+a-2-m
\]
sum to at most one. The first is smaller or equal, hence zero. Thus every A site has degree two or three and \(c_A=b-2\). We have \(b\ge3\), since \(a=b=2\) would give a square.

In \(\mathbb F_2^B\) factor out the span of the incidence vectors of cubic A vertices. These vectors are independent by the first comparison, so the quotient is two-dimensional. No coordinate vector has zero image. Otherwise a selection of cubic A vertices would have just one odd contact, and discarding one selected incidence there gives the forbidden selection. The two neighbors of a bivalent A vertex have different images by applying the comparison with that vertex selected. Thus coloring B by the three nonzero images, every cubic A vertex sees all three colors, since those three incidences sum to zero in the quotient.

For any pair of colors keep the corresponding B sites and join two sites across the colors whenever they have a common A neighbor. Each such neighbor witnesses only one edge, and a duplicate would be a square. The resulting bipartite graph has a real edge since \(c_A>0\), and every cycle doubles in H. Its order is at most b, so the \(D\ge4\) bound applies to it. Over the three color pairs, each B site is counted twice. Each cubic A vertex contributes three edges and each bivalent A vertex contributes one. The summed deficits of these three graphs are therefore
\[
            6b-2\bigl(3c_A+(a-c_A)\bigr)=2D\le10 ,
\]
contradicting the lower bound twelve. This proves the assertion.

In particular a connected nontrivial physical subgraph with deficit at most four is nonbipartite unless it is one edge. A connected physical bipartite subgraph of order at least five cannot have deficit five. It would have both parts of size at least two by the degree cap.
