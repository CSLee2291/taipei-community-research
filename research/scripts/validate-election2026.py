#!/usr/bin/env python3
"""離線驗證V2前瞻層；不蒐集來源、不改歷史資料、不代替人工審核。"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import math
import sys
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlparse
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[2]
FORMAL = {'verified', 'derived'}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def validate_json(value, schema, registry):
    Draft202012Validator.check_schema(schema)
    errors = list(Draft202012Validator(schema, registry=registry, format_checker=FormatChecker()).iter_errors(value))
    require(not errors, '; '.join(f'{list(e.absolute_path)}: {e.message}' for e in errors[:5]))


def index(rows, key, label):
    result = {}
    for row in rows:
        require(row[key] not in result, f'{label}: duplicate {key}')
        result[row[key]] = row
    return result


def reviewed(row):
    return row['review_status'] == 'approved' and bool(row['reviewer_role']) and row['reviewed_on'] is not None


def eligible(row):
    return row.get('is_example') is False and row.get('data_quality_flag') != 'synthetic_example' and row.get('record_status') in FORMAL and row.get('review_status') == 'approved'


def csv_value(value):
    return '' if value is None else str(value).lower() if isinstance(value, bool) else str(value)


def source_ready(source, root):
    require(source['access_status'] == 'verified_snapshot', 'Index/metadata is not verified evidence')
    require(source['snapshot_path'] and source['sha256'] and source['license'], 'Source snapshot/hash/license missing')
    require(source['document_date_status'] != 'pending', 'Source date pending')
    require(source['document_date_status'] != 'verified' or source['document_date'] is not None, 'Verified date missing')
    path = (root / source['snapshot_path']).resolve()
    require(path.is_relative_to(root.resolve()), 'Snapshot path escapes repository')
    require(path.is_file(), 'Source snapshot missing')
    require(hashlib.sha256(path.read_bytes()).hexdigest() == source['sha256'], 'Source SHA256 mismatch')


def official(source):
    host = (urlparse(source['url']).hostname or '').lower()
    return any(host == d or host.endswith('.' + d) for d in ('cec.gov.tw', 'gov.taipei', 'gov.tw'))


def validate(root: Path, counts=None):
    root = root.resolve()
    schemas = root / 'data/schema'
    common = load(schemas / 'Election2026Common.schema.json')
    registry = Registry().with_resource(common['$id'], Resource.from_contents(common))
    names = load(schemas / 'election2026-catalog.json')['datasets']
    sources = load(root / 'research/sources/election2026-sources.json')
    todos = load(root / 'research/todos/election2026-todos.json')
    validate_json(sources, load(schemas / 'Election2026Sources.schema.json'), registry)
    validate_json(todos, load(schemas / 'Election2026Todos.schema.json'), registry)
    source_index = index(sources, 'source_id', 'sources')
    todo_index = index(todos, 'todo_id', 'todos')
    for source in sources:
        require(urlparse(source['url']).scheme in {'http', 'https'}, 'Invalid source URL scheme')
        require(source['todo_id'] is None or source['todo_id'] in todo_index, 'Source TODO unresolved')
        if source['access_status'] == 'verified_snapshot':
            source_ready(source, root)
        else:
            require(source['todo_id'] is not None, 'Unverified source requires TODO')
        require(source['document_date'] is None or source['document_date'] <= source['accessed_on'], 'Source date after access')
    tables, contracts, indexes = {}, {}, {}
    envelope_fields = {'dataset', 'schema_version', 'data_version', 'generated_on', 'research_status', 'record_count', 'records'}
    for name in names:
        contract = load(schemas / f'{name}.schema.json')
        publication = load(root / f'data/json/{name}.json')
        require(set(publication) == envelope_fields, f'{name}: envelope fields')
        require(publication['dataset'] == name and publication['schema_version'] == '2.0.0', f'{name}: envelope identity')
        require(isinstance(publication['data_version'], str) and bool(publication['data_version']), 'Missing data version')
        date.fromisoformat(publication['generated_on'])
        require(publication['research_status'] in {'scaffold_only', 'research_in_progress', 'reviewed_release'}, 'Invalid research status')
        rows = publication['records']
        validate_json(rows, contract, registry)
        require(type(publication['record_count']) is int and publication['record_count'] == len(rows), 'Wrong record count')
        require(publication['research_status'] != 'scaffold_only' or not rows, 'Scaffold contains observations')
        fields = contract['x-csv-columns']
        require(fields == list(contract['items']['properties']) + list(common['properties']), 'CSV contract differs from schema')
        with (root / f'data/csv/{name}.csv').open(encoding='utf-8', newline='') as handle:
            csv_rows = list(csv.reader(handle, strict=True))
        require(csv_rows and csv_rows[0] == fields, f'{name}: CSV header mismatch')
        require(len(csv_rows) == len(rows) + 1, f'{name}: CSV/JSON row count mismatch')
        for row, csv_row in zip(rows, csv_rows[1:]):
            require(csv_row == [csv_value(row[f]) for f in fields], f'{name}: CSV/JSON value mismatch')
            require(all(not isinstance(v, float) or math.isfinite(v) for v in row.values()), 'Non-finite value')
            require(not row['is_example'] and row['data_quality_flag'] != 'synthetic_example', 'Synthetic data in publication')
            require(row['todo_id'] is None or row['todo_id'] in todo_index, 'Record TODO unresolved')
            sid = row['source_id']
            require(sid is None or sid in source_index, 'Source FK unresolved')
            require(sid is not None or row['todo_id'] is not None, 'Missing source requires TODO')
            require(row['review_status'] != 'approved' or reviewed(row), 'Approval lacks reviewer/date')
            if row['record_status'] in FORMAL:
                require(reviewed(row) and sid is not None, 'Formal record lacks reviewed source')
                source = source_index[sid]
                source_ready(source, root)
                if source['media_type'] == 'pdf':
                    require(row['source_page'] is not None, 'PDF page missing')
                    require(source['page_count'] is None or row['source_page'] <= source['page_count'], 'PDF page exceeds source')
                else:
                    require(row['source_locator'], 'Source locator missing')
                kind = {'VillageElection2026': 'election_results', 'VillageChiefPolicy': 'official_bulletin'}.get(name)
                if kind:
                    require(official(source) and source['source_kind'] == kind, 'Wrong official evidence kind')
            require(datetime.fromisoformat(row['created_at'].replace('Z', '+00:00')) <= datetime.fromisoformat(row['updated_at'].replace('Z', '+00:00')), 'Reversed timestamps')
            require(row['reviewed_on'] is None or row['reviewed_on'] <= date.today().isoformat(), 'Future human review')
        require(publication['research_status'] != 'reviewed_release' or all(eligible(r) for r in rows), 'Unreviewed release')
        tables[name], contracts[name] = rows, contract
        indexes[name] = index(rows, contract['x-primary-key'], name)
    legacy_needed = any(row.get('community_id') is not None for rows in tables.values() for row in rows)
    indexes['CommunityProfile'] = index(load(root / 'data/json/CommunityProfile.json')['records'], 'community_id', 'legacy') if legacy_needed else {}
    checked_fks = 0
    for name, rows in tables.items():
        for row in rows:
            for ref in contracts[name]['x-foreign-keys']:
                value = row[ref['field']]
                if value is None:
                    require(ref['nullable'], 'Required FK null')
                    continue
                parent = indexes[ref['table']].get(value)
                require(parent is not None, f'{name}: unresolved FK {ref["field"]}')
                require(not parent.get('is_example') and parent.get('data_quality_flag') != 'synthetic_example', 'Synthetic parent')
                if eligible(row):
                    require(parent.get('record_status') in FORMAL, 'Formal relation to draft parent')
                    require(ref['table'] == 'CommunityProfile' or eligible(parent), 'Formal relation to unreviewed parent')
                checked_fks += 1
            semantics(name, row, indexes, source_index, root)
    for name, fields in [('VillageProfile', ['official_code']), ('VillageElection2026', ['village_id', 'election_date']), ('VillageChiefPolicy', ['term_id', 'policy_sequence']), ('PolicyCategory', ['category_code'])]:
        keys = [tuple(r[f] for f in fields) for r in tables[name] if all(r[f] is not None for f in fields)]
        require(len(keys) == len(set(keys)), f'{name}: duplicate natural key')
    for key in indexes['PolicyCategory']:
        seen = set()
        while key is not None:
            require(key not in seen, 'Category hierarchy cycle')
            seen.add(key)
            key = indexes['PolicyCategory'][key]['parent_category_id']
    for name, expected in (counts or {}).items():
        require(name in tables and len(tables[name]) == expected, f'{name}: expected {expected} records')
    return {'status': 'passed', 'datasets': {n: len(r) for n, r in tables.items()}, 'formal_records': {n: sum(eligible(r) for r in rows) for n, rows in tables.items()}, 'checked_foreign_keys': checked_fks, 'legacy_parent_loaded': legacy_needed, 'scope': 'new layer only; not legacy validation'}


def semantics(name, r, idx, sources, root):
    for a, b in [('valid_from', 'valid_to'), ('term_start', 'term_end'), ('target_start', 'target_end'), ('period_start', 'period_end'), ('actual_start', 'actual_end')]:
        require(r.get(a) is None or r.get(b) is None or r[a] <= r[b], 'Reversed date interval')
    if name == 'VillageElection2026' and eligible(r):
        require(r['elected_name_zh'] and r['result_status'] == 'official_declared', 'Official winner missing')
    if name == 'VillageChiefTerm' and r['election_id']:
        e = idx['VillageElection2026'][r['election_id']]
        require(r['village_id'] == e['village_id'], 'Term/election village conflict')
        require(r['chief_name_zh'] is None or e['elected_name_zh'] is None or r['chief_name_zh'] == e['elected_name_zh'], 'Term/election name conflict')
    if name == 'PolicySDGsMapping':
        require(r['sdg_target'] is None or int(r['sdg_target'].split('.')[0]) == r['sdg_goal'], 'SDG goal/target conflict')
        if r['mapping_status'] == 'reviewed' or r['review_status'] == 'approved' or r['record_status'] in FORMAL:
            require(reviewed(r) and r['assessment_method'] in {'human_review', 'mixed'}, 'SDG requires human review')
    if name == 'CommunityPolicyAlignment':
        if r['relationship_id']:
            m = idx['VillageCommunityMapping'][r['relationship_id']]
            p = idx['VillageChiefPolicy'][r['policy_id']]
            require(m['community_id'] == r['community_id'] and m['village_id'] == idx['VillageChiefTerm'][p['term_id']]['village_id'], 'Alignment relationship conflict')
        if r['feasibility_status'].startswith('reviewed_'):
            require(reviewed(r), 'Feasibility requires human review')
    if name == 'CommunityServiceGap':
        require(r['measurement_value'] is None or r['measurement_unit'] is not None, 'Measurement unit missing')
        for field in ('need_source_id', 'service_source_id'):
            require(r[field] is None or r[field] in sources, 'Gap source FK unresolved')
        if r['policy_id']:
            p = idx['VillageChiefPolicy'][r['policy_id']]
            require(idx['VillageChiefTerm'][p['term_id']]['village_id'] == r['village_id'], 'Gap/policy village conflict')
        if r['gap_type'] == 'confirmed_service_gap':
            require(reviewed(r) and r['need_source_id'] and r['service_source_id'] and r['need_evidence_zh'] and r['service_evidence_zh'], 'Confirmed gap requires demand/supply evidence and review')
            for field in ('need_source_id', 'service_source_id'):
                source_ready(sources[r[field]], root)
            require(sources[r['need_source_id']]['source_kind'] == 'service_demand' and sources[r['service_source_id']]['source_kind'] in {'service_supply', 'community_evidence'}, 'Gap evidence kinds invalid')
    if name == 'PolicyImplementation':
        require(r['observation_date'] <= date.today().isoformat(), 'Future observation')
        for field in ('actual_start', 'actual_end'):
            require(r[field] is None or r[field] <= r['observation_date'], 'Actual date after observation')
        if r['reported_status'] in {'planned', 'government_approved'} or r['evidence_type'] in {'official_plan', 'approval'}:
            require(r['actual_end'] is None and r['actual_participant_count'] is None, 'Approval is not actual outcome')
        if r['reported_status'] == 'completed':
            require(reviewed(r) and r['actual_end'] and r['result_summary_zh'] and r['source_id'] and r['evidence_type'] in {'completion_report', 'independent_evaluation'}, 'Completion needs reviewed outcome evidence')
            source_ready(sources[r['source_id']], root)
            require(sources[r['source_id']]['source_kind'] == 'completion_report', 'Completion source cannot be relabeled approval')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--require-count', action='append', default=[], metavar='DATASET=N')
    args = parser.parse_args()
    try:
        counts = dict((k, int(v)) for k, v in (x.split('=', 1) for x in args.require_count))
        require(all(v >= 0 for v in counts.values()), 'Invalid expected count')
        print(json.dumps(validate(args.root, counts), ensure_ascii=False, indent=2))
        return 0
    except (ValueError, KeyError, OSError, TypeError) as error:
        print(f'FAILED: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
