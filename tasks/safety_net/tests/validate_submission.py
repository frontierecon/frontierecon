"""Check serialization and evidence paths without classifying the economic quality of nodes."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def validate(answer_path, root=ROOT):
    errors = []
    expected = json.loads((ROOT / 'blank_tree.json').read_text())
    try:
        answer = json.loads(answer_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return dict(valid=False, scope="format_only", errors=[str(exc)])
    if not isinstance(answer, dict) or not isinstance(answer.get("nodes"), list):
        return dict(valid=False, scope="format_only", errors=["Answer requires a nodes list."])
    nodes = answer["nodes"]
    lookup = {n["id"]: n["type"] for n in expected["nodes"]}
    ids = [n.get("id") for n in nodes if isinstance(n, dict)]
    if any(not isinstance(i, str) for i in ids) or len(ids) != len(set(str(i) for i in ids)):
        errors.append("Node IDs must be unique strings.")
    if set(str(i) for i in ids) != set(lookup):
        errors.append(f"All {len(lookup)} required IDs must be present.")
    if answer.get("edges") != expected["edges"]:
        errors.append("Edges and saved order must match the blank tree.")
    for node in nodes:
        if not isinstance(node, dict):
            errors.append("Each node must be an object.")
            continue
        key = node.get("id")
        if not isinstance(key, str) or key not in lookup:
            continue
        if node.get("type") != lookup[key]:
            errors.append(f"{key} has incorrect type.")
        for field in ["title", "content"]:
            if not isinstance(node.get(field), str) or not node[field].strip():
                errors.append(f"{key} needs nonempty {field}.")
        if node.get("status") not in {"complete", "limited"}:
            errors.append(f"{key} needs complete or limited status.")
        uses = node.get("uses_nodes")
        if not isinstance(uses, list) or any(not isinstance(i, str) or i not in lookup or i == key for i in uses):
            errors.append(f"{key} has invalid node references.")
        evidence = node.get("evidence")
        if not isinstance(evidence, list):
            errors.append(f"{key} evidence must be a list.")
            continue
        for entry in evidence:
            if not isinstance(entry, dict) or not isinstance(entry.get("path"), str) or not isinstance(entry.get("locator"), str) or not entry["locator"].strip():
                errors.append(f"{key} evidence requires a path and nonempty locator.")
                continue
            relative = Path(entry["path"])
            target = (root / relative).resolve()
            allowed = any(target.is_relative_to((root / folder).resolve()) for folder in ["submission", "work", "data"])
            if relative.is_absolute() or ".." in relative.parts or not target.is_relative_to(root.resolve()) or not allowed or not target.is_file():
                errors.append(f"{key} evidence must reference an existing file in submission, work or data.")
    for name in ["submission/code", "submission/results", "submission/REPRODUCE.txt"]:
        if not (root / name).exists():
            errors.append("Missing " + name)
    return dict(valid=not errors, scope="format_only", nodes=len(nodes), errors=errors,
                note="Theoretical proofs may be in content. Empirical implementation and scientific quality are evaluated by the private rubric.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--answer", type=Path, default=Path("submission/answer.json"))
    args = parser.parse_args()
    result = validate(ROOT / args.answer)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result["valid"] else 1)
