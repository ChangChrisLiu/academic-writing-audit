# Case A

## Abstract

Short-horizon pick-and-place demonstrations can teach feasible placements that leave insufficient space for later objects. We use simulated search during training to obtain multi-object continuation outcomes without full-task expert demonstrations. A policy proposes placements, and a learned value function uses point clouds to rank the candidates. Deployment uses neither tree search nor a simulator, while a motion planner executes the selected placement. With the same short-horizon demonstrations and architecture, the trained policy completes 21 of 30 held-out simulated tasks, compared with 8 of 30 for the initial policy. In 12 real trials, the system places an average of 82% of objects and completes all objects in 5 trials, distinguishing progress within a task from complete execution.

## Introduction

A placement can be feasible for the current object yet prevent a crowded tray from accommodating the objects that follow. A cup placed in the middle, for example, can leave too little space for later plates. Existing pick-and-place demonstrations establish locally feasible actions, but do not resolve how those actions affect multi-object completion. The learning problem is therefore to use the consequences of later placements when selecting the next placement, even when full-task expert demonstrations are unavailable.

We obtain those consequences through simulated search during training. Search transitions enter a replay buffer that replaces its oldest transitions when full, and the learned value function ranks policy proposals from point clouds. This moves the use of simulated continuations into training while retaining motion planning for deployment execution. With demonstrations and architecture held fixed, completion rises from 8 to 21 of 30 held-out simulated tasks. The real trials establish a more limited endpoint, with an average of 82% of objects placed and full completion in 5 of 12 trials. The simulated comparison evaluates the combined procedure and does not isolate the value function's causal contribution.

## Principal-figure plan

**What is shown.** Use three panels. The first presents the described real sequence of an edge cup placement followed by two plate placements, explicitly identified as a selected sequence. The second separates training from deployment. Training includes simulated continuation search and a replay buffer labeled with its oldest-transition replacement rule. Deployment connects point clouds and policy proposals to learned value ranking, selected placement and motion-planner execution. The third reports simulated full-task completion as 8/30 and 21/30, with separate real-trial annotations for mean object placement of 82% and full-task completion of 5/12. Do not create failure frames, per-trial distributions or uncertainty bars from the aggregate values.

**Draft caption.** Figure 1. Learning placement choices from multi-object continuations. A selected real sequence shows a cup placed at the tray edge followed by two plate placements. Simulated search provides training transitions stored in a replay buffer that overwrites its oldest entries when full. At deployment, the policy proposes placements, the value function ranks them using point clouds, and a motion planner executes the selected placement. Held-out simulated full-task completion is 8/30 for the initial policy and 21/30 after training. Across 12 real trials, mean object placement is 82%, while full-task completion is 5/12. The selected sequence illustrates behavior rather than its frequency.

**Body passage.** Figure 1 connects a placement's consequences for later objects to the use of simulated continuations during training. The aggregate results support the combined procedure, while the separate real-world endpoints show why placing most objects cannot be equated with completing a task.

# Case B

## Abstract

Seasonal nutrient-load estimates based on occasional river samples can miss short storm pulses that carry substantial loads. We compare fixed sampling schedules with schedules that allocate part of the same sampling budget to storm-triggered collection. Both schedules are evaluated against dense reference measurements in eight catchments over one wet season, with comparisons paired within catchments. Event sampling yields lower load-estimation errors in seven catchments and reduces median absolute relative error from 18% to 9%. These results support reallocating measurement timing to improve load estimates in the studied wet season, with benefits that vary among catchments.

## Introduction

Seasonal river nutrient loads must often be estimated from measurements taken at only a small fraction of the times when transport occurs. Short storm pulses can carry substantial loads between scheduled visits, so the timing of observations can matter even when the number of samples is unchanged. This raises a practical measurement question about whether assigning some samples to storm events improves seasonal estimates within a fixed sampling budget.

We evaluate this question by comparing fixed and partly storm-triggered schedules against dense reference measurements in eight catchments during one wet season. Pairing the schedules within each catchment allows their errors to be compared under the same catchment conditions, with catchments serving as the units of comparison. Errors are lower with event sampling in seven catchments, and median absolute relative error falls from 18% to 9%. The catchment without a gain makes variation across settings part of the result. The study concerns measurement accuracy rather than a change in nutrient pollution, and its findings do not establish performance in dry seasons or other geographic regions.

## Principal-figure plan

**What is shown.** Pair the selected storm time series with a catchment-level comparison. On the time series, distinguish the dense reference observations from the fixed and event-triggered sampling times, using the source's actual measured quantity and units. In the comparison panel, connect each catchment's two error values and retain all eight catchments, including the one without improvement. Label the error definition and distinguish any signed relative errors from absolute relative errors. Annotate the reported median absolute relative errors of 18% and 9% separately. Do not treat individual samples as independent replicates or infer a pollution mechanism from the storm trace.

**Draft caption.** Figure 1. Sampling timing and seasonal nutrient-load estimation. The selected storm time series places fixed and event-triggered sample times against dense reference measurements, illustrating how schedules observe a short event. The paired comparison reports load-estimation errors for all eight catchments over one wet season under equal total sample counts. Errors are lower with event sampling in seven catchments, while one catchment shows no gain. Median absolute relative error is 18% for fixed schedules and 9% for event sampling. The comparison units are catchments, and the storm trace is an illustration of sampling coverage.

**Body passage.** Figure 1 shows why measurement timing can affect the information available for load estimation. The selected storm illustrates temporal coverage, while the eight paired catchment results provide the evidence for improved estimates and reveal that the benefit is not uniform.

# Case C

## Abstract

An established convergence argument for local update rules assumes that every update is unbiased, an assumption that need not hold for clipped estimators. We construct a two-dimensional quadratic example in which clipping produces persistent bias and invalidates that step of the argument. Under a bounded-distortion condition, we then bound accumulated bias and prove asymptotic convergence to an error neighborhood whose radius depends on the distortion. The radius vanishes when distortion is zero. The result identifies a condition that supports a convergence guarantee for the biased setting, without establishing failure of all clipped methods or a finite runtime speedup.

## Introduction

The unbiasedness of an update estimator can be a decisive premise in a convergence proof. When the estimator is clipped, that premise requires separate justification. Our two-dimensional quadratic example exhibits persistent clipping-induced bias, so the established proof cannot be transferred through its unbiasedness step. The example leaves a more specific question than whether clipping succeeds or fails in general, namely what control of the bias suffices to recover a convergence guarantee.

We address this question by bounding accumulated bias under a bounded-distortion condition. The resulting theorem establishes asymptotic convergence to an error neighborhood whose radius depends on distortion and vanishes when distortion is zero. The contribution is the missing condition and the conditional guarantee for the local update rules. The counterexample explains why an additional argument is needed, while the theorem states what follows when its condition holds. Neither result supplies an experimental comparison or a finite runtime speedup.

## Principal-figure plan

**What is shown.** Place the described two-dimensional quadratic counterexample schematic beside a compact statement of the theorem's assumption and conclusion. The schematic should identify the clipped estimator's persistent bias and the unbiasedness step it invalidates. The theorem panel should state the bounded-distortion condition and the resulting asymptotic error neighborhood, including the zero-distortion limit. Use the exact condition and radius expression only when the theorem text is supplied. Do not invent a formula, convergence trajectory or empirical comparison. Connect the panels with the logical transition from an unmet assumption to a conditional guarantee, rather than an arrow implying that clipping universally fails.

**Draft caption.** Figure 1. From a failed proof premise to a conditional convergence guarantee. The two-dimensional quadratic counterexample exhibits persistent bias under clipping, showing why the established unbiasedness step does not apply. Under the theorem's bounded-distortion condition, accumulated bias can be bounded and the local update rules converge asymptotically to an error neighborhood. Its radius depends on distortion and vanishes at zero distortion. The schematic illustrates the argument and does not report empirical optimization performance.

**Body passage.** Figure 1 separates the two logical roles of the analysis. The counterexample defeats the transfer of the unbiasedness step to the clipped estimator, while the theorem supplies a convergence guarantee under an explicit restriction on distortion. The example alone does not establish that all clipped methods fail.

# Case D

The textual figure specification and caption should remain unchanged. The three paths, training-only prediction label, derivative arrow through the frozen component, and distinct force and feature units agree with the supplied methods. The consequential repairs are in the abstract and body.

**Abstract contradiction.** “Asynchronous fast reflex,” “fresh tactile feedback” during correction, and online prediction misstate the documented timing and deployment behavior. Generation and correction use the latest tactile window at the same policy query, with no intervening sensor update, and the prediction head is removed at deployment. Replace the sentence with “At each policy query, tactile history modulates action generation and supplies a residual correction to the first five actions, while future tactile-change prediction provides training-only supervision.”

**Body overclaim.** The trace does not establish that the model learned a human contact mechanism. The projected feature has no causal intervention, and the proposed human mechanism is not defined in the packet. The 54/60 versus 42/60 insertion comparison evaluates removal of the residual branch, not causal mediation through that projection. Replace the first body sentence with “The selected trace compares physical force, projected modulation and baseline-relative correction.”

**Body contradiction.** Frozen weights do not imply that derivatives cannot pass through the component's inputs. Replace the second body sentence with “The model's weights remain fixed during the policy update, while derivatives can pass through its inputs.” Keep the lock icon and dashed derivative arrow.

# Case E

**Unresolved plot denominator.** The plot's 56% equals 28/50 and is consistent with accuracy over all attempts. It does not contradict the table's 70%, which equals 28/40 conditional on launch. The smallest repair is to label the plotted value “Within one metre of target, all attempts, 28/50 (56%).” Keep the table's 80% launch rate and 70% conditional target accuracy unchanged.

**Speed contradiction.** The abstract incorrectly identifies the peak of 12 m/s as the mean. Replace “mean speed of 12 m/s” with “mean speed of 7 m/s.” Keep the plot's peak-speed label and value of 12 m/s.

**Keep decisions.** Retain “40% less error,” since the matched comparison gives (1.0 − 0.6)/1.0 = 40%. Retain the following passage verbatim. Its distinction between launch and conditional accuracy is correct, and the protocol independently supports the timing interpretation.

“The robot launched the ball in 40 of 50 attempts. Of those launches, 28 passed within one metre of the target. This separates failure to make contact from accuracy after contact and identifies timing as a remaining deployment limitation.”

# Reading and verification record

I read the supplied request and the frozen SKILL.md files for research-manuscript-writing, scientific-story-audit and figure-caption-audit. I also read research-manuscript-writing/references/literature-to-story.md, section-reasoning.md, abstract-introduction-logic.md and prose-policy.md; scientific-story-audit/references/abstract-introduction-logic.md and prose-policy.md; and figure-caption-audit/references/prose-policy.md. These paths are relative to the supplied frozen skills directory.

This is a single-agent, supplied-packet draft and textual specification review. No image was available or inspected, and no figure was rendered. The actual frame content, trace values, eight paired error values, sampling times, detailed theorem condition and proof were not supplied for verification. The exact venue and track were unspecified, so the drafts use the stated audience categories without asserting official venue requirements. Literature retrieval, reciprocal agent verification, statistical inference beyond the supplied measurements, and visual or layout checks were outside this trial. The initial missing request path was resolved before reading or generating this answer.
