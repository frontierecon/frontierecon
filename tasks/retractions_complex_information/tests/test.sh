#!/bin/sh
set -eu
cd /tests
python -I - <<'END'
import json, sys
from pathlib import Path
sys.path.insert(0, '/tests')
from validate_submission import validate
root = Path('/app')
try:
    result = validate(root/'submission/answer.json',root)
except Exception as exc:
    result = {'valid': False, 'scope': 'format_only', 'errors': [type(exc).__name__]}
out = Path('/logs/verifier')
out.mkdir(parents=True,exist_ok=True)
(out/'format.json').write_text(json.dumps(result))
(out/'reward.json').write_text(json.dumps({'format_valid': int(result['valid'])}))
END
