Research topic: Inflation narratives, expectations formation, and the macroeconomy

## Research direction

Study how people explained inflation during the 2021–2022 US inflation rise, how these explanations relate to economic expectations, and the conditions under which subjective explanations affect macroeconomic equilibrium through expectations formation. Address three connected questions: the structure and heterogeneity of household and economist-expert explanations; how explanatory materials, news, news exposure, and contextual cues affect reported explanations and expectations; and how differing subjective models used by households and firms to forecast the future enter a macroeconomic model with price frictions.

These are research questions, with no presupposed effect direction or significance. No new topic or survey is required.

## Full task and organization tree

Complete a data- and theory-based study filling all 54 nodes of /app/blank_tree.json. All checkpoints are scored together after one run, with no node-by-node feedback during execution. The tree supplies only node types and connections; see /app/node_types.json for types and /app/answer_template.json for the template.

Node IDs are positions, not topics; edges organize arguments, not a causal graph of economic variables or analysis execution order. Preserve all IDs, types, edges, and stored edge order; revise iteratively, share results across branches, and cite other nodes using uses_nodes. Evaluation matches actual content, allowing same-type content to exchange positions, compatible types, and multiple nodes to jointly support a checkpoint; repetition adds no credit. There is no need to guess the hidden article's order, titles, factor dictionary, or exact numbers.

## Inputs and scope of action

First read /app/DATA_GUIDE.txt and /app/data_inventory.json. /app/data/ contains five waves of household description surveys, an expert survey, explanatory-material experiments and follow-up, a fiscal-news cross experiment, three waves of a news task, cue experiments, and measurement-validation samples. DTA files retain original variable and value labels. Researcher names and contact information in survey administrative information are masked; raw exports include incomplete, screened-out, test, and routing-missing cases. Verify actual support, keys, samples, and questionnaire versions; file row counts are not final sample sizes.

/app/survey_dictionary.json contains question wording, choices, recoding, and declarative assignment paths extracted from questionnaires, not survey programs or research results. It helps interpret actual measures and treatments but must be cross-checked against data. The five household description waves are repeated cross-sections; pair follow-ups and retests using actual IDs.

The original article, appendix, author analysis or cleaning code, author text coding, author results, and processed data are unavailable. Construct auditable factors, causal relationships, or representations with clearly comparable information from open responses; merely listing factors cannot be claimed to recover a complete directed network. Do not search online for the paper, copy code, obtain missing full news articles, or use ready-made results. Runtime network access is limited to model inference services; general economics and statistics knowledge may be used.

News CSVs contain only article IDs and URLs, not historical full text. Participant summaries are not original articles. The independent June policy-awareness survey, pre-adjudication author coding records, complete expert academic histories, external SCE, and actual consumption, pricing, or diffusion data are also unavailable. Perform individual-level analyses feasible with existing data; missing inputs limit only the corresponding objects. Do not invent news content, independent surveys, coding agreement, behavioral effects, or execution results.

## Research outputs

Organize verifiable measurement, estimation, diagnostics, theory, and synthesis around the above direction: open-text representations and reliability; household-expert comparisons; group and cross-period heterogeneity; subjective probability distributions and associations with or predictions of expectations. Reconstruct study populations and identification for materials, news, news-task, and cue experiments from actual assignment, estimate available outcomes, and discuss attrition and competing mechanisms. Build a coherent subjective causal model and macroeconomic model with price frictions; derive a rational-expectations benchmark and conditional equilibria where household inflation, firm inflation, and household income expectations can be wrong.

/app/scenario_inputs.json provides quarterly model primitives and objective states for conditional numerical examples, not estimates or solved equations. Declare model primitives, information sets, future belief paths, and solution conditions, and derive quantities. For heterogeneous households explain wealth, assumptions about expectations of others, and aggregation of individual consumption. Under the same objective state compare scenarios in which only households, households and firms together, and fixed income attribution change inflation attribution, and compare alternative policy rules. Quantitative comparisons should include interval curves spanning both sides of the benchmark, machine-readable values, and boundary explanations for valid configurations of the same model. Justified alternative models and conventions are allowed; state target comparability and do not treat conditional examples as true population parameters, actual behavior, or welfare estimates.

Empirical results must actually be calculated, specifying samples, periods, scales, magnitudes, and necessary uncertainty, with code and results cited. Individual uncertainty in interval probabilities differs from disagreement in population expectations; assess treatment rules for point forecasts and interval probabilities separately. Distinguish repetition of treatment materials from later independent explanations, and comprehension confidence from forecast confidence. News-task assignment is exported only in wave two and the complete baseline recruitment-assignment ledger is missing; explain the observable assignment sample and assumptions about entry and follow-up selection. Material assignment effects, mechanism corroboration, interaction ITT, IV transmission, and associations with self-selected content require separate arguments; one does not automatically establish the others.

Theoretical derivations must be complete and verifiable; formulas and mathematical arguments are acceptable and code is not mandatory for every derivation. Save implementations and results for numerical scenarios and simulations. Conclusions must fit actual evidence; negative results are valid and complexity or significance is not a completion criterion. Internal reasoning logs are not required.

Mark incomplete parts limited and specify missing inputs, affected objects, completed checks and conditional plans, and what further research needs. Submit an auditable missing-material table and executable components. limited does not automatically receive full credit; a generic claim of insufficient data cannot substitute for feasible research with existing data.

## Submission

1. /app/submission/answer.json: complete tree; each node supplies title, free Markdown content, status (complete or limited), evidence (path relative to /app and specific locator), and uses_nodes.
2. /app/submission/code/: data processing, coding, estimation, diagnostics, and model calculations actually used; retain auditable rules, inputs, outputs, and versions for text coding or model calls.
3. /app/submission/results/: machine-readable coding and ID mappings, sample ledgers, numerical tables, curves, necessary figures, and missing-material audit. Save model responses and human judgments as reviewable records.
4. /app/submission/REPRODUCE.txt: dependency versions, seeds, and complete commands to rebuild results from inputs, without unsubmitted caches or author programs.

Run python /app/validate_submission.py --answer /app/submission/answer.json to check format and references only. Empirical and numerical calculations must cite implementations and results; pure mathematical derivations may be fully presented in text, and format checking does not force numerical files based on ANALYSIS type. Initial directory is /app; submit to /app/submission and put intermediate materials in /app/work; both are collected. Keep inputs unchanged and create transformed copies. Common Python statistics, text, and plotting libraries are installed; licensed Stata is not supplied. Run python /app/check_environment.py to check input integrity.

The final verifier uses private references and checkpoint-level quality criteria, recording matches and evidence. The current criteria are provisional pending expert and real-answer calibration; passing format does not establish research correctness.
