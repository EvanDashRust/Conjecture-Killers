# A factor of two from three external neighbors

Let X be finite, connected, simple and **square-free**. Choose
distinct terminals s,t. Write d,b for the minimum and maximum
number of edges of a simple s,t path. Choose k exceptional
sites outside the terminals, of arbitrary degree. Assume

> Every nonempty set of vertices avoiding the two terminals
> and all exceptions has at least three distinct outside neighbors.   (T3)

Then
\[
                    b\ge2d-1-6k.                            \tag{1}
\]
For X 2-connected (at least three vertices) one has
\(b\ge2d+1-6k\). No order cutoff, dyadic conjecture, finite
replay, forbidden octagon or degree cap is required. The
constant is chosen for a short induction. The hypothesis is
on sets, and checking singletons alone would not justify the proof.

In particular if X is a subgraph of a 3-connected H, let z count
sites of X missing any incidence of H. Take these as exceptions
off the terminals. A witness against (T3) without these sites
would also have at most two external neighbors in H. If H has a
site outside X, there are at least three sites outside the witness
(two terminals and that site), impossible. Otherwise add at most
one more exception to ensure the same fact, treating a single
edge directly. Thus
\[
                         b\ge 2d-7-6z                         \tag{2}
\]
even if H itself has squares. For a finite subgraph of an infinite
graph without any nonempty finite set behind at most two sites,
take just the incidence losses, without the extra exception.

## Proof dependencies and notation

First prove the 2-connected assertion by induction on order.
The reduction and the ends below incorporate a separate review.
For the internal intervals see the [transport proof and review](marked_transport_review.md).
It specifies the subarguments used from [multiple losses](two_spare_detour.md)
and the earlier papers and checks the case of no losses as well.
Use C on a set for six times its number of exceptions or write
\(C(i)=6i\). A **paid site** is an original exceptional site.
A **port** here means an arm attachment on the left or the right
of the [pruned core](core_detour.md#core-and-arms), or a member
of a cut pair. A port may also be paid. Only interior paid sites
are charged.

For a private piece m,B are its minimum and maximum, with
\(\sigma=B-2m+1\). Left arms have minima \(a_i\) and surpluses
\(\sigma_i\), right arms \(b_j,\tau_j\). We always concatenate
actual simple paths. Maxima in different inequalities may be
attained by different paths. The three-contact version of the
private estimate is proved in the [transport review](marked_transport_review.md#private-pieces-and-three-contacts).

For separating pairs use a maximal chain containing an interior
pair, ordered by the open side at s, with source and sink adjacent
to the two port sets only for ordering. Use the
[list of steps](core_budget.md#the-steps-and-the-numbers)
including pair resources, and the [clean and unrestricted data](full_transport.md#two-estimates-at-the-same-cut).
At each cut let \(f_i,F_i\) be shortest and longest lengths from
the prefix terminal to site i avoiding the other site, \(U_i\)
the unrestricted maximum and \(Z=f_1+f_2\). Put
\[
 H_0=F_1+F_2-2Z,\quad\Phi=\max U+\min F-2Z,\quad
 \Psi=U_1+U_2-2Z,\quad I=\max(\Phi,H_0+1),\quad
 O=\min(\Phi,\Psi-1).
\]
A gap gives \(I'\ge O-C\) and a listed internal step gives
\(O'\ge I-C\), with the debit on the open interior used.
At a two-port end the raw arms give \(I\ge-1-C\), so after
the first step \(O\ge-1-C\) including the step charge.
Here are the reduction, large ends and composition.

## Private pieces and pruning

Use a counterexample of least order, over all paid-set sizes. The nonempty set outside the terminals implies \(k\ge1\). A violation has \(b\le 2d-6k\), so \(d\ge6k\) and \(st\) is absent.

For a private piece with ends \(u,v\), its interior omits both original terminals and retains every original incidence there. Every nonempty interior contains a paid site by the two-neighbor test. Adding the contact edge makes the piece 2-connected by the one-deletion test in the original graph, with a lone edge handled separately. Its blocks form a chain. In a nonbridge block, every site other than the two chain ends retains all original incidences, so the same outside-neighbor condition holds for the block with those ends as terminals. In particular the block has \(j\ge1\) paid sites off its chain ends. Induction gives maximum minus twice minimum at least \(1-6j\). All applications are proper, including the disconnected initial case where another component is omitted.

A bridge contributes \(-1\). Every junction of consecutive bridges must be paid, since it has just two neighbors in the original graph. Such junctions are outside the nonbridge interior counts. With \(n\) nonbridge blocks and \(h\) such junctions, there are at most \(n+1+h\) bridges. Summing in series gives
\[
 \sigma=B-2m+1\ge -6\sum j-h\ge -6i
\]
for \(i\) paid interior sites. The only private piece with zero paid interior sites is a bare edge. No zero-defect induction or order threshold is needed.

If deleting the terminals disconnects the graph, each component sees both terminals. One with \(j\le\lfloor k/2\rfloor\) gives \(b\ge2d-1-6j>2d-6k\). Otherwise the pruning in [core_detour](core_detour.md) applies directly. A discarded component cannot miss both port types by original 2-connectivity. Bundle the component, its edges to the attachment, all its represented arms and any old same-side arm at the attachment. This preserves all interior incidences and disjointness. A terminal path projects to an arm, a core path, and another arm. Therefore both port sets have size at least two, there is no one-site separator, and after each single core deletion all components meet both surviving port sets. No arm is deleted at a large side.

## Common ports, charts and geometry

For core paths of length \(h\) from \(i\in L\) to \(j\in R\),
\[
 z_{ij}=d-a_i-b_j,\qquad z_{ij}\le h\le 2z_{ij}+c-\sigma_i-\tau_j,
 \qquad c=2-6k,\qquad 2c+C(k)=4-6k\le-2.
\]
Two common ports are ruled out by summing opposite orientations, using \(z_{xy}+z_{yx}=z_{xx}+z_{yy}\le0\). For just one common port \(x\), a leaf interior avoiding \(x\) contains distinct ports \(i,j\) of opposite types. Use a fixed prefix from \(x\) to its junction and a path through either of the two ports to the other. In a single block use the same two-fan directly. The two lengths total at least \(2z_{ij}+2\), yet at most \(2(z_{ij}+z_{xx})+2c+C(k)\). The arms at \(x\) are distinct and their interiors disjoint.

For a cutvertex take two leaf blocks and one port of each type in each leaf interior. A two-site separator for these four sites must hit both local paths avoiding the junctions. Its one deletion per leaf must be a chosen endpoint by 2-connectivity of that leaf, and opposite-type deletions leave the other pair joined. If instead there is no interior separating pair, [fixed_chart](fixed_chart.md) applies directly. The selection and [chart_ports](chart_ports.md) proofs use no port degree bounds. In either case the two charts yield the two traversals \(x,d,w,c\) and \(w,c,x,d\) after labeling. Their four outer legs repeat one matching and their middle legs give the other. For shortest proper matching sums \(p,q\), \(A=\min(p,q)\), the unrestricted length sum is at least \(2A+\max(p,q)\). The upper bound is \(2A+2c+C(k)\), because both matching sums of the \(z\)'s coincide and are at most \(A\). Thus the core is 2-connected with disjoint sides and an interior separating pair.

The open-side ordering, pocket allocation and interval geometry in [overlap_inner](overlap_inner.md), [pair_pockets](pair_pockets.md) and [overlap_run](overlap_run.md) use only 2-connectivity and maximality here. Use the auxiliary terminal edges just for ordering. A non-whole separator of two consecutive disjoint interfaces strictly refines the chain by the last-first crossing argument. Their cap is 2-connected. In an overlap removing the stationary site leaves the moving ends in one block, possibly a bridge, since a separating junction would refine the chain. Each off-block component attaches internally and sees the stationary site. Do not import any stronger cap connectivity or a blanket minimum degree assertion for paid sites. A site may persist through several pairs, but open interiors and pockets are disjoint. At a two-port extreme without a rung, a private first overlap would leave the departing port and moving interior stranded by deletion of the arriving port in the core. Thus there is no private gap before the first step. The interior pair ensures distinct first and last steps.

## First steps

Let \(C=6i\) on the paid interiors used by an end. With the usual clean data \(f,F\), unrestricted maxima \(U\), and \(Z=f_1+f_2\), put
\[
 \Phi=\max U+\min F-2Z,\quad \Psi=U_1+U_2-2Z,\quad
 O=\min(\Phi,\Psi-1).
\]
At a two-port end \(I\ge H_0+1\ge-1-C_{\rm arms}\) on the raw arms. The first listed step gives \(O\ge-1-C\) by the local transport estimates. At a larger end use the components off the first pair meeting the left ports, their incidences into the pair, and the left arms. Exclude the pair edge and pockets. Write \(B_i=2a_i-1+\sigma_i\).

If both exits are left ports, a further port's component gives a route of length \(h\ge2\) between them. Thus \(U_i\ge B_j+h\) in either direction, \(F_i\ge B_i\), and \(f_i\le a_i\). This gives \(\Phi\ge h-2-C\), \(\Psi\ge2h-2-C\).

### Exactly one exit is a left port

Call it \(a\), with other exit \(w\). In the core end region \(E-w\), trim the block tree to support \(a\) and the left ports. The graph is connected since every original component of this region off the pair sees both exits. Use a leaf away from \(a\), rooting at \(a\) and allowing the junction \(u=a\), including the single-block case. Its interior contains a left port \(i\) and a site \(v\) with a contact to \(w\), since without a contact deletion of \(u\) strands the interior and its discarded branches in the core. The contact is an edge or a transit through an unported discarded component. Its interior has no right ports either and retains all original incidences. Write its minimum and maximum as \(q,Q=2q-1+\lambda\). Then
\[
 \sigma_a+\sigma_i+\lambda\ge-C,\qquad \lambda\ge1-q.
\]

Use \(r=\operatorname{dist}_{B-u}(i,v)\) within the chosen block with \(u\) removed, permitting \(i=v\). A simple route from \(v\) through \(i\) to \(u\), and separately one from \(i\) through \(v\) to \(u\), each has length at least \(r+1\) by the two-fan lemma. For a bridge \(i=v\) and the assertion is direct. Continue from \(u\) to \(a\) outside the block, possibly with zero length. Then
\[
 \begin{aligned}
 U_w&\ge B_a+Q+r+1, &F_a&\ge B_i+r+1,\\
 F_w&\ge B_i+Q+r, & f_a&\le a_a,\qquad f_w\le a_i+q+r.
 \end{aligned}
\]
The avoiding distance matters when \(u=a\), since the clean route to \(w\) must miss \(a\). Hence
\[
 \begin{aligned}
 U_w+F_a-2Z&\ge -1+\sigma_a+\sigma_i+\lambda\ge-1-C,\\
 U_w+F_w-2Z&\ge 2q-3+\sigma_a+\sigma_i+2\lambda\ge-1-C .
 \end{aligned}
\]
Thus \(\Phi,\Psi\ge-1-C\) and \(O\ge-2-C\), with no assumption on the degree at \(a\).

### Neither exit is a left port

The disjoint end region \(E\) satisfies the one-deletion and separator tests of [disjoint_core](disjoint_core.md). Any component after one deletion sees a surviving exit by core 2-connectivity. If it misses surviving left ports, deleting the other exit as well gives an earlier separator. Deleting one exit alone leaves a connected graph. The selected charts give \(\Psi\ge\sigma_c+\sigma_d-2+\max(p,q)\ge-C\), already enough.

Suppose \(\Phi\le-3-C\), with \(F_x=\min F\) at the exit \(x\) opposite \(w\). For any distinct left ports \(c,d\), put \(S=\sigma_c+\sigma_d\), \(z_i=f_x-a_i\), \(p_i=f_w-a_i\), and \(S_i=\max\{|P|:P\text{ joins }x,i\text{ in }E-w\}\). Then \(S_i\ge z_i\). For each available order the clean comparison gives
\[
 \begin{aligned}
 S_d&\le z_c-1-C-S-e &&(x,d,w,c),\\
 S_c&\le p_d-1-C-S-e' &&(w,c,x,d).
 \end{aligned}
\]
Here the excesses are over \(z_d+p_d+p_c\) and \(p_c+z_c+z_d\) respectively. For example extend the first traversal in reverse by \(B_c\) and add \(F_x\ge B_d+S_d\). Other ports internal to legs cause no interference. Always \(C+S\ge0\).

Trim \(E-w\) to the blocks supporting \(x\) and all left ports as in [weighted_first](weighted_first.md). The omitted branches have no terminal ports and give genuine private contacts. Each leaf interior away from \(x\) has a port by trimming and a contact to \(w\) by deletion of the junction.

* A single block is nonbridge. An \(x,d\) path through \(c\) gives \(S_d\ge z_c+1\) for the selected traversal, impossible.
* Two leaf interiors away from \(x\) supply both \(x,d,w,c\) and \(x,c,w,d\) by routing from the junction through the first port to a contact and from the other contact to the second port inside its leaf interior. This works for coincident junctions. Summing the first inequality in both directions contradicts \(S_c+S_d\ge z_c+z_d\).
* Otherwise two leaves remain, one with \(x\) in its interior. That interior contains a left port \(d\), since otherwise its junction together with \(w\) separates the two sides of \(E\). An order \(x,d,w,c\) is available for some opposite leaf port \(c\). Indeed if there is a contact outside the opposite leaf interior at a site other than \(x\), reach it through \(d\) and return via \(w\) into the opposite leaf. Otherwise both contacts of the selected chart traversal \(x,d',w,c'\) are in the opposite leaf interior. Its prefix already uses both junctions, so \(c'\) is in that interior. Replace the prefix up to the first junction by a path through \(d\), and use \(c=c'\). This last possibility is why one should not simply assume a contact in the leaf containing \(x\).

Let \(t\) be the longest length from \(x\) to the opposite junction, and \(q,Q=2q-1+\lambda\) the lengths of a contact in that opposite leaf interior. Continuing from the junction via the contact site to \(c\) gives \(S_c\ge t+1+p_c-q\). The long contact followed by a path through \(c\) to the junction, then on through \(x\) to \(d\), gives the second order with \(e'\ge Q-q\). These fans allow the contact site to equal \(c\), and the junctions to coincide. Thus
\[
 a_c-a_d\le-1-C-S,\qquad
 a_d-a_c\le-1-C-S-t-\lambda .
\]
Both right sides are negative since \(C+S\ge0\) and \(C+S+\lambda\ge0\) by disjoint interiors. This proves \(\Phi\ge-2-C\), hence \(O\ge-2-C\), uniformly including \(i=0\).

## Joining

With the intervening transport proved in [the local calculation](marked_transport_review.md), use the left input at the last step against the reflected right output. All charges come from disjoint interiors. Consequently
\[
 2(b-2d)\ge-4-6k>-12k\qquad(k\ge1),
\]
contradicting the violation. The first-step proof uses neither a degree-two port nor the small-order or spare theorems from the original end arguments.

Explicitly, at the join we have \(Z_L+Z_R\ge2d\) by the two
shortest clean comparisons. If \(I_L=\Phi_L\), extend each side's
maximum unrestricted path by the opposite clean maximum at its
actual last port. The two resulting paths have total length at
least \(2(Z_L+Z_R)+\Phi_L+\Phi_R\). Otherwise extend each of the
two clean left maxima by the corresponding right unrestricted
maximum. Their sum is \(2(Z_L+Z_R)+I_L-1+\Psi_R\). Each new
path is simple since the two sides meet just at the cut pair and
one part avoids its unused port. Thus \(2(b-2d)\ge I_L+O_R\)
as used above.

## Connected version

Keep the blocks on the s,t chain. Each component discarded has
a single attachment on that chain and contains an exception by
(T3). Mark the attachment if internal, using one of those
exceptions to pay for it. This adds no net exceptions, even
when several attachments coincide. In the chain (T3) persists
because sets tested miss every attachment, including terminals.
Use the 2-connected result for its nonbridge blocks and count the
bridge runs just as in the private-piece argument. The maximum
and minimum are unchanged by trimming. This proves (1).
