# CVPR 2026 oral reading: assigned entries 001–010

Coverage: **10/10 assigned papers** have a complete abstract and Introduction reading, plus actual rendered-page inspection of the principal figures and the method/result visuals needed for the central argument. This is the assigned ten-paper batch, not the whole CVPR oral inventory. Full method and appendix coverage is not claimed. PDFs stayed in the private temporary source directory; no repository files were changed. Each JSON records the exact PDF SHA-256, section boundary, viewed figures and reading limits.

## What the papers are trying to establish

| ID | Central question and decisive connection | Main visual contribution |
|---|---|---|
| 001 | Can a text edit change 3D geometry while preserving identity? Native 3D attention provides a correspondence/structure signal to reuse. | Token and spectral maps make the representation premise visible; aligned multi-view comparisons test its downstream consequences. |
| 002 | Why do reconstruction benchmarks need these materials? Their optical behavior violates assumptions that ordinary datasets conceal. | Material-controlled examples and reconstruction comparisons connect dataset design to a specific failure. |
| 003 | Can monocular mapping retain moving geometry after its observation? Rigid primitives allow earlier observations to be transported through time. | Time-aligned observed/reconstructed rows and the closing-drawer view define persistence operationally. |
| 004 | Can a short reusable code specify varied but consistent styles? A learned style distribution supplies reproducible conditioning. | Within-code groups separate content variation from style consistency; training and inference are separately mapped. |
| 005 | Can discrete posterior modeling help where classification is uncertain? The finite label space makes diffusion tractable. | Data/resolution axes test the motivating condition; a second plot makes repeated-inference cost explicit. |
| 006 | Does presentation affect safety beyond depicted content? An observed style sensitivity motivates a separate enhancement stage. | An outcome contrast motivates the question; the pipeline separates probing from refinement. |
| 007 | Why do edits become weak or destructive? Random and fixed references fail differently, motivating aligned references. | A three-condition diagnostic comparison is the clearest bridge from failure to the proposed constraint. |
| 008 | How should negative labels adapt to unknown near/far OOD regimes? Descriptions and similar labels serve different distributions. | Cache/scoring separation explains test-time adaptation; mixed schematic/data panels justify selective labels and weighting. |
| 009 | Can a model follow the user's instruction despite injected data instructions? Instruction provenance is a more suitable steering target than harmfulness. | Probe plots precede intervention plots; explicit user/attacker outcomes expose the utility cost that motivates the final method. |
| 010 | How can tactile input help without damaging existing action behavior or arriving too late? Contact-dependent injection and faster tactile updates solve different problems. | Architecture locates the switch; task phase strips clarify the evaluated endpoints. |

## Lessons for existing prose and figure skills

**Make the decisive connection explicit.** The reusable element is the reasoning that links a demonstrated failure to a necessary design property. For example, 007 compares random, fixed and aligned references; 010 separates modality interference from latency. A list of prior methods or components cannot replace that link.

**Allow a solution to create a subordinate question.** ANTS first needs grounded descriptions, then explains why descriptions remain insufficient near ID classes. ARGUS first establishes steering, then shows its utility cost. This produces a connected argument without requiring identical paragraph counts.

**Choose Figure 1 by the question it must answer.** The batch includes a capability demonstration (003), a dataset overview (002), a quantitative preview (005), a feature-space motivation (008), and a method/task overview (010). ARGUS's first numbered figure appears on page 5 after the experimental question is established. These are different legitimate functions, not interchangeable templates or evidence that a first-page figure is always required.

**Keep the meaning of an encoding stable.** 4DPM carries object colors through segmentation, alignment and replay. ARGUS links early/middle/late layers to three defense stages. AT-VLA maps phase and rate distinctions onto separate inputs and a visible gate. Such mappings help readers trace objects or operations; their value comes from the reasoning task, not a preferred color palette.

**Match comparison alignment to the claim.** Paired viewpoints address 3D consistency; within-code image groups address style consistency; regime axes address uncertainty-dependent gains; task phase strips clarify partial versus complete execution. Successful demonstrations establish what happened in those examples. They do not establish frequency, latency or comparative advantage without the corresponding measurements.

**Distinguish a visible observation from its interpretation.** CoTyle's unscaled radar chart is conceptual positioning. ANTS's projected feature distances are not original-space distance proof. Attention overlays in AT-VLA and probe accuracy in ARGUS support narrower observations than claims about destroyed knowledge or model awareness. The prose should state the inference and then identify the experiment that tests it.

**Do not adopt overclaiming as a writing pattern.** The notes retain counterevidence: CoTyle's diversity tradeoff, an ASO result decline, category-specific AnchorFlow performance, and AT-VLA's assisted baseline starts and disagreement between its main and ablation tables. 3DReflecNet also mixes shape/instance counts and states an IOR trend inconsistent with its reported PSNR direction. These are boundaries on interpretation, not reasons to discard the useful argumentative structure.

The user's usual six-sentence abstract and concise, connected prose remain drafting defaults. This small, program-selected batch supports conditional lessons about explanation and evidence. It does not show that any layout or wording pattern causes oral acceptance.

## Exact visual coverage

| ID | Figures actually viewed | Caption/prose-only figures |
|---|---|---|
| 001 | 1–9 | None in main paper |
| 002 | 1–5, 11–12 | 6–10 |
| 003 | 1–5 | None in main paper |
| 004 | 1–8 | None in main paper |
| 005 | 1–4 | None in main paper |
| 006 | 1–2 | None in main paper |
| 007 | 1–4 | 5–8 |
| 008 | 1–3, 6 | 4–5, 7 |
| 009 | 1–3 | None in main paper |
| 010 | 1–4 | None in main paper |

No supplementary figures or videos were inspected. Relevant main-paper tables were also inspected where they carried the results rather than a figure: 006 Tables 1–4, 008 Tables 2–4, 009 Table 1, and 010 Tables 1–3. Other tables encountered on inspected pages are not claimed as an independent comprehensive table audit.

## Primary source and oral-evidence links

- **cvpr2026-001**: [3D-LATTE: Latent Space 3D Editing from Textual Instructions](https://openaccess.thecvf.com/content/CVPR2026/html/Parelli_3D-LATTE_Latent_Space_3D_Editing_from_Textual_Instructions_CVPR_2026_paper.html); [official oral entry](https://cvpr.thecvf.com/virtual/2026/oral/40368).

- **cvpr2026-002**: [3DReflecNet: A Large-Scale Dataset for 3D Reconstruction of Reflective, Transparent, and Low-Texture Objects](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_3DReflecNet_A_Large-Scale_Dataset_for_3D_Reconstruction_of_Reflective_Transparent_CVPR_2026_paper.html); [official oral entry](https://cvpr.thecvf.com/virtual/2026/oral/40310).

- **cvpr2026-003**: [4D Primitive-Mache: Glueing Primitives for Persistent 4D Scene Reconstruction](https://openaccess.thecvf.com/content/CVPR2026/html/Mazur_4D_Primitive-Mache_Glueing_Primitives_for_Persistent_4D_Scene_Reconstruction_CVPR_2026_paper.html); [official oral entry](https://cvpr.thecvf.com/virtual/2026/oral/40358).

- **cvpr2026-004**: [A Style is Worth One Code: Unlocking Code-to-Style Image Generation with Discrete Style Space](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_A_Style_is_Worth_One_Code_Unlocking_Code-to-Style_Image_Generation_CVPR_2026_paper.html); [official oral entry](https://cvpr.thecvf.com/virtual/2026/oral/40271).

- **cvpr2026-005**: [Advancing Image Classification with Discrete Diffusion Classification Modeling](https://openaccess.thecvf.com/content/CVPR2026/html/Belhasin_Advancing_Image_Classification_with_Discrete_Diffusion_Classification_Modeling_CVPR_2026_paper.html); [official oral entry](https://cvpr.thecvf.com/virtual/2026/oral/40273).

- **cvpr2026-006**: [Adversarial Style Optimization: Enhancing VLM Jailbreaks by GRPO-based Stylistic Triggers Optimization](https://openaccess.thecvf.com/content/CVPR2026/html/Luo_Adversarial_Style_Optimization_Enhancing_VLM_Jailbreaks_by_GRPO-based_Stylistic_Triggers_CVPR_2026_paper.html); [official oral entry](https://cvpr.thecvf.com/virtual/2026/oral/40299).

- **cvpr2026-007**: [AnchorFlow: Training-Free 3D Editing via Latent Anchor-Aligned Flows](https://openaccess.thecvf.com/content/CVPR2026/html/Zhou_AnchorFlow_Training-Free_3D_Editing_via_Latent_Anchor-Aligned_Flows_CVPR_2026_paper.html); [official oral entry](https://cvpr.thecvf.com/virtual/2026/oral/40380).

- **cvpr2026-008**: [ANTS: Adaptive Negative Textual Space Shaping for OOD Detection via Test-Time MLLM Understanding and Reasoning](https://openaccess.thecvf.com/content/CVPR2026/html/Zhu_ANTS_Adaptive_Negative_Textual_Space_Shaping_for_OOD_Detection_via_CVPR_2026_paper.html); [official oral entry](https://cvpr.thecvf.com/virtual/2026/oral/40292).

- **cvpr2026-009**: [ARGUS: Defending Against Multimodal Indirect Prompt Injection via Steering Instruction-Following Behavior](https://openaccess.thecvf.com/content/CVPR2026/html/Lu_ARGUS_Defending_Against_Multimodal_Indirect_Prompt_Injection_via_Steering_Instruction-Following_CVPR_2026_paper.html); [official oral entry](https://cvpr.thecvf.com/virtual/2026/oral/40371).

- **cvpr2026-010**: [AT-VLA: Adaptive Tactile Injection for Enhanced Feedback Reaction in Vision-Language-Action Models](https://openaccess.thecvf.com/content/CVPR2026/html/Li_AT-VLA_Adaptive_Tactile_Injection_for_Enhanced_Feedback_Reaction_in_Vision-Language-Action_CVPR_2026_paper.html); [official oral entry](https://cvpr.thecvf.com/virtual/2026/oral/40363).
