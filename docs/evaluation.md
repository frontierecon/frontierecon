# Evaluation

## Submission contract

Each task's `instruction.md` defines the research problem and required outputs. The submitted `submission/answer.json` must retain the scaffold's node identities, types, and edges. Nodes cite supporting files with paths and locators. The task's `validate_submission.py` checks format and reference safety; passing it does not establish scientific validity.

## Reading a run

Each model trial stores the agent’s `submission/` and `work/` directories under
`jobs/<job>/<trial>/artifacts/app/`. The isolated verifier reads the original
scaffold from its own image. Inspect `verifier/format.json` for errors and
`verifier/reward.json` for the binary `format_valid` value. A value of 1 means
the submission passed structural checks. Even a submission that marks every
node as limited can pass. The public verifier does not execute submitted code.

The batch launcher records `valid`, `invalid`, `needs_source`, `needs_supplements`,
`requires_permission` or `error` for each selected study. A smoke test reports
`smoke_ok` and skips format verification. The launcher exits nonzero if any
selected trial fails or requires additional preparation.

## Research evaluation in the paper

The research evaluation uses private checkpoint criteria and reference material.
The public tools cannot compute Substantive Rigor or Top-5 Mastery. Retain the
original artifacts, model and agent identifiers, task version and input coverage
for any separate review. Check data permissions before sharing artifacts.

The research grader matches evidence by research content, allowing relevant material at different submission nodes. Bounded initial retrieval is followed by evidence expansion when necessary. Direct citations are validated against visible text. Missing support, insufficient retrieval, and confirmed scientific errors have different outcomes.

Each checkpoint has three criteria with ordinal anchors from 0 to 4:

- **Substantive Rigor** requires that all effective criterion levels are at least 3, with no triggered critical gate.
- **Top-5 Mastery** requires that all effective criterion levels equal 4, with no triggered critical gate.

Critical gates cap affected criteria rather than unrelated work. Supplemental audit or design criteria are reported separately from the primary research score. Pending criteria retain their weight in interval estimates; unresolved evaluations do not receive a final research reward.

The report contains weighted criterion scores, checkpoint pass rates, artifact scores, coverage, and score intervals. Do not substitute an overall artifact-inclusive score for a checkpoint pass rate. Corpus-level results must state whether they use paper-level macro averages or another aggregation, and how incomplete trials are handled.
