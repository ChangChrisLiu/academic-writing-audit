# CVPR 2026 oral reading: 051–070

All twenty assigned sources have complete Abstract/Introduction readings and direct inspection of 44 figures. The individual JSON records preserve the actual section boundaries, figure pages, caption-only coverage, and PDF hashes. These observations concern how these papers make their arguments; they neither explain oral selection nor imply that uninspected experiments or appendices were audited.

## What makes the problem specific

The strongest openings identify information that the existing representation loses. INSID3 separates useful within-image spatial grouping from positional bias that damages cross-image matching. Learning Convex Decomposition separates a continuous, learnable feature field from the later discrete choice of convex components. Latent Concepts separates global scene context from detector-generated candidate regions. Molmo2 starts with the need to locate events and maintain identities, then motivates coordinates, timestamps, and object IDs in the supervision. These are transferable reasoning moves when the missing information can be named precisely; simply listing more modules would not reproduce the argument.

Several papers make a different distinction: a desirable outcome can conceal a failure in its measurement. InfiniBench must establish that generated scenes satisfy constraints before treating model errors as spatial-reasoning failures. LATA must retain coverage while shortening prediction sets, so accuracy alone is insufficient. MARCO shows why sparse keypoint accuracy can coexist with poor dense correspondence coverage. MeshSplatting separates attractive rendered images from useful mesh geometry. Their introductory figures are most useful when they expose these competing requirements rather than repeat the final score.

## Figures that answer different questions

InfiniBench's generation comparison supports scene validity, while its pipeline establishes the controllable interventions. Those are prerequisites for, not replacements for, downstream model diagnosis. Learning Convex Decomposition plots geometric quality against the number of components, making granularity an explicit comparison variable. LATA's double-dipping experiment illustrates an empirical coverage failure; the separate weak accuracy/size correlation cannot prove that the two objectives are independent. Learning Eigenstructures uses its probe-family visualization to reveal that removing an explicit differential operator still leaves a consequential design choice in the training probes.

Some principal figures are explanations rather than evidence of success. The human analogy in Analogical Concept Learning introduces an operational prediction task, not a demonstrated account of human cognition. Mapping Networks illustrates an optimization pathway; reducing trainable coordinates does not directly establish proportional savings in stored weights or computation. MAGICIAN's rendered channels explain how unknown occupancy, occlusion, and novelty affect planning reward; selected trajectories do not prove globally optimal exploration. Molmo2's aligned collection/output rows connect annotations to capabilities, while its attention mask separately makes packing constraints inspectable.

The physical-system papers need another separation. MetaSpectra+ connects optical design to captured spectral, HDR, and polarization examples, but its two configurations are HS+HDR or HS+polarization, not simultaneous recovery of all three. Its horizontal/vertical polarization measurements do not establish full polarimetry. MAMMA's multiview contact examples motivate dense correspondence and visibility handling; its held-out marker comparison is the stronger accuracy evidence. The reported 0.862 mm is a difference from the mocap baseline, not an absolute reconstruction error.

## Scope that must survive compression

LDP-Slicing's formal privacy unit is the pixel; visually obscured faces do not automatically establish whole-image identity protection. The registration paper distinguishes strict diffeomorphic and relaxed deformable regimes; a smooth-looking grid cannot certify invertibility. The fundamental-matrix paper distinguishes an exact special seven-point configuration from its practical five-point heuristic and early fitting refinement. Aerial navigation's selected successful sequence illustrates how memory can help, but does not convert a low unseen-environment success rate into deployment reliability. MEDIC-AD's hospital follow-up study evaluates captioning against annotations, not prospective patient outcomes. Its localization maps also do not by themselves validate explanation faithfulness.

A few source inconsistencies affect interpretation and remain explicitly recorded: Mapping Networks pairs a 99.5% parameter reduction with an approximately 500× description; MARCO gives inconsistent improvement magnitudes; MDCS-MoAME has differing patch sizes in its figure and method text; and MEDIC-AD's plotted Improved score differs from its table. These do not replace the central reading lesson: a compact claim must retain its denominator, regime, and measurement definition.

## Exact direct visual coverage

| Paper | Figures and PDF pages |
|---|---|
| 051 | 1 p1; 9 p7 |
| 052 | 1 p1; 4 p4 |
| 053 | 1 p2; 4 p8 |
| 054 | 1 p2; 4–5 p6 |
| 055 | 1 p1; 7 p6 |
| 056 | 1 p1; 3 p3 |
| 057 | 1 p4; 6–7 p7 |
| 058 | 1 p1; 3 p7 |
| 059 | 1 p1; 2 p3 |
| 060 | 1 p1; 5 p8 |
| 061 | 1 p1; 3 p4 |
| 062 | 1 p1; 7 p8 |
| 063 | 1 p1; 3 p4 |
| 064 | 1 p1; 2 p2 |
| 065 | 1 p1; 2–3 p4 |
| 066 | 1 p1; 4 p7 |
| 067 | 1 p1; 3 p7 |
| 068 | 1 p1; 7 p8 |
| 069 | 1 p1; 5 p8 |
| 070 | 1 p2; 2–3 p5 |
