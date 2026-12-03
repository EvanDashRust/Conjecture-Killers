# Toggling a specified mate with a unit change in physical length

Use the exact hard (3,3) crossing shore B of CyclicCuts.md, in a
globally least unrestricted graph which happens to be cubic. In the
physical shore B plus its two internal mates, **for either choice of
a fixed mate e there are two simple cycles through e of consecutive
lengths. One uses both mates and the other uses e alone.** The argument
addresses the specified actual edges. It does not put the even member
at a prescribed length.

Let f be the other mate. Contract no physical routes in a length count:
use the simple 3-connected cubic torso F obtained by suppressing
the two spare degree-two sites of B+e+f, recording their positions
as missing exterior contacts, called holes below. Simplicity and
3-connectivity are from the two edge-bridging extensions in
CyclablePorts.md. The hexagon and theta exceptions to the crossing
kernel already have physical dyadics on adding the mates. Put s,t
at the ends of e. There is an odd physical cycle avoiding both s,t
in B+f. Indeed deleting two ports from B leaves its original kernel
sites connected (at most two kernel edges are cut); every other
port still has a route to a kernel site, since each kernel edge
contains at most two ports. In particular the ends of f remain
connected. Any such crossing path between them has even length.

In the torso give each link its actual physical length and apply
Bruhn's finite peripheral-cycle decomposition to the odd-weight
cycle just found and the bridge containing e. Parity is a linear
functional also for these weights. An odd-weight peripheral rim
Z avoiding s,t results. Its expansion has odd length h and uses f.
It is induced in the torso, whose complementary graph M is connected.
All physical rim sites except at most the two holes have exactly
one exterior contact. A hole off the rim instead expands its owning
external link and causes no intersection. Number the physical sites
cyclically and put j=(h−1)/2.

If e is not a bridge of M, take a torso s–t path in M−e and expand
it physically. Three disjoint links from Z to that path exist by
3-connectivity and set Menger in F, since each vertex set has at least
three torso sites. Trimming excludes e. On the rim sites that have
external contacts, the matroid of disjoint links to the path is
loopless since M−e is connected, and has rank at least three.
In the order of cyclic jumps by j, deleting the holes leaves at most
two path components (or the intact cycle). If each adjacent surviving
pair were dependent, every component would be in one parallel class,
contrary to rank three. A linked pair gives two terminal paths by
replacing a path interval with the two links and either rim arc. The
arc lengths are j and j+1. Add e to both paths.

If e is a bridge of M, every rim contact belongs to the s- or the
t-component of M−e. Each component has at least two distinct contacting
rim sites: otherwise deleting its unique contact and the opposite end
of e separates it, contradicting 3-connectivity. A bichromatic pair
at jump j gives the same unit change using disjoint arms in the two
components. Suppose there is no such pair. Both holes then lie on Z.
In jump order the remaining two components are contiguous monochromatic
intervals of the two colors. If the holes were adjacent in physical
order, they would be at distance two in jump order since 2j≡−1 mod h;
one interval would consist of a single site, already impossible.

Select the color T whose interval has at most one end of f. Take U
consisting of its component of M−e and its colored rim sites. Both
holes are outside U. In physical rim order at most four edges leave
U, since rim neighbors are two steps apart in the jump order.
No exterior contact crosses. The virtual/root edge e is absent in B,
and if the interval contains exactly one end of f, f must also be
subtracted from the boundary when passing to B. The number of B
ports in U is exactly one root plus the 0 or 1 ends of f there.
Hence the induced connected subgraph B[U] has cubic deficiency
at most five. Connectivity holds because f is on Z, has no two ends
in U, and all included rim sites touch the same connected component.
By CyclicCuts.md this subgraph is a tree, and its order, equal to its
deficiency minus two, is at most three. It contains the root of that
color and at least two distinct rim contacts. Therefore the component
is that root alone, adjacent by actual unit edges to the two contacts.
The contacts are consecutive in jump order. No external edge has a
subdivision here, since both holes were on the rim.

Both contacts are distinct from the holes and have rim distance j.
Here h≥5: a three-site rim cannot have two holes and at least four
contacts. Of the two arcs between the contacts, the odd one has length
at least three. Its two central sites are consecutive in physical
order. They cannot both be holes by the preceding interval argument.
Use a central site which has an exterior contact. Its color is
opposite T as the T interval has just the two end sites. Connect it
to the opposite root in its component. From the T root use either
of its two unit spokes and the corresponding half of the odd arc.
The results are two physical simple terminal paths with the same
outside continuation and lengths differing by one. Closing by e
finishes the bridge case. All edges save e,f switch B color. Thus
parity forces precisely one of the resulting cycles to contain f.

The same construction uses a root edge between the two spares in
place of e and just one prescribed mate f in the shore, provided the
spares subdivide distinct kernel edges. The two omitted mate ends
then serve as the two holes. The identical six-port count applies,
so two consecutive simple spare-to-spare paths toggle precisely f.
When the spares are adjacent on one kernel edge u−x−y−v, delete x,y
and use u,v as the new opposite spares as in MateSwitches.md. The
virtual uv restores the original kernel edge; after suppressing
the two unused mate ends the new torso is the original kernel with
just the f edge-bridging extension, hence simple and 3-connected.
The crossing graph is connected, inherits the cyclic-deficiency
bound and contains a path between the ends of f after deleting u,v:
the original kernel minus u,v is connected, except that subdivided
edges with ends u,v could leave components. The only kernel edge
with these ends was the edge restored by the virtual uv; it carries
no remaining port. On every other edge, every surviving port can
still reach its surviving kernel endpoint. Apply the same two-hole
argument and extend the two paths by xu and vy, a common two edges.
Thus both the terminal switch and the marked cycle switch hold
for either placement of the spares.

An immediate shorter off-rail test is independent of this theorem.
If a two-mate cycle R visits at least one spare, any disjoint physical
hexagon has five disjoint links to R by NineDetourIdentity.md.
Three of their hexagon feet lie in the same parity triple. Among these
three, two link to the same rail. Their hexagon arcs have lengths two
and four, giving two genuine two-mate cycles differing by two while
fixing the opposite rail.
