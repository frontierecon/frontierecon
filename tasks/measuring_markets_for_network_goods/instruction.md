# Measuring markets for network goods

Study how individual exit and collective network changes affect substitution among digital platforms, and evaluate market boundaries using valuations, a mechanism survey, and actual time allocation. You receive the entire prompt and materials at once; submit a complete answer after finishing the research.

Formulate economic questions and distinguishable predictions in the given historical setting, build a solvable network choice model, define the objects and identification conditions, construct analysis samples, perform estimation and targeted diagnostics, and draw conclusions from the evidence produced here. Theoretical derivations may appear directly in the text. Empirical analysis should include actual code, results, and uncertainty.

The scope includes the distinction between fixed networks and equilibrium adjustment, paired valuations under three deactivation scenarios, the mapping between complete removal and demand diversion, platform functions and network channels, and actual time allocation in a campus time-limit challenge. Assess the relationships and comparability of these objects using available evidence. Describe proposed designs and actual historical implementation separately.

## Supplied materials

Read `/app/RESEARCH_SETUP.md` and `/app/DATA_GUIDE.txt`. `/app/data` contains anonymous questionnaires, app-level durations, quality flags, and an initial app classification. See `/app/data_inventory.json` for file inventory and hashes.

`/app/blank_tree.json` retains the types and connections of 49 anonymous nodes. Complete every node of `/app/answer_template.json`, writing your own titles and text. Node positions support location and retrieval; grading permits related evidence across nodes to jointly support a judgment.

The independent mechanism survey contains both open-ended and structured questions. You may declare and perform retrospective coding, robustness checks, and design assessment, accurately describing the materials already visible. The overall task does not include sealed blinded first answers or staged release.

## Submission

Save the complete tree as `/app/submission/answer.json`, retaining anonymous IDs, types, and edges. Give each node `title`, `content`, `status`, `evidence`, and `uses_nodes`. Use `complete` or `limited` for `status` according to actual work. Evidence references require a `path` relative to `/app` and a nonempty `locator`.

Put analysis code in `/app/submission/code`, machine-readable results and figures in `/app/submission/results`, and reconstruction instructions in `/app/submission/REPRODUCE.txt`. Save working files in `/app/work`.

Explain samples, units, comparisons, methods, results, precision, and conditions for conclusions in the text. Locate data gaps at the affected steps and complete analyses that remain feasible. Published paper numbers and directions cannot substitute for evidence actually produced in this answer.

## Meaning of the tree and scope of the answer

Node types indicate the function of the discussion; see `/app/node_types.json`. Edges organize the research argument; evidence may be shared across branches, revisions made iteratively, and the analysis order changed. Preserve the stored order of edges; the order of the nodes array may change. Evaluation matches actual content and supporting evidence, allowing topics of the same type to exchange positions and multiple nodes to provide joint support. Evidence of related types may also supplement verification.

The research must be based on the supplied inputs and analyses completed here. Runtime network access is restricted to model inference services. Explain the comparable objects and derivation or identification conditions for compatible alternative models and statistical methods. Accompany binary results and figures with machine-readable numerical tables or text summaries; reconstruction instructions must list dependencies, random seeds, and complete commands.
