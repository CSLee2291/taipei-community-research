#!/usr/bin/env python3
"""E01 完整 checkout 驗證；不蒐集外部研究資料、不核准人工審核、不合併分支。"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
BASELINE = '6d80d34864446b4f529230fc5255486f6b99bab0'
ACTIVITY = 'data/json/CommunityActivities.json'
DATASETS = ('VillageProfile', 'VillageElection2026', 'VillageChiefTerm',
            'VillageChiefPolicy', 'PolicyCategory', 'VillageCommunityMapping',
            'PolicySDGsMapping', 'CommunityPolicyAlignment',
            'CommunityServiceGap', 'PolicyImplementation')
LEGACY_KEYS = {'CommunityProfile': 'profile_id', 'CommunityActivities': 'activity_id',
               'CommunityAwards': 'award_id', 'CommunitySDGs': 'community_sdg_id',
               'CommunityFunding': 'funding_id', 'CommunityAIRanking': 'ranking_id'}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def git(*args: str) -> str:
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True)


def load(relative: str):
    return json.loads((ROOT / relative).read_text(encoding='utf-8'))


def preservation(allow_fix: bool) -> dict:
    from jsonschema import FormatChecker
    from jsonschema.validators import validator_for

    original = git('show', f'{BASELINE}:{ACTIVITY}')
    actual = (ROOT / ACTIVITY).read_text(encoding='utf-8')
    expected = original.replace('"generated_at": "2026-08-03T14:49:50.985Z"',
                                '"generated_at": "2026-08-03T12:00:00Z"', 1)
    require(actual == expected, 'Activity output differs beyond the approved generated_at correction')
    activities = json.loads(actual)['records']
    require(activities == json.loads(original)['records'] and len(activities) == 50,
            'The 50 government-approved program records changed')
    require(all(r['is_example'] is False and r['record_status'] == 'verified'
                and r['participant_count'] is None and r['data_quality_flag'] == 'low_evidence'
                for r in activities), 'Approved plans must not become completed outcomes')

    protected = ['AGENTS.md', 'data', 'research/sources', 'research/mappings',
                 'docs/methodology.md', 'docs/evaluation-model.md', 'dashboard', 'website']
    protected += [f'docs/sprints/election2026/SprintE{i:02d}.md' for i in range(2, 14)]
    for filename in git('ls-tree', '-r', '--name-only', BASELINE, '.github/workflows').splitlines():
        protected.append(filename)
    changed = set(git('diff', '--name-only', BASELINE, '--', *protected).splitlines())
    require(changed <= {ACTIVITY}, f'Protected historical/provenance/workflow files changed: {sorted(changed)}')
    worktree = set(git('diff', 'HEAD', '--name-only').splitlines())
    require(worktree <= ({ACTIVITY} if allow_fix else set()),
            f'Unexpected tracked regeneration changes: {sorted(worktree)}')

    for name, key in LEGACY_KEYS.items():
        schema = load(f'data/schema/{name}.schema.json')
        rows = load(f'data/json/{name}.json')['records']
        validator = validator_for(schema)
        validator.check_schema(schema)
        validator(schema, format_checker=FormatChecker()).validate(rows)
        require(all(r[key] for r in rows) and len({r[key] for r in rows}) == len(rows),
                f'{name}: missing or duplicate primary key')

    catalog = load('data/schema/election2026-catalog.json')['datasets']
    require(set(catalog) == set(DATASETS) and len(catalog) == 10, 'E01 catalog changed')
    for name in DATASETS:
        publication = load(f'data/json/{name}.json')
        require(publication['research_status'] == 'scaffold_only'
                and publication['record_count'] == 0 and publication['records'] == [],
                f'{name}: E01 must remain scaffold-only')
        with (ROOT / f'data/csv/{name}.csv').open(encoding='utf-8', newline='') as handle:
            require(len(list(csv.reader(handle))) == 1, f'{name}: unexpected CSV data rows')

    profiles = load('data/json/CommunityProfile.json')['records']
    database = load('data/processed/wanhua-community-associations.json')
    crosschecked = sum(r['source_comparison']['present_in_citywide_dataset']
                       for r in database['communities'])
    with (ROOT / 'research/sources/wanhua-community-activity-approvals-2023-2026.csv').open(
            encoding='utf-8', newline='') as handle:
        source_rows = list(csv.DictReader(handle))
    require(len(profiles) == len(database['communities']) == 33 and crosschecked == 31,
            'Historical profile baseline changed')
    require(len(source_rows) == len({r['source_record_id'] for r in source_rows}) == 50,
            'Approval source count/IDs changed')
    require(len({r['community_id'] for r in source_rows}) == 18, 'Approval coverage changed')
    stats = load('data/processed/wanhua-community-activity-statistics.json')
    require(stats['evidence_scope'] == 'approved_plan' and stats['record_count'] == 50
            and stats['association_coverage_count'] == 18
            and stats['association_without_matched_activity_count'] == 15,
            'Formal statistics include unsupported records')
    return {'status': 'passed', 'baseline': BASELINE, 'profiles': 33,
            'crosschecked_profiles': 31, 'approved_programs': 50,
            'matched_associations': 18, 'unmatched_associations': 15,
            'completed_activities': None, 'scaffold_datasets': 10,
            'program_records_sha256': hashlib.sha256(json.dumps(activities, ensure_ascii=False,
                sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
            'protected_changes': sorted(changed), 'tracked_regeneration_changes': sorted(worktree)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--allow-generated-at-fix', action='store_true',
                        help='僅限首次修復；仍逐位元組限制為已核對的單一時間戳變更。')
    parser.add_argument('--check-preservation', action='store_true')
    args = parser.parse_args()
    if args.check_preservation:
        try:
            print(json.dumps(preservation(args.allow_generated_at_fix), ensure_ascii=False, indent=2))
            return 0
        except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as error:
            print(f'FAILED: {error}', file=sys.stderr)
            return 1

    require(sys.version_info[:2] == (3, 12), 'Run the complete E01 suite using Python 3.12')
    output = Path(tempfile.mkdtemp(prefix='e01-validation-', dir=os.environ.get('RUNNER_TEMP')))
    if os.environ.get('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as handle:
            handle.write(f'log_directory={output}\n')
    py = sys.executable
    commands = [
        ('python-version', [py, '--version'], ROOT),
        ('node-version', ['node', '--version'], ROOT),
        ('npm-version', ['npm', '--version'], ROOT),
        ('dependencies', [py, '-m', 'pip', 'install', '-r', 'research/requirements-election2026.txt'], ROOT),
        ('e01-validator', [py, 'research/scripts/validate-election2026.py'], ROOT),
        ('e01-tests', [py, '-m', 'unittest', 'discover', '-s', 'research/tests', '-p', 'test_election2026.py', '-v'], ROOT),
        ('python-syntax', [py, '-m', 'compileall', '-q', 'research/scripts', 'research/tests'], ROOT),
        ('legacy-before', ['node', 'research/scripts/validate-data-layer.mjs'], ROOT),
        ('parity-before', ['node', 'research/scripts/export-data-layer-json.mjs', '--check'], ROOT),
        ('markdown-links', ['node', 'research/scripts/check-markdown-links.mjs'], ROOT),
        ('historical-profiles', ['node', 'research/scripts/build-wanhua-database.mjs'], ROOT),
        ('historical-approvals', ['node', 'research/scripts/build-community-activities.mjs'], ROOT),
        ('legacy-after', ['node', 'research/scripts/validate-data-layer.mjs'], ROOT),
        ('parity-after', ['node', 'research/scripts/export-data-layer-json.mjs', '--check'], ROOT),
        ('static-site', ['node', 'research/scripts/build-static-site.mjs'], ROOT),
        ('dashboard-install', ['npm', 'ci'], ROOT / 'dashboard'),
        ('dashboard-test', ['npm', 'test'], ROOT / 'dashboard'),
        ('dashboard-lint', ['npm', 'run', 'lint'], ROOT / 'dashboard'),
        ('dashboard-build', ['npm', 'run', 'build'], ROOT / 'dashboard'),
        ('preservation', [py, 'research/scripts/run-e01-validation.py', '--check-preservation']
            + (['--allow-generated-at-fix'] if args.allow_generated_at_fix else []), ROOT),
        ('diff-whitespace', ['git', 'diff', '--check'], ROOT),
    ]
    if not args.allow_generated_at_fix:
        commands.append(('tracked-diff', ['git', 'diff', '--exit-code', 'HEAD'], ROOT))
    results = []
    for name, command, cwd in commands:
        started = datetime.now(timezone.utc).isoformat()
        print(f'::group::{name}: {shlex.join(command)}', flush=True)
        log = output / f'{name}.log'
        with log.open('w', encoding='utf-8') as handle:
            try:
                result = subprocess.run(command, cwd=cwd, stdout=handle,
                                        stderr=subprocess.STDOUT, timeout=900, check=False)
                code = result.returncode
            except subprocess.TimeoutExpired:
                code = 124
                handle.write('\nTIMEOUT after 900 seconds\n')
            except OSError as error:
                code = 127
                handle.write(f'\nEXECUTION ERROR: {error}\n')
        print(log.read_text(encoding='utf-8', errors='replace'), flush=True)
        print(f'EXIT_CODE={code}\n::endgroup::', flush=True)
        results.append({'check': name, 'command': shlex.join(command),
                        'directory': str(cwd.relative_to(ROOT)) or '.', 'exit_code': code,
                        'started_at': started, 'finished_at': datetime.now(timezone.utc).isoformat()})
    report = {'head_sha': git('rev-parse', 'HEAD').strip(), 'python': sys.version,
              'allow_generated_at_fix': args.allow_generated_at_fix,
              'results': results, 'failed': [r['check'] for r in results if r['exit_code'] != 0]}
    (output / 'summary.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as handle:
            handle.write('| E01 check | Exit code |\n| --- | ---: |\n')
            handle.writelines(f"| {r['check']} | {r['exit_code']} |\n" for r in results)
    print(json.dumps(report, ensure_ascii=False, indent=2), flush=True)
    return 1 if report['failed'] else 0


if __name__ == '__main__':
    raise SystemExit(main())
