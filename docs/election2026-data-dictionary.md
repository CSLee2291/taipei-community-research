# V2前瞻層資料字典

版本2.0.0；E01僅結構，十表零筆。空表不是零服務、零政見或研究完成。

所有欄位鍵均存在；未知JSON為null、CSV為空白，不使用0、false或虛構文字代替。日期ISO 8601；頁碼一基底。ID配置後不變，官方代碼另存。
來源URL、文件日期、存取日、授權與快照校驗以source_id關聯來源登錄；每列另存頁碼及定位。來源登錄的index_only不是已核對證據。

正式統計要求is_example=false、品質非synthetic_example、record_status=verified/derived、review_status=approved，另依期間及證據用途篩選。資料交換層不等於正式統計母體。

## 共通欄位

| 欄位 | JSON Schema |
| --- | --- |
| `source_id` | `{"type": ["string", "null"], "minLength": 1}` |
| `source_page` | `{"type": ["integer", "null"], "minimum": 1}` |
| `source_locator` | `{"type": ["string", "null"], "minLength": 1}` |
| `record_status` | `{"enum": ["draft", "verified", "derived", "archived"]}` |
| `data_quality_flag` | `{"enum": ["none", "incomplete", "low_evidence", "synthetic_example"]}` |
| `is_example` | `{"type": "boolean"}` |
| `review_status` | `{"enum": ["pending", "approved", "rejected"]}` |
| `reviewer_role` | `{"type": ["string", "null"], "minLength": 1}` |
| `reviewed_on` | `{"type": ["string", "null"], "format": "date"}` |
| `todo_id` | `{"type": ["string", "null"], "minLength": 1}` |
| `schema_version` | `{"const": "2.0.0"}` |
| `created_at` | `{"type": "string", "format": "date-time"}` |
| `updated_at` | `{"type": "string", "format": "date-time"}` |
| `notes` | `{"type": ["string", "null"], "minLength": 1}` |

## VillageProfile

主鍵：`village_id`；另含全部共通欄位。

| 欄位 | JSON Schema |
| --- | --- |
| `village_id` | `{"type": "string", "pattern": "^VIL-[0-9]{6}$"}` |
| `official_code` | `{"type": ["string", "null"], "minLength": 1}` |
| `village_name_zh` | `{"type": "string", "minLength": 1}` |
| `district_code` | `{"const": "63000070"}` |
| `valid_from` | `{"type": ["string", "null"], "format": "date"}` |
| `valid_to` | `{"type": ["string", "null"], "format": "date"}` |

外鍵：無。

## VillageElection2026

主鍵：`election_id`；另含全部共通欄位。

| 欄位 | JSON Schema |
| --- | --- |
| `election_id` | `{"type": "string", "pattern": "^VEL-[0-9]{6}$"}` |
| `village_id` | `{"type": "string", "pattern": "^VIL-[0-9]{6}$"}` |
| `election_date` | `{"const": "2026-11-28"}` |
| `elected_name_zh` | `{"type": ["string", "null"], "minLength": 1}` |
| `candidate_number` | `{"type": ["integer", "null"], "minimum": 1}` |
| `votes_received` | `{"type": ["integer", "null"], "minimum": 0}` |
| `result_status` | `{"enum": ["provisional", "official_declared", null]}` |
| `announced_on` | `{"type": ["string", "null"], "format": "date"}` |

外鍵：`village_id` → `VillageProfile.village_id`。

## VillageChiefTerm

主鍵：`term_id`；另含全部共通欄位。

| 欄位 | JSON Schema |
| --- | --- |
| `term_id` | `{"type": "string", "pattern": "^TERM-[0-9]{6}$"}` |
| `village_id` | `{"type": "string", "pattern": "^VIL-[0-9]{6}$"}` |
| `election_id` | `{"type": ["string", "null"], "pattern": "^VEL-[0-9]{6}$"}` |
| `chief_name_zh` | `{"type": ["string", "null"], "minLength": 1}` |
| `term_start` | `{"type": ["string", "null"], "format": "date"}` |
| `term_end` | `{"type": ["string", "null"], "format": "date"}` |
| `term_status` | `{"enum": ["elected_not_in_office", "in_office", "ended", "acting", null]}` |

外鍵：`village_id` → `VillageProfile.village_id`; `election_id` → `VillageElection2026.election_id`（可空）。

## VillageChiefPolicy

主鍵：`policy_id`；另含全部共通欄位。

| 欄位 | JSON Schema |
| --- | --- |
| `policy_id` | `{"type": "string", "pattern": "^POL-[0-9]{6}$"}` |
| `term_id` | `{"type": "string", "pattern": "^TERM-[0-9]{6}$"}` |
| `policy_sequence` | `{"type": "integer", "minimum": 1}` |
| `statement_verbatim_zh` | `{"type": "string", "minLength": 1}` |
| `summary_zh` | `{"type": ["string", "null"], "minLength": 1}` |
| `category_id` | `{"type": ["string", "null"], "pattern": "^PCAT-[0-9]{6}$"}` |
| `commitment_type` | `{"const": "campaign_promise"}` |
| `target_start` | `{"type": ["string", "null"], "format": "date"}` |
| `target_end` | `{"type": ["string", "null"], "format": "date"}` |

外鍵：`term_id` → `VillageChiefTerm.term_id`; `category_id` → `PolicyCategory.category_id`（可空）。

## PolicyCategory

主鍵：`category_id`；另含全部共通欄位。

| 欄位 | JSON Schema |
| --- | --- |
| `category_id` | `{"type": "string", "pattern": "^PCAT-[0-9]{6}$"}` |
| `category_code` | `{"type": "string", "pattern": "^[a-z][a-z0-9_]*$"}` |
| `label_zh` | `{"type": "string", "minLength": 1}` |
| `definition_zh` | `{"type": "string", "minLength": 1}` |
| `parent_category_id` | `{"type": ["string", "null"], "pattern": "^PCAT-[0-9]{6}$"}` |

外鍵：`parent_category_id` → `PolicyCategory.category_id`（可空）。

## VillageCommunityMapping

主鍵：`mapping_id`；另含全部共通欄位。

| 欄位 | JSON Schema |
| --- | --- |
| `mapping_id` | `{"type": "string", "pattern": "^VCM-[0-9]{6}$"}` |
| `village_id` | `{"type": "string", "pattern": "^VIL-[0-9]{6}$"}` |
| `community_id` | `{"type": "string", "pattern": "^COM-[0-9]{4}$"}` |
| `relationship_type` | `{"enum": ["registered_area", "address_location", "documented_service_area", "documented_collaboration"]}` |
| `evidence_basis` | `{"enum": ["official_roster", "charter", "official_activity_record", "agreement", "reviewed_geometry"]}` |
| `valid_from` | `{"type": ["string", "null"], "format": "date"}` |
| `valid_to` | `{"type": ["string", "null"], "format": "date"}` |

外鍵：`village_id` → `VillageProfile.village_id`; `community_id` → `CommunityProfile.community_id`。

## PolicySDGsMapping

主鍵：`mapping_id`；另含全部共通欄位。

| 欄位 | JSON Schema |
| --- | --- |
| `mapping_id` | `{"type": "string", "pattern": "^PSD-[0-9]{6}$"}` |
| `policy_id` | `{"type": "string", "pattern": "^POL-[0-9]{6}$"}` |
| `sdg_goal` | `{"type": "integer", "minimum": 1, "maximum": 17}` |
| `sdg_target` | `{"type": ["string", "null"], "pattern": "^(?:[1-9]|1[0-7])\\.(?:[1-9][0-9]*|[a-z])$"}` |
| `alignment_type` | `{"enum": ["potential_direct", "potential_indirect", "enabling"]}` |
| `rationale_zh` | `{"type": "string", "minLength": 1}` |
| `indicator_zh` | `{"type": ["string", "null"], "minLength": 1}` |
| `assessment_method` | `{"enum": ["rule_based", "human_review", "ai_suggestion", "mixed"]}` |
| `mapping_status` | `{"enum": ["candidate", "reviewed"]}` |

外鍵：`policy_id` → `VillageChiefPolicy.policy_id`。

## CommunityPolicyAlignment

主鍵：`alignment_id`；另含全部共通欄位。

| 欄位 | JSON Schema |
| --- | --- |
| `alignment_id` | `{"type": "string", "pattern": "^CPA-[0-9]{6}$"}` |
| `community_id` | `{"type": "string", "pattern": "^COM-[0-9]{4}$"}` |
| `policy_id` | `{"type": "string", "pattern": "^POL-[0-9]{6}$"}` |
| `relationship_id` | `{"type": ["string", "null"], "pattern": "^VCM-[0-9]{6}$"}` |
| `alignment_type` | `{"enum": ["potential_collaboration", "existing_evidence", "not_assessed"]}` |
| `rationale_zh` | `{"type": "string", "minLength": 1}` |
| `feasibility_status` | `{"enum": ["not_assessed", "requires_evidence", "reviewed_feasible", "reviewed_infeasible"]}` |
| `constraints_zh` | `{"type": ["string", "null"], "minLength": 1}` |

外鍵：`community_id` → `CommunityProfile.community_id`; `policy_id` → `VillageChiefPolicy.policy_id`; `relationship_id` → `VillageCommunityMapping.mapping_id`（可空）。

## CommunityServiceGap

主鍵：`gap_id`；另含全部共通欄位。

| 欄位 | JSON Schema |
| --- | --- |
| `gap_id` | `{"type": "string", "pattern": "^GAP-[0-9]{6}$"}` |
| `village_id` | `{"type": "string", "pattern": "^VIL-[0-9]{6}$"}` |
| `category_id` | `{"type": ["string", "null"], "pattern": "^PCAT-[0-9]{6}$"}` |
| `community_id` | `{"type": ["string", "null"], "pattern": "^COM-[0-9]{4}$"}` |
| `policy_id` | `{"type": ["string", "null"], "pattern": "^POL-[0-9]{6}$"}` |
| `period_start` | `{"type": "string", "format": "date"}` |
| `period_end` | `{"type": "string", "format": "date"}` |
| `gap_type` | `{"enum": ["evidence_gap", "potential_gap", "confirmed_service_gap"]}` |
| `need_source_id` | `{"type": ["string", "null"], "minLength": 1}` |
| `service_source_id` | `{"type": ["string", "null"], "minLength": 1}` |
| `need_evidence_zh` | `{"type": ["string", "null"], "minLength": 1}` |
| `service_evidence_zh` | `{"type": ["string", "null"], "minLength": 1}` |
| `gap_summary_zh` | `{"type": "string", "minLength": 1}` |
| `measurement_value` | `{"type": ["number", "null"]}` |
| `measurement_unit` | `{"type": ["string", "null"], "minLength": 1}` |

外鍵：`village_id` → `VillageProfile.village_id`; `category_id` → `PolicyCategory.category_id`（可空）; `community_id` → `CommunityProfile.community_id`（可空）; `policy_id` → `VillageChiefPolicy.policy_id`（可空）。

## PolicyImplementation

主鍵：`implementation_id`；另含全部共通欄位。

| 欄位 | JSON Schema |
| --- | --- |
| `implementation_id` | `{"type": "string", "pattern": "^IMP-[0-9]{6}$"}` |
| `policy_id` | `{"type": "string", "pattern": "^POL-[0-9]{6}$"}` |
| `community_id` | `{"type": ["string", "null"], "pattern": "^COM-[0-9]{4}$"}` |
| `reported_status` | `{"enum": ["planned", "government_approved", "in_progress", "completed", null]}` |
| `observation_date` | `{"type": "string", "format": "date"}` |
| `actual_start` | `{"type": ["string", "null"], "format": "date"}` |
| `actual_end` | `{"type": ["string", "null"], "format": "date"}` |
| `actual_participant_count` | `{"type": ["integer", "null"], "minimum": 0}` |
| `result_summary_zh` | `{"type": ["string", "null"], "minLength": 1}` |
| `evidence_type` | `{"enum": ["official_plan", "approval", "implementation_report", "completion_report", "independent_evaluation", null]}` |

外鍵：`policy_id` → `VillageChiefPolicy.policy_id`; `community_id` → `CommunityProfile.community_id`（可空）。

## 證據語意

VillageChiefTerm任期不得由研究窗口推定。VillageChiefPolicy是公報承諾，不是成果。VillageCommunityMapping區分地址、登記區域、服務區與合作，不由相似名稱推定。PolicySDGsMapping僅潛在關聯，正式對應需人工審核。CommunityPolicyAlignment評估服務及合作，不評候選人。CommunityServiceGap區分證據缺口與確認服務不足，後者需需求、供給雙證據及人工審核。PolicyImplementation區分計畫、核定、進行與完成，完成須成果文件及實際日期。

來源與TODO欄位契約見`Election2026Sources.schema.json`與`Election2026Todos.schema.json`。JSON封套包含dataset、schema_version、data_version、generated_on、research_status、record_count、records；scaffold_only不得含資料列。
