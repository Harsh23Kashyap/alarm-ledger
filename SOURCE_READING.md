# Source reading ledger — 16 December 2026

- Paper: arXiv2410.04640v2, 35 physical pages. All 2,151 extracted lines read to EOF in contiguous ranges 1–240,241–500,501–740,741–1030,1031–1340,1341–1620,1621–1900,1901–2151. Includes all references, AppendixA–D, prompts, experimental details, conformal derivation and its three closing caveats.
- All nine figures and seven tables inspected from rendered pages1,4,5,7,8,19,23,30,31,32,33. No claim that the remote PDF viewer itself was read; offline Poppler rendering used. First fitz import failed because absent; Poppler succeeded.
- Official current faculty heading and personal homepage read. Personal page confirms AssociateProfessor; older official body still saysAssistantProfessor. Lab contact restriction retained: prospective PhD applicants should not directly email until admitted. No email or form submitted.
- Pinned official repository6dc89ca4cb30f75ce834811c2d1b31f7ffadf7b5. README fully read; download_datasets.sh fully read; MIT LICENSE fully read.
- detectors.py all23lines read. Released quantile detector uses NumPy's default empirical quantile and >= comparison.
- metric_utils.py all408lines read. Computes several calibration variants and stores both episode/timestep arrays; default reported arm in subsequent source review must be confirmed before comparing to Table2. It uses episode aggregation helper, whose behavior is not yet reviewed.
- notebooks/final_results/results.py only1–170 read; remainder unread. Source notebooks and main evaluate_ood_detectors.py not yet fully read or executed. No original policy training, generation, VLM inference or robot operation performed.

## Reading implications

Paper§7 and AppendixD explicitly name joint calibration as future work. This is not a newly discovered omission. AppendixD corrects the empirical order statistic using ceil((M+1)(1-delta)); the prose's ordinary95thpercentile and source>= must be distinguished from that finite-sample statement. With ten calibration trajectories, a deterministic standard split-conformal5% threshold is infinite; presenting a finite95thpercentile as that theorem would be incorrect.

The source score is an empirical divergence. Its monotonicity must be checked rather than presumed. Calibrating the maximum observed trajectory score is the ordinary generic alternative when cumulative paths can decrease; it is not claimed novel. Any new joint VLM calibration needs successful calibration VLM predictions and a prespecified fixed score; without those data it remains unrun.

## Acquisition and current coverage

Official PushChair archive downloaded separately:269809141bytes, SHA8bbc3a62a98cbdd9f810d5c1f897ffb4f29cffb2985bf52fa8fb626bb34476f1.380archive entries,957311027uncompressedbytes. Inventory only inspected; scientific pickle/npz values not yet read. Ten calibration and20test episodes expected from paper/source; not yet verified from values. No319GB wholecollection or82GBpolicy checkpoint download.

## Subsequent source/schema/execution review

Reviewed results.py172–318 and631–708, exactkeyhelpers evaluate_ood_detectors.py343–390, datasetutils.py1–110. Other portions remain unread. Official_real_world_results.ipynb allcodecells read without storedoutputs. Source default ep_iid_cum confirmed; its aggregation helper uses np.max already. SOURCE_REVIEW_AMENDMENT.md corrects the draft before scoring. Restricted schema-only constructor inspection followed by frozen inputprojection; no originalmodelpipeline executed. First12arm/riskcacheddataaudit completed,240independentdecisions checked; findings separatefrompaper reproduction and newjointcalibration remainsunrun.
