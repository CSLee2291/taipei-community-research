#!/usr/bin/env python3
"""2026-12-22來源更新：離線轉錄、重製與驗證；不核准人審，不改歷史資料。"""
from __future__ import annotations
import argparse
import csv
import hashlib
from html.parser import HTMLParser
import importlib.util
import io
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, quote

ROOT = Path(__file__).resolve().parents[2]
BASE = '81cbb06c0e7526474e96330c94abff0727768140'
DATE = '2026-12-22'
PREFIX = 'research/sources/refresh-2026-12-22'
MANIFEST_SHA = 'c80020c54d030421e74ea37b1fa897b141109df2eef4d667217cb3e71f0a9e0d'
ARTIFACT = 'https://github.com/CSLee2291/taipei-community-research/actions/runs/51021127402/artifacts/17531322360'
LEGACY = ['CommunityProfile', 'CommunityActivities', 'CommunityAwards', 'CommunitySDGs', 'CommunityFunding', 'CommunityAIRanking']
OTHER = ['VillageChiefTerm', 'VillageChiefPolicy', 'PolicyCategory', 'VillageCommunityMapping', 'PolicySDGsMapping', 'CommunityPolicyAlignment', 'CommunityServiceGap', 'PolicyImplementation']

def require(ok, message):
    if not ok:
        raise ValueError(message)

def encode(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + '\n'

def read(relative):
    return json.loads((ROOT / relative).read_text(encoding='utf-8'))

def original(relative):
    return subprocess.check_output(['git', 'show', f'{BASE}:{relative}'], cwd=ROOT).decode('utf-8')

def original_json(relative):
    return json.loads(original(relative))

def digest(data):
    return hashlib.sha256(data).hexdigest()

def csv_text(rows, columns):
    out = io.StringIO(newline='')
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(columns)
    writer.writerows(['' if row[c] is None else str(row[c]).lower() if isinstance(row[c], bool) else row[c] for c in columns] for row in rows)
    return out.getvalue()

class Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts = []
    def handle_data(self, data):
        self.parts.append(data)


def extract(evidence):
    import fitz  # Only raw-PDF import needs PyMuPDF; offline checks do not.
    manifest_bytes = (evidence / 'source-refresh-manifest.json').read_bytes()
    require(digest(manifest_bytes) == MANIFEST_SHA, 'Unexpected source manifest; do not import changed evidence')
    manifest = json.loads(manifest_bytes)
    sources = {e['source_id']: e for e in manifest['sources']}
    for e in sources.values():
        if e['snapshot_file']:
            p = (evidence / e['snapshot_file']).resolve()
            require(p.is_relative_to(evidence.resolve()), 'Unsafe evidence path')
            require(digest(p.read_bytes()) == e['sha256'], 'Raw source SHA256 mismatch')
    html = Text(); html.feed((evidence / 'village-administration.html').read_text(encoding='utf-8-sig'))
    text = ' '.join(html.parts)
    match = re.search(r'(日祥里[\s\S]*?)等36個里', text)
    require(match is not None, '36-village paragraph missing')
    villages = re.findall(r'[\u4e00-\u9fff]{2}里', match.group(1))
    require(len(villages) == len(set(villages)) == 36, 'Invalid village roster')
    winners = []
    doc = fitz.open(evidence / 'election-winners-20261204.pdf')
    for page_number, page in enumerate(doc, 1):
        for line in page.get_text(sort=True).splitlines():
            if '臺北市萬華區' not in line:
                continue
            m = re.match(r'\s*臺北市萬華區(\S+里)\s+(\S+)\s+[男女]\s+\d{3}/\d{2}/\d{2}\s+.+?\s+([\d,]+)\s*$', line)
            require(m is not None, f'Unparseable Wanhua result on page {page_number}')
            winners.append({'village_name_zh': m[1], 'elected_name_zh': m[2], 'votes_received': int(m[3].replace(',', '')), 'source_page': page_number})
    require(len(winners) == 36 and {r['village_name_zh'] for r in winners} == set(villages), 'Election/village population mismatch')
    cover = fitz.open(evidence / 'election-announcement-20261204.pdf')[0].get_text()
    require('115年12月4日' in cover and '11531502241' in cover, 'Announcement version mismatch')
    roster = []
    for page_number, page in enumerate(fitz.open(evidence / 'district-roster-20260714.pdf'), 1):
        tables = page.find_tables().tables
        require(len(tables) == 1, 'Expected one roster table per page')
        rows = tables[0].extract()
        for i, row in enumerate(rows):
            if not row[0] or not row[0].isdigit():
                continue
            term = re.search(r'第(\d+)屆', rows[i + 1][3] or '')
            require(term is not None, 'Association term cell missing')
            roster.append({'roster_number': int(row[0]), 'source_village_name_zh': row[1],
                           'association_name_zh': row[2], 'term_number': int(term[1]),
                           'address_zh': row[4].replace('\n', ''), 'source_page': page_number})
    require([r['roster_number'] for r in roster] == list(range(1, 33)), 'Expected 32 July roster entries')
    city = (evidence / 'city-association-resource.csv').read_bytes()
    historical = (ROOT / 'data/external/taipei-city/2026-03-31/community-development-associations.csv').read_bytes()
    require(city == historical, 'Citywide source changed; manual reconciliation required')
    rows = list(csv.DictReader(io.StringIO(city.decode('utf-8-sig'))))
    require(len(rows) == 371 and sum(r['行政區代碼'] == '63000070' for r in rows) == 31, 'City source counts changed')
    bulletins = []
    for source_id, e in sorted(sources.items()):
        if not source_id.startswith('bulletin-') or e['requested_media_type'] != 'pdf':
            continue
        require(e['snapshot_file'], 'Bulletin missing')
        filename = unquote(e['url']).split('/')[-1]
        village = filename.removeprefix('萬華區').removesuffix('里長.pdf')
        require(village in villages, 'Bulletin village mismatch')
        pdf = fitz.open(evidence / e['snapshot_file'])
        bulletins.append({'source_key': source_id, 'village_name_zh': village, 'page_count': len(pdf),
                          'content_review_status': 'pending', 'policy_transcription_status': 'not_started'})
    require(len(bulletins) == 36 and len({b['village_name_zh'] for b in bulletins}) == 36, 'Bulletin coverage mismatch')
    projection = {'schema_version': '1.0.0', 'checked_at': manifest['checked_at'],
                  'raw_artifact_url': ARTIFACT, 'raw_manifest_sha256': MANIFEST_SHA,
                  'review_status': 'pending', 'method_zh': '公告第8、9頁及名冊第1–3頁已由代理檢視渲染頁並用PyMuPDF文字／表格抽取；不等同第二位人員覆核。公報只核對檔案、里別與頁數，未轉錄政見。',
                  'village_names': villages, 'election_winners': winners, 'association_roster': roster,
                  'bulletins': bulletins, 'city_resource_identical_to_history': True,
                  'city_source_record_count': len(rows), 'city_wanhua_record_count': 31}
    return manifest, projection


def publication(name, rows):
    contract = read(f'data/schema/{name}.schema.json')
    fields = contract['x-csv-columns']
    rows = [{key: row[key] for key in fields} for row in rows]
    envelope = {'dataset': name, 'schema_version': '2.0.0', 'data_version': '2.0.0-refresh-20261222-draft',
                'generated_on': DATE, 'research_status': 'research_in_progress', 'record_count': len(rows), 'records': rows}
    return {f'data/json/{name}.json': encode(envelope), f'data/csv/{name}.csv': csv_text(rows, fields)}


def build(manifest, projection):
    entries = {s['source_id']: s for s in manifest['sources']}
    require(len(entries) == 48 and sum(bool(e['snapshot_file']) for e in entries.values()) == 47, 'Unexpected source attempt counts')
    require(projection['raw_manifest_sha256'] == MANIFEST_SHA and projection['review_status'] == 'pending', 'Invalid projection provenance')
    stamp = projection['checked_at']
    common = dict(source_page=None, source_locator=None, record_status='draft', data_quality_flag='incomplete',
                  is_example=False, review_status='pending', reviewer_role=None, reviewed_on=None,
                  schema_version='2.0.0', created_at=stamp, updated_at=stamp, notes=None)
    village_ids = {name: f'VIL-{i:06d}' for i, name in enumerate(projection['village_names'], 1)}
    require(len(village_ids) == 36, 'Village IDs are not unique')
    villages = [dict(common, village_id=vid, official_code=None, village_name_zh=name, district_code='63000070',
                     valid_from=None, valid_to=None, source_id='SRC-E26-004', source_locator='行政區域：列舉36個里段落',
                     todo_id='TODO-E26-001', notes='官方頁面資料更新2021-05-11；本次存取2026-12-22，行政代碼與有效期仍待核對。') for name, vid in village_ids.items()]
    winners = [dict(common, election_id=f'VEL-{int(village_ids[r["village_name_zh"]].split("-")[1]):06d}',
                    village_id=village_ids[r['village_name_zh']], election_date='2026-11-28', elected_name_zh=r['elected_name_zh'],
                    candidate_number=None, votes_received=r['votes_received'], result_status='official_declared',
                    announced_on='2026-12-04', source_id='SRC-E26-005', source_page=r['source_page'],
                    source_locator='臺北市萬華區' + r['village_name_zh'], todo_id='TODO-E26-018',
                    notes='官方當選公告之轉錄草稿，尚待人工覆核；不表示已就任，未推定任期，不保存生日、性別或政黨。') for r in projection['election_winners']]
    winners.sort(key=lambda r: r['village_id'])
    output = {f'{PREFIX}/source-manifest.json': encode(manifest), f'{PREFIX}/minimal-extract.json': encode(projection)}
    output.update(publication('VillageProfile', villages)); output.update(publication('VillageElection2026', winners))
    output['research/mappings/village-id-map.csv'] = csv_text([{'village_id': vid, 'village_name_zh': name} for name, vid in village_ids.items()], ['village_id', 'village_name_zh'])
    profiles = original_json('data/json/CommunityProfile.json')['records']
    by_short = {r['association_name_zh'].removeprefix('臺北市萬華區'): r for r in profiles}
    old_roster = list(csv.DictReader(io.StringIO(original('research/sources/wanhua-district-office-roster-2026-02-12.csv'))))
    old_by_name = {r['association_name_zh']: r for r in old_roster}
    current, changes = [], []
    for r in projection['association_roster']:
        require(r['association_name_zh'] in by_short, 'Unmatched association identity; never use fuzzy matching')
        p = by_short[r['association_name_zh']]
        current.append(dict(r, community_id=p['community_id'], source_id='SRC-E26-007', source_document_date='2026-07-14', source_accessed_on=DATE,
                            record_status='draft', review_status='pending', organization_status=None, notes='來源所列里別不推定實際服務區；僅為新版名冊快照。'))
        old = old_by_name[r['association_name_zh']]
        for field in ['term_number', 'address_zh']:
            before = int(old[field]) if field == 'term_number' else old[field]
            if before != r[field]:
                changes.append({'community_id': p['community_id'], 'field': field, 'historical_value': before, 'source_20260714_value': r[field]})
    listed = {r['community_id'] for r in current}
    absent = [{'community_id': p['community_id'], 'association_name_zh': p['association_name_zh'], 'latest_roster_status': 'not_listed',
               'organization_status': None, 'note_zh': '本次名冊未列入；沒有解散、停辦或無服務的證據。'} for p in profiles if p['community_id'] not in listed]
    require(len(current) == len(listed) == 32 and [r['community_id'] for r in absent] == ['COM-0027'], 'Roster reconciliation requires review')
    roster = {'dataset': 'CommunityRosterSnapshot20260714', 'schema_version': '1.0.0', 'research_status': 'research_in_progress', 'record_count': 32,
              'source_id': 'SRC-E26-007', 'review_status': 'pending', 'records': current}
    output[f'research/updates/{DATE}/community-roster-snapshot.json'] = encode(roster)
    output[f'{PREFIX}/association-roster.csv'] = csv_text(current, list(current[0]))
    summary = {'checked_at': stamp, 'historical_profiles': 33, 'latest_source_roster_rows': 32, 'record_review_status': 'pending',
               'changed_fields': changes, 'not_listed': absent, 'city_resource_unchanged': True, 'citywide_rows': 371, 'city_wanhua_rows': 31,
               'draft_villages': 36, 'draft_election_winners': 36, 'downloaded_bulletins': 36, 'formal_election_records': 0,
               'historical_approved_programs': 50, 'approved_programs_current_completeness': None, 'completed_activity_count': None,
               'blocked_sources': [e for e in manifest['sources'] if e['error']], 'raw_artifact_url': ARTIFACT}
    output[f'research/updates/{DATE}/freshness-summary.json'] = encode(summary)
    registry = original_json('research/sources/election2026-sources.json')
    configs = [
        ('village-administration', '行政區域：萬華區36里（本次查核）', '臺北市萬華區公所', 'administrative_profile', '2021-05-11', None, 'TODO-E26-001'),
        ('election-winners-20261204', '臺北市第15屆里長選舉當選人名單', '臺北市選舉委員會', 'election_results', '2026-12-04', 16, 'TODO-E26-018'),
        ('election-announcement-20261204', '公告臺北市第15屆里長選舉當選人名單：北市選一字第11531502241號', '臺北市選舉委員會', 'election_results', '2026-12-04', 1, 'TODO-E26-018'),
        ('district-roster-20260714', '萬華區社區發展協會組織區域一覽表（1150714）', '臺北市萬華區公所', 'community_evidence', '2026-07-14', 3, 'TODO-E26-017'),
        ('city-association-resource', '臺北市社區發展服務_社區發展協會（本次重新取得）', '臺北市政府社會局', 'community_evidence', '2026-03-31', None, 'TODO-E26-017')]
    for b in projection['bulletins']:
        configs.append((b['source_key'], '115年萬華區' + b['village_name_zh'] + '里長選舉公報', '中央選舉委員會／臺北市選舉委員會', 'official_bulletin', None, b['page_count'], 'TODO-E26-019'))
    for i, (key, title, publisher, kind, dated, pages, todo) in enumerate(configs, 4):
        e = entries[key]
        registry.append(dict(source_id=f'SRC-E26-{i:03d}', title_zh=title, publisher_zh=publisher, source_kind=kind,
                             url=quote(e['url'], safe=':/?&=%#+'), document_date=dated, document_date_status='verified' if dated else 'pending',
                             accessed_on=DATE, media_type=e['requested_media_type'], access_status='downloaded_pending_review', page_count=pages,
                             license=None, snapshot_path=None, sha256=e['sha256'], todo_id=todo,
                             notes=f'來源原件已取得並計算SHA256，尚待人審與授權／長期封存；原件在{ARTIFACT}，檔名{e["snapshot_file"]}。不把下載成功當正式驗證。名冊日期取索引及版本檔名；選果附件日期依公告封面。'))
    output['research/sources/election2026-sources.json'] = encode(registry)
    schema = original_json('data/schema/Election2026Sources.schema.json')
    schema['items']['properties']['access_status']['enum'].append('downloaded_pending_review')
    output['data/schema/Election2026Sources.schema.json'] = encode(schema)
    todos = original_json('research/todos/election2026-todos.json')
    extra = [
        ('017', 'E02', 'open', '覆核2026-07-14新版32筆協會名冊及與歷史33筆之差異', 'COM-0027本次未列入，營運狀態未知；其餘地址／屆次變更待人工覆核。', entries['district-roster-20260714']['url'], '社區研究員', '保留歷史版本、穩定COM ID；沒有來源不標記解散。'),
        ('018', 'E04', 'open', '雙人覆核36里當選人姓名、票數、公告日期及頁碼', '已按官方附件第8–9頁建立36筆draft；尚未人工核准，任期及候選號碼未知。', entries['election-winners-page']['url'], '選舉資料覆核員', '逐里核對正式公告、簽記角色與日期；不得將當選視為已就任。'),
        ('019', 'E03', 'open', '保存已下載36份公報及其他來源的長期合規審查副本', '本輪原件artifact保存至2027-01-05；需確認授權、隱私最小化、長期原件及逐頁轉錄。', ARTIFACT, '來源保管及隱私審核員', '來源SHA256可重驗且長期可取得；公報只在覆核後轉錄政見。'),
        ('020', 'E01', 'blocked', '重新取得2026核定表或其官方替代網址並查核更新完整性', '既有S115-P56來源本次HTTP404；50筆歷史核定方案保留，不能保證截至今日已完整。', entries['approval-s115-p56']['url'], '社區研究員', '保存可取得的官方原件／更正版、逐項差異及資料截止日；不把核定改為完成。')]
    for num, sprint, status, evidence, blocker, url, owner, acceptance in extra:
        todos.append(dict(todo_id='TODO-E26-' + num, sprint=sprint, status=status, required_evidence_zh=evidence,
                          blocker_zh=blocker, source_url=url, owner_role=owner, acceptance_zh=acceptance, created_on=DATE))
    output['research/todos/election2026-todos.json'] = encode(todos)
    return output, summary


def validate_preservation():
    protected = ['AGENTS.md', 'data/external', 'data/processed', 'dashboard', 'website', 'report/wanhua',
                 'research/sources/wanhua-community-activity-sources.json', 'research/sources/wanhua-community-activity-approvals-2023-2026.csv',
                 'research/sources/wanhua-district-office-roster-2026-02-12.csv', 'research/sources/wanhua-association-online-source-audit.csv']
    for name in LEGACY:
        protected += [f'data/{folder}/{name}{suffix}' for folder, suffix in [('csv', '.csv'), ('json', '.json'), ('schema', '.schema.json')]]
    for name in OTHER:
        protected += [f'data/{folder}/{name}.{folder}' for folder in ['csv', 'json']]
    protected += subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', BASE, '.github/workflows'], cwd=ROOT, text=True).splitlines()
    changed = subprocess.check_output(['git', 'diff', '--name-only', BASE, '--', *protected], cwd=ROOT, text=True).splitlines()
    require(not changed, 'Protected historical data/workflows changed: ' + ', '.join(changed))
    for name in OTHER:
        p = read(f'data/json/{name}.json')
        require(p['research_status'] == 'scaffold_only' and p['records'] == [], 'Future research populated')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--import-evidence', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.import_evidence:
        require(not args.check, 'Import and check are separate operations')
        manifest, projection = extract(args.import_evidence.resolve())
    else:
        manifest, projection = read(f'{PREFIX}/source-manifest.json'), read(f'{PREFIX}/minimal-extract.json')
    output, summary = build(manifest, projection)
    for relative, text in output.items():
        p = ROOT / relative
        if args.check:
            require(p.read_text(encoding='utf-8') == text, f'Generated output not reproducible: {relative}')
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding='utf-8')
    validate_preservation()
    spec = importlib.util.spec_from_file_location('election_validator', ROOT / 'research/scripts/validate-election2026.py')
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    result = module.validate(ROOT, {'VillageProfile': 36, 'VillageElection2026': 36})
    require(sum(result['formal_records'].values()) == 0, 'Unreviewed source refresh entered formal statistics')
    require(result['checked_foreign_keys'] == 36, 'Expected 36 village-election foreign keys')
    for name in ['VillageProfile', 'VillageElection2026']:
        require(all(r['record_status'] == 'draft' and r['review_status'] == 'pending' and r['reviewer_role'] is None and r['reviewed_on'] is None for r in read(f'data/json/{name}.json')['records']), 'Unsupported human approval')
    print(encode({'status': 'passed', 'mode': 'check' if args.check else 'generated', 'output_files': len(output),
                  'draft_villages': 36, 'draft_winners': 36, 'latest_roster_rows': 32, 'downloaded_bulletins': 36,
                  'formal_election_records': 0, 'checked_foreign_keys': result['checked_foreign_keys'],
                  'historical_data_preserved': True, 'approved_programs_current_completeness': None,
                  'roster_changed_fields': len(summary['changed_fields'])}))

if __name__ == '__main__':
    main()
