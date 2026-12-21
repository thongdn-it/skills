from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_each_skill_has_its_own_ci_artifact_and_checksum():
    workflow = yaml.safe_load((ROOT / '.github/workflows/ci.yml').read_text())
    steps = workflow['jobs']['checks']['steps']
    checksum = next(step['run'] for step in steps if step.get('name') == 'Write archive checksum')
    uploads = {step['with']['name']: step for step in steps
               if step.get('uses', '').startswith('actions/upload-artifact@')}
    for skill in ('taskrudder', 'ads-audit'):
        assert f'sha256sum {skill}.zip > {skill}.zip.sha256' in checksum
        upload = uploads[f'{skill}-candidate']
        assert upload['if'] == "matrix.python == '3.11'"
        assert upload['with']['if-no-files-found'] == 'error'
        assert set(upload['with']['path'].splitlines()) == {
            f'dist/{skill}.zip', f'dist/{skill}.zip.sha256'
        }
