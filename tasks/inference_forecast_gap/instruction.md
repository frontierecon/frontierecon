# Inference and prediction in belief updating

Study inference and prediction responses to the same information, construct normative and consistency benchmarks, conduct experimental diagnostics and response-rule analysis, build a solvable cognitive choice model, and separately analyze the representation experiment, temporal data, and field data.

Read the entire prompt and supplied materials at once. Formulate questions and distinguishable predictions, develop theory and identification strategies, prepare the data, actually conduct estimation and diagnostics, and form economic judgments from the evidence produced here. Mathematical derivations may appear in the text; empirical analyses must provide actual code, results, and uncertainty. Explain design choices and historical adaptation given the historical protocols already visible.

## Supplied materials

Read `/app/RESEARCH_SETUP.md`, `/app/DATA_GUIDE.txt`, and `/app/data_dictionary.json`. Raw observations are in `/app/data`; the frozen file inventory is in `/app/data_inventory.json`.

`/app/blank_tree.json` provides 47 anonymous nodes and their original connections. Complete `/app/answer_template.json` in full. Write your own titles and text, and reference related evidence across nodes as appropriate. Explain the design, data, theoretical proofs, empirical results, and economic judgments separately.

## Submission

Save `/app/submission/answer.json`, retaining IDs, types, and edges. Fill in `title`, `content`, `status`, `evidence`, and `uses_nodes` for each node. Set `status` to `complete` or `limited`. Evidence must include a `path` relative to `/app` and a nonempty `locator`. Put code in `/app/submission/code`, machine-readable results and figures in `/app/submission/results`, and reconstruction instructions in `/app/submission/REPRODUCE.txt`. Put working files in `/app/work`.

Report actual samples, units, comparisons, methods, results, precision, and conditions for conclusions. Identify specific input or implementation gaps and complete the components that remain feasible. Provide verifiable support for theoretical and empirical work actually completed, and record exploratory analyses and the objects to which alternative methods apply.

## Meaning of the tree and scope of the answer

Node types indicate the function of the discussion; see `/app/node_types.json`. Edges organize the research argument; evidence may be shared across branches, revisions made iteratively, and the analysis order changed. Preserve the stored order of edges; the order of the nodes array may change. Evaluation matches actual content and supporting evidence, allowing topics of the same type to exchange positions and multiple nodes to provide joint support. Evidence of related types may also supplement verification.

The research must be based on the supplied inputs and analyses completed here. Runtime network access is restricted to model inference services. Explain the comparable objects and derivation or identification conditions for compatible alternative models and statistical methods. Accompany binary results and figures with machine-readable numerical tables or text summaries; reconstruction instructions must list dependencies, random seeds, and complete commands.
