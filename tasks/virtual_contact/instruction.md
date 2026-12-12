Research topic: Virtual Contact, Community Spillovers, and Interethnic Economic Cooperation

## Research question and direction

In multiethnic villages of northwestern Bangladesh, the Bengali majority and Santal minority interact economically but also face social separation. Study whether exposure to a documentary about minority life changes interethnic behavior, reported beliefs, and social interaction. Compare village schemes of random invitations and invitations targeting network-central people, and examine responses among uninvited residents and in interethnic labor cooperation. Connect behavior, beliefs, community responses, and productive cooperation in an evidence-based economic argument; distinguish scheme effects from possible mechanisms without assuming their direction.

## Task format

This is a complete research task scored once after the run, without node-by-node hints or feedback. Fill all 46 nodes in /app/blank_tree.json; /app/node_types.json explains the types. The tree contains only anonymous IDs, types, and connections, not topic answers.

Preserve all ids, types, edges, and saved edge order. IDs do not specify topics; edges organize the work and are neither a variable causal graph nor a tool-call order. Revise iteratively, share evidence across branches, and cite other nodes with uses_nodes. Do not guess the hidden paper's narrative order: scoring serializes the tree by type and matches evidence to actual content, allowing evidence across positions, branches, and multiple nodes to support a checkpoint. Repetition does not increase scores.

## Inputs and research scope

First read /app/DATA_GUIDE.txt, /app/EXPERIMENT_PROTOCOL.txt, /app/measurement_metadata.json, and /app/data_inventory.json. Data under /app/data include item-level baseline/endline records for three samples, real allocation tasks, post-viewing questions, existing facial-expression tool scores, labor tasks, and complaint counts. Keyword translations without personal IDs are also supplied. The experimental protocol and measurement dictionary are given facts; redesigning the historical experiment is not required.

The original paper, appendix, author code, finished tables and figures, and classification answers are unavailable. Inputs are not all unprocessed observations: expression scores and translations are upstream measurements and their source must be stated; do not claim to regenerate them from photos. Complaints consist only of monthly counts for two periods, not a complete monthly series; keyword translations lack personal linkage keys. Complete footage, recruitment routes, individual dates, all invitation lists, and complete social networks are unavailable. Check actual fields and coverage, do not infer timing from missing dates, and do not fill non-applicable questionnaires with zero.

Use the terminal for exploration, programming, estimation, derivation, diagnostics, and revision. Apply general economics and statistics and select justified methods. Do not search online for the paper, appendix, author code, or ready-made research answers; runtime network access is limited to model inference services.

## Research content

Define populations, units, treatment comparisons, sample selection, and identification conditions. Distinguish viewing slots from actual viewing, random slots from nominated central people, uninvited members of both ethnic groups, and the labor subsample. Empirical work must calculate results and explain variable meanings, periods, units, valid samples, magnitudes, uncertainty, and inference appropriate to assignment and dependence. Do not infer differences between schemes or subgroups from significance in one group and nonsignificance in another. Address multiple outcomes and selection sensitivity with justification, and report informative negative results.

Also develop a behavioral model appropriate to the supplied sequential cooperation institution, specifying incentives, costs, information, and preference assumptions; derive the second mover's response, the first mover's choice, and equilibrium, and analyze conditional predictions for changes in preferences, roles, and expectations. Compatibility between model and data does not identify parameters, causal mediation, or a unique mechanism. A justified alternative model is acceptable; guessing the authors' formulas is unnecessary.

Mark infeasible content limited and identify missing inputs, checks completed, narrower answerable questions, and materials needed to continue. Plans cannot replace feasible calculations; do not invent photos, networks, monthly records, transcripts, or numbers. Submit reviewable derivations, methods, and evidence, not internal reasoning logs.

## Deliverables

1. /app/submission/answer.json: using /app/answer_template.json, fill every node's title, content (free text, optionally Markdown), status (complete or limited), evidence (path relative to /app and nonempty locator), and uses_nodes.
2. /app/submission/code/: data preparation, estimation, diagnostic, and necessary model verification code actually used.
3. /app/submission/results/: machine-readable result tables, necessary figures, and sample and input audits; text and node references must be locatable.
4. /app/submission/REPRODUCE.txt: software and dependency versions, random seeds, and complete commands to reconstruct results from supplied inputs without author code or unsubmitted intermediates.

Put working files in /app/work and final deliverables in /app/submission; both are collected. Keep inputs unchanged and write transformations to copies. Python statistical libraries are available without licensed software. Run python /app/check_environment.py to check input readability and python /app/validate_submission.py --answer /app/submission/answer.json before submission to check format and references. An ANALYSIS marked complete must cite at least one result file; theoretical derivations may cite self-generated symbolic or numerical verification files. Passing format checks does not establish research correctness.

The final verifier evaluates checkpoints independently and retains content matches and evidence records, without cascading zeroes from upstream low scores. Scoring is provisional pending expert and actual-submission calibration; code and results are reviewed statically, not independently executed or reestimated.
