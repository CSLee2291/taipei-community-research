"""僅在TemporaryDirectory產生測試資料，不寫入發布資料集或研究統計。"""
import csv
import hashlib
import importlib.util
import json
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('v', ROOT / 'research/scripts/validate-election2026.py')
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)


class ContractTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for path in ('data/schema', 'research/sources', 'research/todos'):
            shutil.copytree(ROOT / path, self.root / path)
        self.names = self.read('data/schema/election2026-catalog.json')['datasets']
        self.rows = {n: [] for n in self.names}
        self.sources = self.read('research/sources/election2026-sources.json')
        p = self.root / 'test-only.txt'
        p.write_text('TEST ONLY - NOT GOVERNMENT EVIDENCE', encoding='utf-8')
        for s in self.sources:
            s.update(access_status='verified_snapshot', document_date='2026-01-01', document_date_status='verified',
                     license='TEST ONLY', snapshot_path='test-only.txt', sha256=hashlib.sha256(p.read_bytes()).hexdigest(), page_count=2)
        self.sources[2]['media_type'] = 'pdf'
        self.write('research/sources/election2026-sources.json', self.sources)

    def read(self, p):
        return json.loads((self.root / p).read_text(encoding='utf-8'))

    def write(self, p, data):
        path = self.root / p
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, ensure_ascii=False) + '\n', encoding='utf-8')

    def row(self, name, **fields):
        r = {f: None for f in self.read(f'data/schema/{name}.schema.json')['x-csv-columns']}
        r.update(source_id='SRC-E26-001', source_locator='TEST ONLY row', record_status='draft',
                 data_quality_flag='incomplete', is_example=False, review_status='pending', todo_id='TODO-E26-001',
                 schema_version='2.0.0', created_at='2026-01-01T00:00:00Z', updated_at='2026-01-01T00:00:00Z')
        r.update(fields)
        self.rows[name].append(r)
        return r

    def approve(self, r):
        # Branch coverage only: these mocked approvals never leave the temporary directory.
        r.update(record_status='verified', data_quality_flag='none', review_status='approved', reviewer_role='TEST ONLY mock reviewer', reviewed_on='2026-01-01')
        return r

    def populated(self):
        self.approve(self.row('VillageProfile', village_id='VIL-000001', village_name_zh='測試非真實里', district_code='63000070'))
        self.approve(self.row('VillageElection2026', election_id='VEL-000001', village_id='VIL-000001', election_date='2026-11-28', elected_name_zh='測試非真人', result_status='official_declared', source_id='SRC-E26-002'))
        self.approve(self.row('VillageChiefTerm', term_id='TERM-000001', village_id='VIL-000001', election_id='VEL-000001', chief_name_zh='測試非真人'))
        self.approve(self.row('PolicyCategory', category_id='PCAT-000001', category_code='test_only', label_zh='測試分類', definition_zh='測試定義'))
        self.approve(self.row('VillageChiefPolicy', policy_id='POL-000001', term_id='TERM-000001', policy_sequence=1, statement_verbatim_zh='測試非真實政見', category_id='PCAT-000001', commitment_type='campaign_promise', source_id='SRC-E26-003', source_page=1))
        self.approve(self.row('VillageCommunityMapping', mapping_id='VCM-000001', village_id='VIL-000001', community_id='COM-0001', relationship_type='documented_service_area', evidence_basis='charter'))
        self.approve(self.row('PolicySDGsMapping', mapping_id='PSD-000001', policy_id='POL-000001', sdg_goal=3, sdg_target='3.4', alignment_type='potential_direct', rationale_zh='測試理由', assessment_method='human_review', mapping_status='reviewed'))
        self.approve(self.row('CommunityPolicyAlignment', alignment_id='CPA-000001', community_id='COM-0001', policy_id='POL-000001', relationship_id='VCM-000001', alignment_type='potential_collaboration', rationale_zh='測試理由', feasibility_status='reviewed_feasible'))
        self.row('CommunityServiceGap', gap_id='GAP-000001', village_id='VIL-000001', period_start='2025-01-01', period_end='2025-12-31', gap_type='evidence_gap', gap_summary_zh='測試缺口')
        self.row('PolicyImplementation', implementation_id='IMP-000001', policy_id='POL-000001', observation_date='2026-01-01', reported_status='government_approved', evidence_type='approval')
        self.write('data/json/CommunityProfile.json', {'records': [{'community_id': 'COM-0001', 'is_example': False, 'record_status': 'verified', 'data_quality_flag': 'none'}]})

    def flush(self):
        for n, rows in self.rows.items():
            fields = self.read(f'data/schema/{n}.schema.json')['x-csv-columns']
            self.write(f'data/json/{n}.json', {'dataset': n, 'schema_version': '2.0.0', 'data_version': 'TEST ONLY', 'generated_on': '2026-12-21', 'research_status': 'research_in_progress' if rows else 'scaffold_only', 'record_count': len(rows), 'records': rows})
            p = self.root / f'data/csv/{n}.csv'
            p.parent.mkdir(parents=True, exist_ok=True)
            with p.open('w', encoding='utf-8', newline='') as handle:
                writer = csv.writer(handle, lineterminator='\n')
                writer.writerow(fields)
                writer.writerows([[v.csv_value(r[f]) for f in fields] for r in rows])

    def rejects(self, message):
        self.flush()
        with self.assertRaisesRegex(ValueError, message):
            v.validate(self.root)

    def test_empty_scaffold(self):
        self.flush()
        self.assertEqual(v.validate(self.root)['checked_foreign_keys'], 0)

    def test_populated_foreign_keys(self):
        self.populated()
        self.flush()
        self.assertGreater(v.validate(self.root)['checked_foreign_keys'], 10)

    def test_duplicate_primary_key(self):
        self.populated()
        self.rows['VillageProfile'].append(self.rows['VillageProfile'][0].copy())
        self.rejects('duplicate')

    def test_unresolved_fk(self):
        self.populated()
        self.rows['VillageChiefPolicy'][0]['term_id'] = 'TERM-999999'
        self.rejects('unresolved FK')

    def test_unknown_not_empty_string(self):
        self.populated()
        self.rows['VillageElection2026'][0]['votes_received'] = ''
        self.rejects('not of type')

    def test_synthetic_publication(self):
        self.populated()
        self.rows['VillageProfile'][0]['is_example'] = True
        self.rejects('Synthetic data')

    def test_synthetic_parent(self):
        self.populated()
        self.write('data/json/CommunityProfile.json', {'records': [{'community_id': 'COM-0001', 'is_example': True}]})
        self.rejects('Synthetic parent')

    def test_sdg_requires_human(self):
        self.populated()
        self.rows['PolicySDGsMapping'][0]['assessment_method'] = 'ai_suggestion'
        self.rejects('SDG requires human')

    def test_sdg_goal_target(self):
        self.populated()
        self.rows['PolicySDGsMapping'][0]['sdg_target'] = '4.1'
        self.rejects('SDG goal/target')

    def test_pdf_page_required(self):
        self.populated()
        self.rows['VillageChiefPolicy'][0]['source_page'] = None
        self.rejects('PDF page missing')

    def test_pdf_page_bounds(self):
        self.populated()
        self.rows['VillageChiefPolicy'][0]['source_page'] = 3
        self.rejects('PDF page exceeds')

    def test_index_is_not_evidence(self):
        self.populated()
        self.sources[1]['access_status'] = 'index_only'
        self.write('research/sources/election2026-sources.json', self.sources)
        self.rejects('Index/metadata')

    def test_snapshot_hash(self):
        (self.root / 'test-only.txt').write_text('modified', encoding='utf-8')
        self.rejects('SHA256 mismatch')

    def test_snapshot_path_escape(self):
        self.sources[0]['snapshot_path'] = '../outside'
        self.write('research/sources/election2026-sources.json', self.sources)
        self.rejects('escapes repository')

    def test_wrong_official_kind(self):
        self.populated()
        self.rows['VillageElection2026'][0]['source_id'] = 'SRC-E26-001'
        self.rejects('Wrong official evidence')

    def test_approval_not_actual_participants(self):
        self.populated()
        self.rows['PolicyImplementation'][0]['actual_participant_count'] = 10
        self.rejects('Approval is not actual')

    def test_completed_needs_evidence(self):
        self.populated()
        self.rows['PolicyImplementation'][0]['reported_status'] = 'completed'
        self.rejects('Completion needs')

    def test_completion_source_not_relabelled(self):
        self.populated()
        self.approve(self.rows['PolicyImplementation'][0]).update(reported_status='completed', actual_end='2025-12-31', result_summary_zh='測試', evidence_type='completion_report')
        self.rejects('Completion source')

    def test_future_observation(self):
        self.populated()
        self.rows['PolicyImplementation'][0]['observation_date'] = '2099-01-01'
        self.rejects('Future observation')

    def test_confirmed_gap_not_absence(self):
        self.populated()
        self.rows['CommunityServiceGap'][0]['gap_type'] = 'confirmed_service_gap'
        self.rejects('Confirmed gap requires')

    def test_candidate_score_forbidden(self):
        self.populated()
        self.rows['VillageElection2026'][0]['candidate_score'] = 99
        self.rejects('Unevaluated properties')

    def test_name_inference_forbidden(self):
        self.populated()
        self.rows['VillageCommunityMapping'][0]['evidence_basis'] = 'similar_name'
        self.rejects('not one of')

    def test_term_name_conflict(self):
        self.populated()
        self.rows['VillageChiefTerm'][0]['chief_name_zh'] = '另一測試非真人'
        self.rejects('name conflict')

    def test_reversed_dates(self):
        self.populated()
        self.rows['CommunityServiceGap'][0]['period_end'] = '2024-01-01'
        self.rejects('Reversed date')

    def test_category_cycle(self):
        self.populated()
        self.rows['PolicyCategory'][0]['parent_category_id'] = 'PCAT-000001'
        self.rejects('hierarchy cycle')

    def test_missing_source_todo(self):
        self.row('VillageProfile', village_id='VIL-000001', village_name_zh='測試', district_code='63000070', source_id=None, todo_id=None)
        self.rejects('Missing source requires TODO')

    def test_csv_parity(self):
        self.populated()
        self.flush()
        p = self.root / 'data/csv/VillageProfile.csv'
        p.write_text(p.read_text().replace('測試非真實里', '不一致'), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'CSV/JSON value mismatch'):
            v.validate(self.root)

    def test_coverage_gate(self):
        self.flush()
        with self.assertRaisesRegex(ValueError, 'expected 36'):
            v.validate(self.root, {'VillageProfile': 36})

    def test_one_winner_per_village(self):
        self.populated()
        row = self.rows['VillageElection2026'][0].copy()
        row['election_id'] = 'VEL-000002'
        self.rows['VillageElection2026'].append(row)
        self.rejects('duplicate natural key')

    def test_formal_filter(self):
        self.assertFalse(v.eligible({'is_example': True, 'record_status': 'verified', 'review_status': 'approved'}))
        self.assertFalse(v.eligible({'is_example': False, 'record_status': 'verified', 'review_status': 'pending'}))


if __name__ == '__main__':
    unittest.main()
