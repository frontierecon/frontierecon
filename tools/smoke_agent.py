"""Infrastructure-only agent: reads inputs and writes plainly labeled smoke artifacts."""
import json
from pathlib import Path
from harbor.agents.base import BaseAgent

class SmokeAgent(BaseAgent):
    @staticmethod
    def name():return 'frontierecon-smoke'
    def version(self):return '1.0'
    async def setup(self,environment):pass
    async def run(self,instruction,environment,context):
        assert '/app/blank_tree.json' in instruction
        command='''python - <<'PY'
import json, pathlib, sys
sys.path.insert(0, '/app')
from check_environment import check
root=pathlib.Path('/app')
report=check(root)
report['kind']='infrastructure_smoke_only'
report['research_attempted']=False
for folder in ['submission','work']:
    (root/folder).mkdir(exist_ok=True)
(root/'submission/environment-smoke.json').write_text(json.dumps(report,ensure_ascii=False),encoding='utf-8')
(root/'work/smoke-marker.txt').write_text('Infrastructure only; not a research solution.\\n',encoding='utf-8')
print('Infrastructure smoke completed; no research answer or reward generated.')
PY'''
        result=await environment.exec(command=command,timeout_sec=550)
        if result.return_code!=0:raise RuntimeError(f'Environment smoke failed: {result.stderr}')
        self.logs_dir.mkdir(parents=True,exist_ok=True)
        (self.logs_dir/'smoke.txt').write_text(result.stdout or '',encoding='utf-8')

def assert_smoke_artifacts(job_dir,expected_files=8):
    reports=list(Path(job_dir).glob('*/artifacts/app/submission/environment-smoke.json'))
    assert len(reports)==1,f'Expected one collected smoke report, found {len(reports)}'
    report=json.loads(reports[0].read_text(encoding='utf-8'))
    assert report['ok'] and report['research_attempted'] is False and (report['files'] if isinstance(report['files'], int) else len(report['files']))==expected_files
    assert (reports[0].parents[1]/'work/smoke-marker.txt').is_file()
    trial=reports[0].parents[3]
    result=json.loads((trial/'result.json').read_text(encoding='utf-8'))
    assert result.get('exception_info') is None,result.get('exception_info')
    assert result.get('verifier_result') is None,'Ungraded smoke must not acquire a reward.'
    assert (trial/'artifacts/manifest.json').is_file(),'Artifact manifest needed for future regrade.'
