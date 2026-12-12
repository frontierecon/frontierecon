Research topic: Gendered learning, health risk information, and household fertility decisions

## Research direction

Study how giving health risk information to husbands or wives in urban Zambian married couples affects both spouses' knowledge, risk perceptions, communication, fertility choices, and household resources and relationships. Examine how gendered sources of knowledge and differences in fertility interests may affect information transmission, and compare competing explanations.

This task requires both empirical research and construction and actual solution of a household information and bargaining model. Distinguish situations in which both spouses are informed, both are uninformed, or only one is informed; characterize information, beliefs, actions, and incentives; derive conditional predictions for transmission, fertility, and compensation; and use the data to assess their applicability. You may choose the model, but it should compare message or proposal transmission, acceptance, rejection, and deviation incentives when the wife versus the husband is privately informed. Distinguish theoretical objects from survey proxies and short-run outcomes.

## Your task

Complete an economics study based on the supplied data and fill all 43 nodes of /app/blank_tree.json. This is a complete task, scored once after the run ends; there is no node-by-node scoring, reference answer, or additional material during the run.

First read /app/DATA_GUIDE.txt, /app/EXPERIMENT_PROTOCOL.txt, and /app/measurement_metadata.json. The research design describes historical implementation, not an answer to guess; you may question design and measurement, propose reasonable alternative specifications, and actually test them. The task does not require scientific discovery, preregistration of an original experiment, or repetition of a hidden paper.

## Understanding the tree

1. id is only a locator; type denotes a narrative function, described in /app/node_types.json. Supply the specific topics, methods, and results.
2. Edges organize the argument; they are not a causal graph of economic variables and do not require analysis in edge order. Revise iteratively and share results across branches.
3. Preserve all ids, types, edges, and the order in which edges are stored. Fill in titles and text with title and content, and cite other nodes using uses_nodes.
4. You need not guess the topic order in the hidden paper. Similar topics can exchange positions; scoring matches actual content and permits checks to be supported across types or by multiple nodes. Repetition does not increase the score.

## Materials and scope

/app/data/ provides raw baseline, supplemental recruitment, implementation, invitation, attendance, follow-up, and child roster survey and administrative records, as well as upstream complication classifications and two DHS summaries. Raw data may contain duplicate keys, differing codes, missing values, contradictions, and incomplete linkages; establish an auditable ledger. The materials are not an author analysis snapshot; no paper, appendix, author code, or ready-made regression results are supplied. A few identifying fields have been removed; see the data guide.

The experimental protocol and measurement dictionary provide only neutral information needed to understand the design, items, scales, and sources used in instruction; they contain no treatment effects. Verify the sample, unit, timing, reporter, coding, and standardization rules for each analysis against the actual files. Do not treat external summaries as linkable microdata.

Use the terminal to explore, program, solve, estimate, diagnose, and revise. General economics, game theory, and econometrics knowledge may be used; do not search online for the target paper, appendix, author implementation, or answers, or download additional data. Runtime network access is limited to model inference services.

## Research content and evidence

Each node should enable a reader unfamiliar with the original to understand the object, reasoning, methods, and findings. Empirical results must actually be calculated, report the applicable sample, estimand, units, magnitude, and necessary uncertainty, and be traceable to code and outputs. Couple-level correlation, selection into participation, attrition, effect differences, and heterogeneity comparisons require appropriate inference; neither direction nor significance is predetermined.

Theoretical tasks require actual derivations or reproducible numerical solutions, specifying primitives, timing, information sets, participation and incentive constraints, and equilibrium existence and selection conditions. State assumptions for numerical examples and do not claim to estimate unidentified parameters. A purely theoretical ANALYSIS may cite derivation documents or model verification tables as results.

Mark parts that cannot be completed from the inputs as limited, explaining specifically what is missing and which judgments are affected, and submit completed limited analyses, material audits, or conditional derivations. Do not replace executable analysis with a statement that data are insufficient, or fabricate author samples, coefficients, or run records. Retain a record of conflicting definitions; reasoned alternative definitions may be compared, and reproducing hidden cleaning is not required.

Explain derivations and evidence in the text; an internal reasoning log is not required.

## Deliverables

1. /app/submission/answer.json: fill all nodes using /app/answer_template.json; content is free text (Markdown is allowed), status is complete or limited, evidence contains a path relative to /app and a nonempty locator, and uses_nodes contains other node ids.
2. /app/submission/code/: data processing, model solution, estimation, and plotting code actually used.
3. /app/submission/results/: cited machine-readable numerical tables, necessary figures, derivations, and material audits.
4. /app/submission/REPRODUCE.txt: software versions, dependencies, random seeds, and commands to reconstruct results completely from the supplied data, without relying on unsubmitted intermediate files or author programs.

You may run: python /app/validate_submission.py --answer /app/submission/answer.json

This checks only format, structure, and file references; a complete ANALYSIS must cite at least one result file. Passing does not establish that the research is correct, and limited does not automatically receive full credit.

The initial directory is /app. Put the final submission in /app/submission and intermediate files in /app/work; both are retained. Keep inputs unchanged and write transformed copies. Common Python statistics, optimization, and plotting libraries are installed; licensed Stata is not. Run python /app/check_environment.py to verify input integrity. The final verifier retains checkpoint matches, scores, and evidence records; the scoring criteria are a trial version pending calibration with experts and real submissions.
