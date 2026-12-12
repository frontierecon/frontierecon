Research topic: Equal pay rules, firm employment, and local gender earnings gaps

## Research direction

Study how rules requiring equal pay for employees of different genders doing similar work change competition among heterogeneous workers, firms' employment allocation, search and bargaining, and group earnings. Use the supplied raw Chilean unemployment insurance records to study firm segregation and local gender monthly earnings gaps around the announcement of the 2009 rule, and evaluate competing explanations and policy conclusions.

## Background and theoretical inputs

Chile announced Law 20.348 in June 2009, effective that November. The law allows reasonable pay differences based on categories such as skills, qualifications, suitability, responsibility, or productivity, and prohibits arbitrary gender wage differences for similar work. Complaint procedures and penalties are more binding for firms with at least 10 permanent contract workers. Fixed-term workers have the same protection as permanent workers at the same firm. Firms with at least 200 permanent workers face additional transparency requirements. Institutional information and the theoretical baseline are in /app/RESEARCH_SETUP.md.

Starting from the given baseline, derive the competitive benchmark and stability and wages under an equal-pay constraint, then analyze adjustment of existing employment, search, and bargaining. General economics knowledge and reasonable alternative models may be used, but specify the corresponding primitives, necessary conditions, proofs, and scope. The setup permits an independent answer; you must supply the propositions, proofs, and empirical results.

## Complete task

Fill all 47 nodes of /app/blank_tree.json with the complete study. Scoring occurs once after the run ends. There are no node-by-node prompts, rescue snapshots, or scoring feedback during execution. Nodes retain only types and connections; determine the specific topics, methods, and conclusions from the research direction, theoretical baseline, and data.

1. id is a locator. type describes the narrative function; see /app/node_types.json.
2. Edges organize the argument and permit sharing evidence across branches and iterative revision. They are not a causal graph of variables and do not prescribe execution order.
3. Preserve every id, type, edge, and the stored order of edges. Give each node a specific title and text, and use uses_nodes to cite other nodes.
4. Scoring finds evidence in the actual content, allowing content of the same type to exchange positions and multiple nodes to support a check. There is no need to guess the hidden paper's order. Repeating a result does not add points.

## Data and scope

First read /app/DATA_GUIDE.txt, /app/data_dictionary.json, and /app/data_inventory.json. Six raw CSVs are in /app/data/1perc/ and /app/data/3perc/. All are headerless and semicolon-delimited. The dictionary follows the actual CSV column order. Raw file bytes retain the source content. The input is approximately 11.24 GB; use chunking, DuckDB, or another disk-based method to avoid loading all wage records into memory at once.

The data include sampled firms' employees' records at other employers. Check duplicates, incidental observed employers, and overlap between the two samples before constructing firm and market denominators. Check identity keys, months, contracts, unknown gender, wage rounding, and caps. Occupation and hours are unobserved; explain the objects supported by monthly earnings and whole-firm segregation.

Use the terminal to explore, derive, program, estimate, diagnose, and revise. Runtime network access is limited to model inference services. The research must be based on the task inputs and your analysis. The original paper, author code, filled DAT, and existing results are scoring-side materials.

## Research content and evidence

Theoretical ANALYSIS requires completed derivations, proofs, counterexamples, or well-supported mathematical arguments. Formulae may be written directly in content or cite a separate proof file. Method names or future plans cannot replace derivations. Distinguish existence, generality, parameter conditions, and counterexamples, especially group sizes, numbers of employers available for bargaining, wage level differences, and wage ratios.

Empirical ANALYSIS and DIAGNOSTIC must actually be performed. State sample, period, estimand, units, magnitude, standard errors or intervals, and cite locatable code and machine-readable results. Justify identification conditions and their correspondence to the data. Clustering, linear combinations, and event baseline periods should match the estimand. Conclusions must follow this run's calculations; neither direction nor significance is predetermined.

Processing pipelines and results may be shared, but nodes should perform distinct narrative functions. Clearly distinguish design, implementation verification, effect estimation, diagnostics, and conclusions. The three implementation verification positions may record whether the actual pipeline faithfully implements this submission's design, sample attrition, and output consistency; list these records separately as supplementary audits. Research quality is assessed in layers according to actual completion, applicable verification, and support for claims.

Mark incomplete parts limited, identifying specific gaps, the limited checks completed, and narrower conclusions supported. limited is scored according to actual content. Identify unknown data, unestimated numbers, and unproved propositions honestly. No internal reasoning log is required.

## Final submission

1. /app/submission/answer.json, using /app/answer_template.json. content is free text, status is complete or limited, evidence contains a path relative to /app and a nonempty locator, and uses_nodes contains other node ids.
2. /app/submission/code/, containing data processing, estimation, and plotting code actually used.
3. /app/submission/results/, containing machine-readable numerical tables, covariance, necessary figures, and data audits. Theoretical proofs may be placed here or directly in the text.
4. /app/submission/REPRODUCE.txt, with software versions, dependencies, random seeds, and complete commands to rebuild results from the six raw datasets. Put intermediate files in /app/work and have the reproduction entry point regenerate them.

Before submitting, run `python /app/validate_submission.py --answer /app/submission/answer.json`. It checks structure and references. Theoretical derivations may use text alone; empirical results still require file evidence. Passing the format check does not establish research correctness.

## Environment and evaluation

The initial directory is /app. /app/submission and /app/work are collected at the end. Python statistics, symbolic computation, DuckDB, and high-dimensional fixed-effects tools are preinstalled; see /app/work/environment/installed-packages.txt. Run `python /app/check_environment.py` to verify integrity. The environment budget is 4 cores, 16 GB memory, 48 GB task space, and 4 hours; time for a complete study depends on the model and implementation.

Scoring separately evaluates research completion, methodological validity, and support for claims, permits justified alternative methods, and retains evidence matching and review records. The scoring criteria are a trial version pending calibration with real submissions and experts.
