# An incidence bound when every mark is bivalent

31 December 2026 UTC. A more detailed direct count than [the general marked radius-two test](served_radius_two.md). The only exclusions are squares, octagons and paths of lengths two and six between distinct marks. There is no order or projection input here.

## 1. Result

In a simple finite graph F assume every mark has degree two. Let M be the mark set. Among the other sites, let S consist of those of degree at least three with a marked neighbor, and let U be the rest. Write W for the sites of U having a marked neighbor. Then
\[
                           2|M|\le3|U|+3|W|.                     \tag{1}
\]
For example when all bivalents and only those sites are marked and minimum degree is two, W is empty. At least two-thirds as many sites as the bivalents have degree at least three and **no** bivalent neighbor. In this setting \(|F|\le(11/2)|U|\), since each member of S sees a mark and there are at most \(2|M|\) incidences from the marks.

In particular take a dyadic-free graph B of minimum degree at least three with a vertex x whose neighbors are all cubic. In \(B-x\) mark its old neighbors. Then, writing d for the degree of x, there are at least \(2d/3\) sites at distance greater than two from x in B. The d marks have exactly two neighbors off x and each has at least one unmarked neighbor, so there are at least d sites in S. Thus \(d\le3(|B|-1)/8\). More generally a low site off the mark set in a graph with one bivalent costs at most two sites on the right in units of \(3/2\) when using the distance conclusion.

## 2. Bare distances

Put \(H=F-M\) and call its paths bare. No vertex has two marked neighbors. In particular the components of the mark set are single sites and single edges. Each determines a link between two **different** unmarked sites, with one or two internal marks respectively. Each member of \(S\cup W\) belongs to exactly one link, and its weight is the number of marks in that link. The other end of the link is its partner. The total weight is \(2|M|\).

The following rules concern different members of \(S\cup W\). When using prices from opposite ends of different links the two indicated arms are disjoint, including the terminal marks.

* A bare path of length four forces its ends to be partners of weight one. Otherwise their first marks are different and give a six-edge path.
* At bare distance three, in the sense of any three-edge bare path, if one end has weight two the other must be its partner. Use two steps to the further mark from the weight-two end and one step from the other end.
* At a two-edge bare path, two ends of weight two must be partners, using two steps at each. Two ends of weight one cannot be partners, by the square. Adjacent weight-two ends cannot be partners either.

There is no bare path \(v_0,\ldots,v_4\) all in S. In fact this proof allows the middle site to be any unmarked site. Let z be the mark shared by \(v_0,v_4\) according to the first rule. The marks of \(v_1,v_3\) differ from z, which has only the two neighbors already specified, and differ from each other by the square through \(v_2\). Thus \(v_1,v_0,z,v_4,v_3\) with the two marks appended gives six.

Consequently every tree component of \(H[S]\) is an isolated site, an edge, a star or a double star. All other components consist of a triangle with any pendant leaves at just **one** of the corners. Indeed a square is forbidden, a cycle of length at least five gives the excluded path, any two-edge extension from a triangle gives it too and two leaves at different corners do the same. No outside site sees two triangle corners by the square.

## 3. A forest budget

Let I be the isolated vertices of \(H[S]\) and call its degree-one vertices leaves. Choose two U neighbors at each site of I, and assign each leaf to one U neighbor. The choices exist since the bare degrees at S sites are at least two. On U put an edge for each of the two-neighbor choices. This is a simple forest J by the alternating-cycle argument of [the radius note](served_radius_two.md#2-short-chains-among-the-served-sites). Regard an incidence at a vertex u of J as labelled by the corresponding site of I. Also put the assigned leaves at u as additional labels. All labels at u are different.

Two leaves assigned at u must be adjacent in \(H[S]\). Otherwise let v and w be those leaves and take their respective S neighbors \(v',w'\). They are different by the square. Then \(v',v,u,w,w'\) is the bare path excluded in §2, including its permissible unmarked middle site. So at most two leaves can be assigned at u.

For an edge of J with ends u and v and label i, consider any other label a at u and any other label b at v. These are distinct since J is simple and leaves have one assignment. The path \(a,u,i,v,b\) forces a and b to be partners of weight one. Hence if both ends have another label they each have only one other label. This proves that every component of J carries at most two assigned leaves:

* If a site has at least three labels, each adjacent site has just the connecting edge. All leaves in this tree are at that one site, at most two.
* Otherwise there are at most two labels per site and the edge incidences use twice the size of the tree minus two.

Call a leaf free if its component in J has no other assigned leaf, and paired otherwise. Give three units of credit to each I site, three to each free leaf and \(3/2\) to each paired leaf. Total credit is at most \(3|U|\), since the number of components of J is \(|U|-|I|\). Give three additional units to each W site.

## 4. Paying the weights

Each site of I or W first pays for itself, leaving at least one credit and two if it has weight one.

There is a useful restriction on a paired leaf v in an S component with at least three vertices. Let y be its S neighbor and u its assigned U site. The other leaf in its J component was assigned at a different site, since two assignments at u require an isolated S edge. Take the first edge from u toward that other site in J, with label i in I. At its far end there is a further label, so v has weight one by §3. For each S neighbor z of y other than v the bare path \(i,u,v,y,z\) forces i and z to be weight-one partners. Hence there is exactly one such z, and y has weight one as well, by the three-edge test \(i,u,v,y\). We will use this restriction without spending any of i's remaining credit, except in one specific tree case below.

1. **An isolated S edge.** If both leaves are paired in J and assigned at the same U site, they cannot both have weight two by the two-edge and adjacency rules. If the assignments are at distinct sites then any leaf paired in J with an assignment at a different site has weight one by §3. These possibilities, and the three units at a free leaf, cover the two weights.
2. **A star with \(l\ge2\) leaves.** With all leaves free the weight is at most \(2(l+1)\le3l\). If any leaf is paired the restriction gives just two leaves, both of weight one, and a center of weight one. The three units suffice.
3. **A double star with \(l\ge2\) leaves.** If any leaf has weight two, every leaf on the opposite side must be its partner by the three-edge rule. Applying this in both directions leaves just two leaves, both of weight two. Neither center can have weight two, by the two-edge rule applied with the opposite leaf. Thus in all cases the weight is at most \(l+4\), paid by all free leaves when they are all free. If a paired leaf exists both centers have weight one by the restriction, and the preceding argument excludes every weight-two leaf. The weight \(l+2\) is covered by the leaf credits unless every leaf is paired and \(l\le3\). In that case each center has just one leaf by the restriction, so \(l=2\). Pay the one missing unit from the I partner of the opposite center provided by the restriction. This partner has weight one and cannot pay for a different component because its own link fixes the center.
4. **A triangle component.** Each pendant is free, since its S neighbor has two further S neighbors. The three corners have pairwise different first marks. At most one corner has weight two by the length-two triangle arc and the adjacency rule. Every weight-one corner x has its partner off the triangle. If that partner y lies in S and has an S neighbor c different from x, then c cannot be another triangle corner, by the square through the link. Otherwise choose a triangle neighbor a of x whose mark is different from that of c. The path \(a,x,p,y,c\), with p the shared mark of x and y, and with the two marks of a,c appended, gives a forbidden six. So every such partner belongs to I or W or is a pendant at x. At most one can be a pendant, because all pendants are at a single corner. If it occurs, both other corners have weight one by the length-three bare paths to that pendant around the triangle. Thus in all cases two distinct sites from \(I\cup W\) of weight one are partners of corners. Their remaining four credits pay the three corners. Their specified partners prevent any reuse.

In the isolated edge case, a leaf paired in J with an assignment at the same U site necessarily has its own S neighbor as that assignment, so the two possibilities there are exhaustive. The extra payments in cases 3 and 4 were to different partners. All weights have been covered, proving (1).

The [shared checks](check_served.py) include 37,418 cases with all marks bivalent, allowing the empty mark set, and 45,338 choices for the selected incidence forest. See the [receipt](check_served.txt). This is a finite control on the bookkeeping.
