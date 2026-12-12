# Adoption, value, and supply of clean drinking water services

Study actual transaction demand, willingness to pay (WTP), and willingness to accept (WTA) bounds for redeemable entitlements to rural water delivery in India. Analyze contract effects on behavior and health, and use firm costs and external health inputs to evaluate private provision and public policy scenarios.

Read the complete task and supplied materials together, pose questions and distinguishable predictions, develop theoretical and identification strategies, organize data, actually estimate and diagnose, and form economic judgments based on this run's evidence. Mathematical derivations may be written in the text; empirical analysis must provide actual code, results, and uncertainty. Explain design choices and historical adaptations under the visible historical protocol.

## Supplied materials

Read `/app/RESEARCH_SETUP.md`, `/app/DATA_GUIDE.txt`, and `/app/data_dictionary.json`. Raw observations are at `/app/data`; the frozen file inventory is in `/app/data_inventory.json`.

`/app/blank_tree.json` provides 52 anonymous nodes and their original connections. Fill in `/app/answer_template.json` completely. Formulate titles and text, citing related evidence across nodes where useful. Separately explain design, data, theoretical proofs, empirical results, and economic judgments.

## Submission

Save `/app/submission/answer.json`, preserving IDs, types, and edges. Fill `title`, `content`, `status`, `evidence`, and `uses_nodes` for every node. `status` is `complete` or `limited`. Evidence contains a `path` relative to `/app` and a nonempty `locator`. Put code in `/app/submission/code`, machine-readable results and figures in `/app/submission/results`, reconstruction instructions in `/app/submission/REPRODUCE.txt`, and working files in `/app/work`.

Report actual samples, units, comparisons, methods, results, precision, and conditions on conclusions. Locate input or implementation gaps specifically and complete components that remain feasible. Give verifiable support for completed theoretical and empirical work, and record the applicability of exploratory analyses and alternative methods.

## Meaning of the tree and scope

Node types describe narrative functions; see `/app/node_types.json`. Edges organize the research argument and permit shared evidence across branches, iterative revision, and changes to analysis order. Preserve stored edge order; the nodes array may be reordered. Scoring matches actual content and supporting evidence, allowing topics of the same type to exchange places and multiple nodes to support a check. Evidence of related types may also support supplementary checks.

Research must use the supplied inputs and analyses completed in this run. Runtime network access is limited to model inference services. For compatible alternative models and statistical methods, explain comparable objects and derivation or identification conditions. Accompany binary results and figures with machine-readable numerical tables or text summaries; reconstruction instructions must list dependencies, random seeds, and complete commands.
