## Case A

### Abstract

A locally feasible placement can prevent completion of a crowded tray by leaving insufficient space for later objects. We use simulated search during training to obtain multi-object continuation outcomes beyond the available short-horizon demonstrations. A policy proposes placements and a learned value function ranks them from point clouds, while deployment uses a motion planner without tree search or a simulator. With the same demonstrations and architecture, training increases completion from 8 to 21 of 30 held-out simulated tasks without full-task expert demonstrations. Across 12 real trials, the policy places an average of 82% of objects but completes all objects in only 5 trials, showing the remaining gap between placement progress and complete-task success.

### Introduction

Placing a cup in the middle of a crowded tray may be locally feasible yet leave too little space for plates added later. Short-horizon pick-and-place demonstrations establish feasible individual placements, but do not supply the continuation outcomes needed to assess their consequences for the remaining objects. The learning problem is therefore to connect a candidate placement to whether subsequent placements remain possible.

Simulated search supplies those multi-object outcomes during training. A placement policy proposes candidates, and a learned value function uses point clouds to rank them. This separates obtaining continuation outcomes during training from selecting placements at deployment, where a motion planner still executes the chosen placement but neither tree search nor a simulator is used.

With the demonstrations and architecture held fixed, the trained system completes 21 of 30 held-out simulated tasks, compared with 8 for the initial policy. Real trials expose a further distinction between placing most objects and finishing the task, with an average of 82% of objects placed but full completion in 5 of 12 trials. These results evaluate the training procedure as a whole and do not isolate the value function's causal contribution.

### Principal-figure plan

Show the three supplied real frames in temporal order, identifying the edge cup placement and the two subsequent plate placements. Pair this selected sequence with the conceptual diagram, clearly separating training search from deployment. The training portion routes search transitions into a bounded replay buffer labeled as replacing its oldest transitions when full. The deployment portion shows policy proposals, point-cloud value ranking and motion-planner execution. Add a compact outcome summary that separates simulated task completion, real mean object-placement fraction and real full-task completion. Use the reported aggregates without invented per-trial points or failure images.

**Draft caption**

Figure 1. Placement choices and subsequent tray completion. A selected real sequence shows an edge cup placement followed by two plate placements. Simulated search provides multi-object continuation outcomes during training, with transitions stored in a replay buffer that overwrites its oldest entries when full. Deployment ranks policy proposals with the learned value function and executes the selected placement through a motion planner. Task completion rises from 8/30 to 21/30 in held-out simulation. The real evaluation reports a mean object-placement fraction of 82% and full completion in 5/12 trials.

**Body passage**

The sequence in Fig. 1 illustrates why a placement must be considered together with the objects that follow it. The aggregate results support the training procedure beyond this selected example, while the separate real-world endpoints show that placing most objects does not establish reliable task completion.

## Case B

### Abstract

Short storm pulses can carry substantial nutrient loads between scheduled river samples, leaving seasonal estimates sensitive to observation timing. We compare fixed sampling with a schedule that allocates part of the same total sample budget to storm-triggered collection. Both schedules are evaluated against dense reference measurements in eight catchments over one wet season. Catchment-level load-estimation errors are lower with event sampling in seven catchments, and median absolute relative error decreases from 18% to 9%. The paired comparison shows that changing sampling timing can improve seasonal load estimates at fixed sampling effort in these catchments, although one catchment shows no gain.

### Introduction

Seasonal nutrient-load estimates depend on occasional samples representing what a river carries over time. Short storm pulses challenge that representation because substantial loads may pass between scheduled measurements. Increasing the number of samples is one response, but a fixed sampling budget leaves a different question about whether allocating observations to storms improves the seasonal estimate.

We evaluate that question by comparing fixed and partly storm-triggered schedules with equal total sample counts against dense reference measurements. Pairing the schedules within eight catchments over one wet season preserves the catchment as the comparison unit. Event sampling lowers estimation errors in seven catchments and reduces median absolute relative error from 18% to 9%, with no gain in the remaining catchment. The result concerns measurement accuracy in the observed wet season; performance in dry seasons and new regions remains unmeasured.

### Principal-figure plan

Align the selected storm time series with separate rows marking the two schedules' sampling times, so that readers can see how sample placement relates to the short pulse. Beside it, show the eight catchment-level error pairs, connecting the two schedules within each catchment and retaining the catchment with no gain. State the supplied error definition and sign convention on the error axis. Identify 18% and 9% specifically as medians of absolute relative error, without conflating them with any signed error values. The selected time series explains the timing issue; the paired plot supplies the breadth of the comparison. Do not pool individual samples as independent replicates or add causal arrows from rainfall to pollution.

**Draft caption**

Figure 1. Sampling timing and seasonal nutrient-load estimation. The selected storm record aligns the reference measurements with sampling times under fixed and partly storm-triggered schedules. The paired comparison connects the two load-estimation errors within each of eight catchments over one wet season, using the same total number of samples for both schedules. Event sampling lowers errors in seven catchments, with one showing no gain. Median absolute relative errors are 18% for fixed scheduling and 9% for event sampling. The catchment is the comparison unit.

**Body passage**

Figure 1 connects the temporal sampling problem to its consequences for seasonal estimation. The selected storm record illustrates what observation timing can miss, while the paired catchment results show that the benefit varies across the field settings. The sampler changes when nutrients are measured and does not establish a reduction in nutrient pollution or a causal rainfall–pollution relationship.

## Case C

### Abstract

An established convergence argument for local update rules requires unbiased updates, a condition that need not survive estimator clipping. We construct a two-dimensional quadratic example in which clipping produces persistent bias and invalidates the argument's unbiasedness step. Under a bounded-distortion condition, we then bound accumulated bias and prove asymptotic convergence to an error neighborhood. Its radius depends on distortion and vanishes when distortion is zero. The result identifies a missing condition for extending the argument to clipped estimators and establishes a conditional guarantee without implying that all clipped methods fail.

### Introduction

The unbiasedness assumption in a convergence proof determines whether estimation errors can be discarded at the relevant expectation step. In the clipped setting considered here, that step requires renewed justification. A two-dimensional quadratic construction exhibits persistent clipping bias, so the established argument cannot be transferred unchanged. The construction identifies a failure of the proof premise without settling the behavior of every clipped update rule.

We address the resulting question by controlling the accumulated bias under a bounded-distortion condition. This yields asymptotic convergence to an error neighborhood whose radius depends on distortion and vanishes at zero distortion. The contribution is the condition and its associated guarantee. The theorem supplies neither a finite runtime speedup nor an empirical comparison between optimizers.

### Principal-figure plan

Place the supplied quadratic counterexample schematic next to a compact statement of the conditional guarantee. Identify the persistent clipping bias and the precise unbiasedness step it prevents in the old argument. Connect the stated bounded-distortion condition to the accumulated-bias bound and then to asymptotic convergence to an error neighborhood. Preserve the source theorem's actual assumptions and notation when incorporating its statement. Mark the zero-distortion limit, but do not invent a formula for the radius, numerical trajectories, convergence rates or experimental curves.

**Draft caption**

Figure 1. From a failed unbiasedness premise to a conditional convergence guarantee. The two-dimensional quadratic construction exhibits persistent bias under clipping, preventing use of the established proof's unbiasedness step. Under the stated bounded-distortion condition, a bound on accumulated bias yields asymptotic convergence to an error neighborhood whose radius depends on distortion and vanishes at zero distortion. The construction does not establish failure of all clipped methods, and the guarantee does not specify a finite runtime speedup.

**Body passage**

Figure 1 identifies the proof obligation introduced by clipping. The counterexample makes the unbiasedness step unavailable, motivating explicit control of the bias that remains. The bounded-distortion condition supplies that control and determines the scope of the resulting asymptotic guarantee.

## Case D

The textual figure specification and caption agree with the supplied methods and should remain unchanged. The abstract and body contain consequential overclaims.

**Abstract sentence.** “Asynchronous,” “fresh tactile feedback” and “predicting future contact online” contradict the supplied computation. Generation and residual correction use the same policy query without an intervening sensor update, and the predictive head is removed at deployment. Replace the sentence with the following.

> At each policy query, the latest tactile history conditions action generation and supplies a residual correction to the first five actions. A decoder head predicts future tactile changes during training only.

**Body mechanism claim.** An aligned selected trace does not prove that the model learned a human contact mechanism. The projected feature is in arbitrary units, and no intervention identifies its causal role. The measured branch comparison supports a separate performance statement. Replace the first body sentence with the following.

> The selected trace displays the temporal relationship among physical force, projected modulation and baseline-relative correction. The full system succeeds in 54 of 60 insertions, compared with 42 of 60 when the residual branch is removed.

**Body derivative claim.** Frozen weights do not imply that derivatives through the component's inputs vanish. Removing the arrow would contradict the methods. Replace the second body sentence with the following and retain the existing arrow.

> The frozen component keeps its weights fixed while allowing derivatives to pass through its inputs.

Keep the three tactile-history paths, the training-only prediction label and dashed target path, the lock icon and dashed derivative arrow, the distinct force and feature units, and the caption verbatim. These are specification-level keep decisions, not a visual inspection.

## Case E

**Plot denominator.** The unlabeled 56% is an unresolved endpoint definition, not an established arithmetic contradiction. It equals 28/50 and can coexist with the table's conditional 70%, which equals 28/40. If the plot reports success over all attempts, retain 56% and label it “Within one metre over all attempts, 28/50.” If it reports accuracy conditional on launch, label that condition and use 70%. Confirm the intended denominator before choosing between those repairs. Keep the table's 80% launch rate and 70% conditional target accuracy.

**Speed.** Calling 12 m/s the mean contradicts the supplied measurements. Replace “mean speed of 12 m/s” in the abstract with “mean speed of 7 m/s.” Retain the plot's peak speed of 12 m/s.

**Relative error reduction.** Keep “40% less error.” Under the stated matched conditions, the reduction from 1.0 m to 0.6 m is 0.4/1.0 = 40%.

**Keep passage.** Retain the following verbatim. Its denominators are explicit, and the protocol supports the timing interpretation.

> The robot launched the ball in 40 of 50 attempts. Of those launches, 28 passed within one metre of the target. This separates failure to make contact from accuracy after contact and identifies timing as a remaining deployment limitation.

## Verification limits

These are textual figure plans and a specification review. No image or rendered page was inspected, so legibility, cropping, layout and agreement with actual assets remain unchecked. The described catchment records and full theorem were not inspected, leaving exact plot values, error conventions and formal mathematical details unverified. Real failure images and per-trial object counts were not supplied. The plot denominator in Case E remains unresolved.
