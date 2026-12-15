# Prospective cached-data calibration audit

Prepared before unpickling scientific archive values. The paper's aggregate published outcomes are already known from reading; this is a retrospective reanalysis, not a blinded holdout.

## Question

Does a trajectory-maximum finite-sample calibration adapter change the released STAC alarm decisions on the complete available PushChair calibration/test census, and what is lost or retained when using the corrected split-conformal rank? Does finite calibration size permit the advertised nominal risk level?

## Fixed inputs and endpoints

Use only official archive SHA8bbc3a62a98cbdd9f810d5c1f897ffb4f29cffb2985bf52fa8fb626bb34476f1 and officialsource6dc89ca4cb30f75ce834811c2d1b31f7ffadf7b5. Use all available declared calibration and test episodes, no outcome filtering. Primary score: released real-world reverseKL, prediction16/execution4, aggregate episode cumulative score as used for Table2; confirm experiment key from source before evaluation. If exact key cannot be matched, stop Table2 reproduction claim. Other available score methods/horizons can be reported only as separately labeled secondary complete census, never selected winners.

Primary risk alpha=0.10; prespecified secondary0.05,0.20. Freeze these choices before reading score/label values. At each alpha compare:
1. Released quantile detector: original function body, default NumPy quantile(1-alpha), >=.
2. Ordinary maximum-calibration quantile: maximum cumulative score per successful calibration trajectory, same quantile/>=.
3. Finite-rank terminal calibration: rankceil((n+1)(1-alpha)), infinity if rank>n, strict>.
4. Finite-rank maximum calibration: maximum cumulative score per successful calibration trajectory, same corrected rank and strict>.

Primary paired endpoint is episode alarm disagreement and raw confusion-count difference between4and3 atalpha0.10. Report lower/equal/higher detection counts and all exchanged episodes, including losses.4equals standard trajectory-maximum split conformal, an ordinary strongcontrol, not a novel algorithm. Also report source1comparison and full thresholds at each risk, earliest alarm times, minimum score increments and max-minus-terminal scores. No accuracy target or gain assumed. Infinity means no statistical alarm at this finite resolution; do not replace it with max or an interpolated finitevalue.

If per-timestep cumulative paths are absent but terminal/max arrays exist, endpointlimitedtothosearrays with no fabricated alarmtimes. If maxima unavailable, primary is unrun; do not silently substitute terminal. If calibration/test identity overlap or incomplete records occur, preserve and stop the primary rather than discard episodes. All detector outputs and original cached outputs retained separately. No tuning after outcomes.

## Additional evidence and application

Reconstruct Table2 from saved results if metadata matches; no new policy/VLM/robot run. Reconstruct original logicalOR with saved VLM predictions and report paired contributors. New joint VLM calibration is only permissible if successful-calibration VLM predictions with aligned identities are present. Otherwise mark proposed/unrun, no synthetic replacement or safetyclaim. Any further model method requires a new prospective amendment, not a fallback promoted toprimary.

An application should replay actual cached score paths with threshold bands, risk/rank eligibility, paired contributors, individual source IDs, finite playback and exportable review. User-selected risk is exploratory and separate from frozenprimary. It must not suggest safe robot deployment, OOD falsepositive guarantee or new robot trials.

## Validation and limits

Deserialize downloaded data only through explicit whitelisted data constructors; reject arbitrary globals. Do not import/run original model services. Execute released23linequantile function via reviewed AST subset only. Independently check its arithmetic and adapter via sorted-order/statistics fixtures, permutation/rank/tie/infinity cases and all exportedpredictions. Freeze own runner/inputprojection before computing primary results. Preserve first failures and all outputs. Cached small dependent single-task sample, known publishedaggregate, arbitrary practical distribution shift; conformal nominal iid/exchangeabilityassumptions do not establish safety or OOD guarantees. No population inference from20testepisodes.
