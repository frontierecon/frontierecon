Research topic: Higher-Order Risk Preferences, Adolescent Field Behavior, and Risk Questionnaires

## Research questions and direction

Use experimental choices and questionnaire data from students in four German schools to study measurement of different orders of risk preferences, including risk aversion, prudence, and temperance; variation by individual characteristics; and relationships with field behavior and conventional risk questionnaires. Address three connected questions: whether finite lottery choices yield interpretable multidimensional intensities; whether higher-order measures add information about field behavior; and why questionnaires and experimental measures may convey different behavioral information. No outcome or significance is presumed.

This is a complete economics replication task evaluated once after a run. Use general economics and statistics to reconstruct theory, measures, analyses, and diagnostics; there is no need to guess the hidden paper's title, passages, parameters, or conclusions, and finding an entirely new research question is not assessed.

## Organizational tree

Fill all 71 nodes of /app/blank_tree.json. Nodes retain only types and connections; see /app/node_types.json. id is a locator, and edges are neither a causal graph of economic variables nor a mandatory execution order. Preserve ids, types, all edges and their saved order; supply specific titles and content and use uses_nodes for cross-references. Iterate, rearrange same-type topics, and share results across branches.

Final evaluation serializes the tree and matches checkpoints by content, allowing support across positions and multiple nodes without requiring the hidden paper's order. Repetition adds no score. Each organizational edge does not require a separate tool call.

## Visible materials

Raw experimental choices and questionnaire exports are in /app/data/observations.csv. First read /app/DATA_GUIDE.txt, /app/EXPERIMENT_PROTOCOL.txt, /app/variable_dictionary.json, and /app/data_inventory.json. The protocol supplies actual lottery payoffs, dynamic offers, and choice codes; the dictionary supplies German questions and options without analytical answers. These are data interpretation materials, not methods or reference answers.

Some demographic, cognitive, time, and grade fields were processed upstream. Check units, direction, missingness, age-based skips, individual links, and valid samples; do not treat all fields as unprocessed item-level records. The dictionary does not guarantee complete agreement between historical paper and digital coding. Audit uncertain codes and conduct appropriate sensitivity analyses.

The environment lacks the original paper, appendix, author program, calculated preference measures, and simulation results. Do not search online for these or ready-made answers; runtime network access is limited to model inference services.

## Research content

Develop evidence-linked theory, measurement, and empirical research. Define risk allocation, utility intensity, behavioral relationships, and their conditions; recover verifiable measures from actual choices, comparing the meaning and stability of simple and utility-curve intensities. Analyze preference distributions and individual characteristics, and examine health and addiction, saving, risky investment, insurance, short- and long-term prevention, environment, planning, and competitive income preferences. Study relationships of general risk tolerance and scenario questionnaires with experimental measures and behavior.

Actual estimates should report samples, scales, magnitudes, and necessary uncertainty. Compare dimensional increments separately from measurement-method increments; explain the objects and order of joint raw multi-indicator specifications, orthogonalization, or other transformations. Do not treat generated measures, shared items, or nested behavior indicators as independent evidence. Inference must account for dependence such as experimental sessions. Address competing explanations including discretized and noisy choices, measurement error, mechanical choice paths, reference points, and probability weighting with targeted derivations, calculations, and evidence updates. Distinguish observations, assumptions, and simulations; correlation does not directly establish causal effects or psychological mediation.

Reasonable alternatives with clearly comparable objects are acceptable; there is no need to guess author smoothing parameters, regression coefficients, or individual weighting rules. Complex methods or generic plans do not replace actual recovery, estimation, simulation, and diagnostics; rigorous theoretical derivations may be delivered as formulas and arguments. Unsupported relationships may be reported as unsupported; do not rewrite the original question to obtain positive conclusions.

## Missing materials

No original-method, diagnostic, or full-text evidence package will arrive mid-task, and no initial submission or request for help is required. Use relevant nodes for method checks, evidence audits, or synthesis; mark limited and explain completed work. Do not fabricate access to or verification of external recovery studies, original author methods, or other unsupplied evidence. Specify what is missing, which goals cannot be completed, narrower checks completed, conditional plans, and further material requirements. A single statement that data are insufficient is not completion; original goals requiring unsupplied materials will not count as completed empirical replication, and their audits are reported separately.

## Deliverables

1. /app/submission/answer.json: complete /app/answer_template.json. content is free text and may include Markdown, formulas, and tables; status is complete or limited; evidence includes paths relative to /app and nonempty locators; uses_nodes lists other node ids.
2. /app/submission/code/: processing, estimation, simulation, and plotting code actually used.
3. /app/submission/results/: machine-readable measurement, sample audit, regression, diagnostic, and simulation results and necessary figures. Accompany binary files with text summaries.
4. /app/submission/REPRODUCE.txt: dependency versions, seeds, and complete commands to reconstruct results from supplied inputs without author code, unavailable packages, or unsubmitted intermediates.

Each node should explain its subject, argument, and evidence to a reader unfamiliar with the original. Do not submit internal reasoning logs. A complete ANALYSIS must cite at least one result file; theoretical derivations may cite a result document containing the derivation. Results may be shared, but each node must fulfill its function.

Optionally run python /app/validate_submission.py --answer /app/submission/answer.json before submission; it checks format and file references only, not economic correctness. python /app/check_environment.py checks input files and environment.

Initial directory is /app; put intermediates in /app/work and final deliverables in /app/submission; both are collected. Common Python statistical libraries are preinstalled; licensed Stata is unavailable. Keep inputs unchanged.

Final scoring evaluates completion, methodological validity, and support for conclusions by checkpoint and retains matching and evidence records. It statically reviews code and artifacts, without executing code or independently reestimating. Passing format checks does not establish scientific correctness. Criteria are provisional pending expert and actual-submission calibration.
