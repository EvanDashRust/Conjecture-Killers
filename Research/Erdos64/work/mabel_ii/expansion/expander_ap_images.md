# Two shifts at each of two scales

2 January 2027 UTC. The [mixed image estimate](ap_mixed_images.md#1-setting) gives a stronger count if the empty portions of its two price ranges are compared before adding the populations. We keep every hypothesis of that result and its permission for labels to be on the path outside the corresponding interval. In its notation,
\[
                  \boxed{\qquad h+l\le 2m/3+o(m).\qquad}         \tag{1}
\]

## 1. The sets

Write \(H^+,H^-\) for the two sets of integer positions \(i+p_i,i-p_i\) contributed by arms costing more than K. Write \(L^+,L^-\) for the corresponding sets of positions from the remaining arms. Use the omissions of [the two-population proof](ap_mixed_images.md#2-images-and-the-possible-mixed-collisions), with the collars at the ends of intervals increased to \(10U\), where U is the least power above \(2m^{1-\alpha}\). This still removes \(o(m)\) stations. These sets have sizes h,h,l,l up to \(o(m)\), by the same-sign pair counts there. Indeed equal entries would give disjoint pairs of entries within their buckets at least half the excess over the set size, and each of the pure same-sign pair counts is \(o(m)\).

Let W be a fixed power greater than \(2K\). We use the following pairwise intersection bounds. All sets and their indicated translates are in an integer interval of size \(m+o(m)\).

* \(L^+\) meets each of \(L^-+W,L^-+2W\) at \(o(m)\) positions.
* For each \(V\in\{U,2U\}\), the sets \(H^+,H^-+V\) meet at \(o(m)\) positions. Each of \(L^+,L^-+V\) has intersection of size \(o(m)\) with **each** of those two H sets. No claim is made about the intersection of the two L sets at this shift.

For the first bullet use the small-price projection with either fixed shift. For the high-high and mixed comparisons, the [mixed collision proof](ap_mixed_images.md#3-a-mixed-list) applies to each choice of V. It uses \(V>2m^{1-\alpha}\) and \(V=O(m^{1-\alpha})\), so the same bin and group estimates apply at \(2U\). At the additional orientation \(L^+\) against \(H^-+V\), reflect the rail and its intervals together. This interchanges the plus and minus roles about a single common coordinate. The same stations still have their labels off their own intervals. A possible short end interval merely moves to the other end. All collars, bin counts and pair estimates in that proof are unchanged. These are four individual applications of actual price comparisons. No choices from different shifts have to coexist on one simple path.

## 2. The comparison

Put \(t=m-2h-l\). For each \(V=U,2U\), almost all of both \(L^+\) and \(L^-+V\) lie outside \(H^+\cup(H^-+V)\), a region of size at most \(m-2h+o(m)=l+t+o(m)\). Hence
\[
         |L^+\setminus(L^-+V)|,\quad |(L^-+V)\setminus L^+|
                                     \ \le\ t+o(m).
\]
It follows that
\[
 \begin{split}
       |(L^-+U)\setminus L^-|
       &= |(L^-+2U)\setminus(L^-+U)| \le 2t+o(m),\\
       |L^+\cap L^-| &\ge l-3t-o(m).
 \end{split}
\]
The second line loses at most t more by passing from \(L^-+U\) to \(L^+\).

At the small shift, the union \((L^-+W)\cup(L^-+2W)\) has size at most \(m-l+o(m)\). Therefore
\[
 \begin{split}
        |L^-\setminus(L^-+W)|
           &= |(L^-+W)\setminus(L^-+2W)|\le m-2l+o(m),\\
        |L^+\cap L^-| &\le m-2l+o(m)
 \end{split}
\]
by the first bullet. Comparing gives \(l-3t\le m-2l+o(m)\), or (1) by the definition of t.

[The check](expander_ap_images_check.py) and [receipt](expander_ap_images_check.txt) test the finite set inferences. All graph-theoretic and numerical inputs to the mixed collision argument are still required.
