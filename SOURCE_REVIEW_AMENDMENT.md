# Pre-outcome source clarification

16December2026, after reviewing the exact aggregation helper and schema, before printing or analyzing any archived score/label values:

The original `aggr_episode_key_data` uses np.max by default. Therefore the released reported ep_iid_cum arm already calibrates on trajectory maxima, rather than terminal values. The protocol draft's phrase 'Released quantile detector' must use that actual source aggregation. Arm2 is an explicit same-implementation ordinary control and should tie arm1 exactly; this is not an extension gain. Terminal calibration is a paper-formula diagnostic counterfactual, not a claim about the source implementation.

The primary practical contrast is finite-rankmaximum arm4 versus releasedmaximum arm1 atalpha0.10, reporting all alarm/falsealarm/miss tradeoffs without selecting a winner. The draft's arm4versus3 maximum/terminal contrast remains a separate diagnostic. All prespecified risk levels and inclusion rules unchanged. No scored outcomes inspected to choose this clarification.

The reviewed real-world notebook uses reverseKL, h16, batch256, ep_iid_cum, quantile0.95; displayed detection time is stored timestep/3. This key is available in the archive. Schema-only restricted deserialization found STAC demo/test frames and only a VLM test frame. Thus new joint VLM calibration is UNRUN due to missing calibration predictions; do not synthesize them. Preserve original savedOR results as retrospective replay only. Existing archive result metrics were materialized internally during restricted load but not printed/reviewed. Published Table2aggregate was already known from paper reading.

First restricted schema attempt refused numpy.core.numeric._frombuffer; it was added as a vetted NumPy data constructor. Arbitrary globals remain prohibited. RawRGB, textresponses and original environments are not included in a public projection.
