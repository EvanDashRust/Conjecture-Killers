# Pass 166 addendum — incomplete general carving-width-six frontier

With general carving width five now closed by independent full audit, the next bounded case is width six **with triangles allowed** (distinct from the triangle-free case already settled in Pass 161). Start the target-complement grammar at degree 3–6 leaves, target {4,8,16,32}, packed index and strengthened signature-count/Hall screens. This is a bounded prefix, not closure.

- 2,501 admitted states, state cap reached after 66 fully expanded rows.
- 5 three-stub, 55 four-stub, 378 five-stub and 2,063 six-stub states.
- 2,224 state-pair visits, 7,437 pair-cut sizes; 2,415 count rejects, 2,446 all-Hall rejects.
- 79,365 actual labelled joins, 9,647 duplicate-edge rejects, 53,613 target-cycle rejects, 16,105 accepted, 2,497 new states.
- No target-free empty cut. This is **not** a width-six theorem.

A prospective terminal invariant analogous to the width-five proof uses single-pair complement covers at d3/4 and triplet complement covers at d5/6: a six-stub child must link to an e-stub sibling by at least ceil(e/2) edges. The initial partial bank has respectively 6,58,1,075,5,874 raw pair/triplet signature patterns, and minimal cover counts 3,7,126,165. Only one six-stub state is terminal relative to this provisional invariant. Its preservation is not proved. The previous triangle-free width-six theorem and the new general width-five theorem do not by themselves imply the next general width-six case.

The compact 2,501-state checkpoint was independently restored by every quotient-key and raw-mask hash. Replay `node GeneralCarvingSixFrontier.js --resume=GeneralCarvingSix2501.json --audit` verifies the checkpoint and recomputes the provisional invariant; or resume with an explicit state/time cap. Unrestricted Erdős #64 remains open.
