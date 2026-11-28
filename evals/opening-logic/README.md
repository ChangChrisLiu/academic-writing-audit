# Abstract and introduction reasoning from primary papers

[Evaluation index](../index.md) · [中文写作指南](../../docs/manuscript-guide.md) · [Maintained rule](../../shared/abstract-introduction-logic.md)

## Question and intervention

The earlier skills named the right rhetorical ingredients but did not sufficiently distinguish a real scientific connection from fluent slot filling. This development pass studied how actual papers make a question consequential, explain why a scientific move bears on it, and select evidence that answers it. It updates the writer, focused story auditor and full manuscript auditor through one maintained reference with standalone copies. It does not add another skill.

The resulting procedure starts with the supported answer and works back to the question and unresolved relationship. It distinguishes narrowing a scientific question from narrowing topics, preserves nested system/technical reasoning and converging constraints, and tests the inference available at each paragraph transition. An abstract retains the smallest complete account and ends on its supported answer. The normal six-sentence ceiling and connected-prose preference remain library defaults, not alleged top-venue laws.

## Source reading

Eighteen unique papers were deliberately selected for different research contributions, largely in robotics and machine learning with experimental, statistical and clinical journal examples. Every selected abstract and complete Introduction, or the explicitly delimited journal Main opening, was read. Relevant methods/results were consulted where needed. The sample spans 2016–2025 and is not a systematic survey, a ranking or a frequency estimate.

| Paper | Inspected source/version | Initial reading |
| --- | --- | --- |
| Diffusion Policy | RSS 2023 official PDF | [Robotics](readings/robotics-initial.md) |
| ACT / Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware | RSS 2023 official PDF | [Robotics](readings/robotics-initial.md) |
| RT-2 | CoRL 2023 official PDF | [Robotics](readings/robotics-initial.md) |
| OpenVLA | CoRL 2024, PMLR publication 2025 | [Robotics](readings/robotics-initial.md) |
| Octo | RSS 2024 official PDF checked after author v2 | [Robotics](readings/robotics-initial.md) |
| π0 | RSS 2025 official PDF visually inspected, author v3 for searchable text | [Robotics](readings/robotics-initial.md) |
| Video Prediction Policy | ICML 2025 official PDF | [Robotics](readings/robotics-initial.md) |
| DreamerV3 | Nature 2025 publisher HTML | [Robotics](readings/robotics-initial.md), [journals](readings/journals-initial.md) |
| AlphaFold 2 | Nature 2021 publisher HTML | [Journals](readings/journals-initial.md) |
| AlphaFold 3 | Nature 2024 publisher HTML with addendum notice | [Journals](readings/journals-initial.md) |
| GraphCast | Author preprint v2, not inspected final Science wording | [Journals](readings/journals-initial.md) |
| Hybrid working trial | Nature 2024 publisher HTML | [Journals](readings/journals-initial.md) |
| scVI | Nature Methods 2018 publisher HTML | [Journals](readings/journals-initial.md) |
| Dexamethasone trial | NEJM 2020 preliminary report via primary Europe PMC XML | [Journals](readings/journals-initial.md) |
| Attention Is All You Need | NeurIPS 2017 official PDF | [Coordinator](readings/coordinator-initial.md) |
| ResNet | CVPR 2016 official PDF | [Coordinator](readings/coordinator-initial.md) |
| MAE | CVPR 2022 official PDF | [Coordinator](readings/coordinator-initial.md) |
| DINOv2 | Supplementary author v2, reviewed-link access challenged | [Coordinator](readings/coordinator-initial.md) |

[Source metadata](sources.json) records URLs, versions and reading boundaries. Full copyrighted papers are not redistributed. All online retrieval used confirmed nonpersistent Chrome Incognito contexts, with [observed context metadata](retrieval-contexts.json). Source challenges were recorded rather than bypassed. This was rhetorical reading, not the separate Scholar Cite → BibTeX verification workflow.

Two investigators independently retrieved and analyzed Dreamer before exchanging records. Their remaining source sets were complementary. Both then checked the other's substantive claims against retained primary texts, with additional coordinator-paper checks. See the [robotics reciprocal review](readings/robotics-reciprocal.md), [journal reciprocal review](readings/journals-reciprocal.md) and [reconciled synthesis](readings/synthesis.md). DINOv2 did not receive a second full-source reading. Agreement is not an extra source or proof of a paper's scientific claims.

The exchange resolved a MAE paragraph locator introduced by PDF text extraction. The design/computation argument occupies one paragraph, followed by its results paragraph. The initial report is unchanged and the correction remains explicit. The synthesis also narrows a Transformer wording choice to its tested formulation.

## Behavioral comparison

The [same raw request](request.md) asks for three fictional completed-study abstracts and introductions, covering robotic view selection, a biological intervention and a river-monitoring resource, plus an already coherent paragraph to preserve. No private manuscript material or actual unpublished results are used. The [rubric](rubric.md) was frozen before outputs were inspected. It evaluates scientific connections, claim support, section progression, compression and keep decisions rather than the presence of rhetorical labels.

Separate fresh-context agents used the old and revised skill versions. Two further fresh-context assessors received only the request, rubric and anonymous A/B outputs. Presentation order was reversed for the second assessor. They did not receive the skills, proposed fix, source-reading conclusions or label mapping. They share the runtime/model family; this is not model-independent testing. There is one generation per condition, so local preferences cannot establish a causal or general improvement rate.

Full outputs, assessments, outcome reconciliation and exact skill/input hashes are retained below. Structural validation and hashes verify packaging and provenance, not prose quality.

| Artifact | Purpose |
| --- | --- |
| [Old-skill output](runs/baseline.md), [revised-skill output](runs/guided.md) | Complete manuscripts and keep decisions |
| [Logic assessment](blind-logic-review.md), [integrity assessment](blind-integrity-review.md) | Independent blinded judgments, including local preferences |
| [Reconciled outcomes](outcomes.md) | Both conditions pass; substantive tie, no demonstrated overall advantage |
| [Run metadata](run-metadata.json), [format checks](structural-checks.json) | Roles, label mapping, limits and counts |
| [Old freeze](baseline-freeze.json), [revised freeze](guided-freeze.json), [rubric freeze](rubric-freeze.json), [comparison freeze](comparison-freeze.json) | Inputs and skills frozen before each stage |
| [Old read log](baseline-read-log.md), [revised read log](guided-read-log.md) | References actually loaded |
| [Manifest](manifest.json) | Repository files and tested skill versions |

Both assessors found the core reasoning and evidence sound in both conditions. One preferred the revised robotics opening and resource ending locally, while still judging scientific integrity a tie. This trial does not establish overall improvement. No test output was rewritten after assessment. See the full outcomes for exact scope.
