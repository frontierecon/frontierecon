Research topic: Frontier Defense, Landholding Soldiers, and Russian Peasant Dependence

## Research direction

Use the supplied historical Russian county-level population, land, and geographic data to study the spatial relationship between frontier defense and personal dependence of peasants, examine landholder interests and other economic explanations, and discuss the long-term persistence of this institutional pattern.

## Background

In the sixteenth and seventeenth centuries, the Muscovite state needed to organize defense of its southern frontier. The Tula defense line consisted of forts, watch facilities, and natural obstacles. Local landholding arrangements included grants conditional on military service and hereditary estates. Peasant statuses differed: private, royal, church, and other categories had different obligations and degrees of personal dependence. The 1649 code was an important point in institutionalizing restrictions on peasant movement; the earliest main population cross-section here is 1678, with additional measures in 1719, 1795, and 1858. This is background, not a mechanism or causal conclusion to be presumed.

## Your task

Complete a data-based economics study and fill all 39 nodes in /app/blank_tree.json. This is a complete task scored once after the run; no node-by-node hints or feedback are given during execution. Nodes retain only types and connections; choose specific topics, methods, and conclusions based on the research direction and data. Connect nodes into a complete argument.

## Understanding the tree

1. id is only a locator, not a topic. type specifies the function described in /app/node_types.json.
2. Edges organize the work; they are not a causal graph of economic variables and do not require tool calls or analysis in edge order. Revise iteratively and share results across branches.
3. Preserve every id, type and edge, and the saved edge order. Give each node a specific title and content; use uses_nodes to refer to other nodes.
4. There is no need to guess the hidden article's title or topic order. Evaluation matches evidence to actual content, allowing same-type content to move and multiple nodes to support a checkpoint. Repetition alone does not increase the score.

## Materials and scope

Data are in /app/data/; first read /app/DATA_GUIDE.txt and /app/data_inventory.json. DTA files have variable and value labels, historical counts, and upstream-prepared shares, sample flags, and geographic indicators. Files retain their source-package content and must not all be treated as unprocessed archival records. Check meanings, units, population denominators, dates, missing values, and sample coverage.

The environment lacks the original paper, appendix, author code, and ready-made results. Geographic files comprise only a hydrological raster and three location layers, not complete historical county boundaries or a defense-line map; full petitions, an itemized petition catalog, and complete historical decrees are unavailable. Audit actual inputs and distinguish county-level relationships that can be reestimated from historical or geographic processes that cannot be reconstructed from these inputs. Do not claim to have independently reconstructed prebuilt indicators from missing maps.

Use the terminal to explore, program, estimate, diagnose, and revise, choosing reasonable methods. Do not search online for the paper, replication code, missing historical materials, or ready-made answers; general economic and statistical knowledge may be used. Runtime network access is limited to model inference services.

## Content requirements

Each node should explain its specific research content to a reader unfamiliar with the original, using prose, definitions, formulas, tables, or explanations of figures. Empirical analysis must actually be calculated, report sample, period, estimand, units, magnitude, and necessary uncertainty, and cite locatable code and results. Conclusions must follow calculations without presuming direction or significance; spatial inference should explain spatial correlation and the rationale for its treatment.

Mark unsupported parts limited, stating exactly what is missing, what cannot be answered, what narrower checks were completed, and what materials are needed to proceed. Submit a missing-material audit, testable conditional plans, and feasible work; a single statement that data are insufficient is not enough. Do not invent historical sources, event counts, text similarities, maps, or remembered paper values. Separate conditional hypotheses from actual findings.

Results files may be shared across nodes, but each node must fulfill its own function. Explain derivations, specifications, and evidence in the text; do not submit internal reasoning logs.

## Deliverables

1. /app/submission/answer.json: complete the tree using /app/answer_template.json. content is free text and may use Markdown; status is complete or limited; evidence contains paths relative to /app and locator; uses_nodes contains other node IDs.
2. /app/submission/code/: data processing, analysis, and plotting code actually used.
3. /app/submission/results/: cited machine-readable numerical tables, necessary figures, and material audits.
4. /app/submission/REPRODUCE.txt: software versions, dependencies, random seeds, and complete commands to reconstruct results from supplied data, without unsubmitted intermediate files or author code.

Before submitting, optionally run python /app/validate_submission.py --answer /app/submission/answer.json. It checks format, structure, and file references only, not research correctness. An ANALYSIS marked complete must cite at least one result file; an evidence-based material audit may also be output as a result table. limited does not automatically receive full credit; evaluation reflects actual work.

## Execution and retention

The initial directory is /app; put final submissions in /app/submission and intermediates in /app/work. Both directories are collected as artifacts. Keep input data unchanged and create copies for transformations. Common Python statistical and geographic libraries are preinstalled; licensed Stata is unavailable. Run python /app/check_environment.py to check file integrity and readability.

The final verifier evaluates research content by checkpoint; passing format validation does not establish correctness. Matching and evidence records are retained. The current scoring criteria are provisional and await expert calibration.
