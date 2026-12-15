# Ten calibration episodes: what changes when the rank is corrected?

This is a complete retrospective reanalysis of the released Push Chair score census, not a new robot or VLM experiment. The paper's Table2 aggregate was known before the audit. The source and numerical inputs were frozen at cb2f5b9 before the first audit run.

## Actual result

At the prespecified primary alpha0.10, the released interpolated maximum-score quantile detects9of10failures and raises3falsealarms on10successful test episodes. The finite-rank maximum-score rule detects6failures and raises0falsealarms. It removes six alarms: three correct warnings and three false warnings. This is a sensitivity/specificity tradeoff, not an overall improvement.

Atalpha0.05, the released arm reproduces Table2's STAC counts:8truepositives,1falsepositive,2falsenegatives,9truenegatives. Withn10, the corrected rank is11, so the standard deterministic split-conformal threshold is infinite. It emits no alarms and misses all10failures. Atalpha0.20, both rules produce9truepositives and3falsepositives despite different finite thresholds.

The ordinary maximum-calibration quantile control matches the released function exactly at all three risk levels. Maximum and terminal calibration coincide for every observed path: all30savedpaths are monotone and have zero maximum-minus-terminal gap. Therefore this dataset supplies no evidence that maximum calibration improves on terminal calibration, and the source already uses maxima. That source clarification was recorded before outcome analysis.

## What was executed

- Downloaded the official269809141bytePushChair archive only, SHA8bbc3a62a98cbdd9f810d5c1f897ffb4f29cffb2985bf52fa8fb626bb34476f1.
- Restricted deserialization with explicit NumPy/pandas data constructors; no arbitrary import/reduce globals, original model code or inference service executed. Projected only numeric trajectories and original cached labels/predictions, with role-qualified episode IDs. No RGB or VLM response text is in input.json.
- Matched the source notebook's real-world score key: reverseKL,h16,batch256,ep_iid_cum; time converts by division by3. All10successful calibration and20test episodes retained.
- Executed the unchanged released quantile_detector function body from pinnedsource6dc89ca4cb30f75ce834811c2d1b31f7ffadf7b5, alongside three prespecified calibration controls, across3risklevels. All12combinations and240episode decisions saved.
- Independently reconstructed rational quantile interpolation, corrected ranks/infinity, first alarm/time, every label and confusion count.297exact exchangeable-rank fixtures plus tie/infinity/earlymaximum examples pass. This checker trusts the frozen numeric projection; it does not independently regenerate robot rollouts.

## Interpretation

The finite-rank method is ordinary split conformal, not a new theorem or newly discovered defect in the paper. AppendixD states the corrected rank explicitly and notes its marginal nature; §7names joint calibration as future work. The source's finite interpolated quantile and >=comparison are a practical implementation distinct from the strict>finite-rank construction. Fewer calibration examples constrain which nominal risk levels are nontrivial.

These20testepisodes contain substantial distribution shift and are a tiny single-task census. An empirical0falsealarm count is not a safety certificate, a guarantee for OOD successes, or evidence that the nominal iid/exchangeability assumptions hold. Corrected calibration loses detection sensitivity here. No population gain, latency gain or improved robot behavior is claimed.

## Still unrun

The released VLM result object has only test predictions, not successful-calibration predictions. Thus new joint STAC/VLM calibration is unrun. The projection retains saved VLM test decisions for a future explicitly retrospective OR replay, but that replay is not part of the current12-armresult. No new VLM calls, policy training, robot trials or whole319GBdataset evaluation took place.

A practical next artifact is an alarm-review desk exposing the actual score paths, threshold eligibility, lost/correct alarms and an exportable source-linked review. Its website and public repository are pending; the research status must not imply deployment.
