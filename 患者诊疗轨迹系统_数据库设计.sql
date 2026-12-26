-- ============================================================================
-- 患者诊疗轨迹系统 · 数据库设计（PostgreSQL）
-- 5 个 schema · 25 张表 · 事件分类 + 标准化术语 + 证据链
-- 原始来源保真；语义统一；事实有据可查。
-- ============================================================================
CREATE SCHEMA IF NOT EXISTS meta;
CREATE SCHEMA IF NOT EXISTS raw;
CREATE SCHEMA IF NOT EXISTS ref;
CREATE SCHEMA IF NOT EXISTS stg;
CREATE SCHEMA IF NOT EXISTS core;

-- ---------------------------------------------------------------------------
-- 1. meta：数据集快照
-- ---------------------------------------------------------------------------
CREATE TABLE meta.dataset_version (
    dataset_version_id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    dataset_code       text NOT NULL,
    version_label      text NOT NULL,
    snapshot_at        timestamptz NOT NULL DEFAULT now(),
    manifest_sha256    char(64) NOT NULL,
    source_uri         text,
    description        text,
    UNIQUE (dataset_code, version_label, manifest_sha256)
);

-- ---------------------------------------------------------------------------
-- 2. raw：原始文书与结构化来源记录
-- ---------------------------------------------------------------------------
CREATE TABLE raw.source_doc (
    doc_id              uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    dataset_version_id  uuid NOT NULL REFERENCES meta.dataset_version(dataset_version_id),
    doc_kind            text NOT NULL CHECK (doc_kind IN ('note','structured_record')),
    source_table        text NOT NULL,
    source_pk           jsonb NOT NULL,
    source_patient_id   text,
    source_encounter_id text,
    facility_id         text,
    document_time       timestamp without time zone,
    content_text        text,
    content_json        jsonb,
    text_sha256         char(64),
    row_hash            char(64) NOT NULL,
    loaded_at           timestamptz NOT NULL DEFAULT now(),
    UNIQUE (dataset_version_id, source_table, row_hash)
);
CREATE INDEX ix_source_doc_version_table ON raw.source_doc(dataset_version_id, source_table);
CREATE INDEX ix_source_doc_patient ON raw.source_doc(dataset_version_id, source_patient_id);

-- ---------------------------------------------------------------------------
-- 3. ref：术语、概念、映射与类型字典
-- ---------------------------------------------------------------------------
CREATE TABLE ref.vocabulary (
    vocabulary_code        text PRIMARY KEY,
    name                   text NOT NULL,
    semantic_domain        text,
    latest_version         text,
    release_date           date,
    is_standard_vocabulary boolean NOT NULL DEFAULT false,
    license_note           text
);

CREATE TABLE ref.concept (
    concept_id        text PRIMARY KEY,
    vocabulary        text NOT NULL REFERENCES ref.vocabulary(vocabulary_code),
    vocab_version     text NOT NULL,
    concept_code      text NOT NULL,
    display_name      text NOT NULL,
    semantic_domain   text,
    concept_class     text,
    is_standard       boolean NOT NULL DEFAULT false,
    valid_from        date,
    valid_to          date,
    UNIQUE (vocabulary, vocab_version, concept_code)
);

CREATE TABLE ref.concept_map (
    map_id             uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    source_vocabulary  text NOT NULL,
    source_code        text NOT NULL,
    source_display     text,
    concept_id         text NOT NULL REFERENCES ref.concept(concept_id),
    mapping_method     text NOT NULL,
    confidence         numeric(5,4) CHECK (confidence IS NULL OR confidence BETWEEN 0 AND 1),
    map_version        text NOT NULL,
    created_at         timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX ix_concept_map_source ON ref.concept_map(source_vocabulary, source_code);

CREATE TABLE ref.concept_relationship (
    relationship_id   uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    from_concept_id   text NOT NULL REFERENCES ref.concept(concept_id),
    to_concept_id     text NOT NULL REFERENCES ref.concept(concept_id),
    relationship      text NOT NULL CHECK (relationship IN ('maps_to','exact_match','close_match','narrower_than','broader_than','related_to','replaced_by')),
    mapping_authority text NOT NULL CHECK (mapping_authority IN ('official','omop','umls','manual','llm_candidate')),
    confidence        numeric(5,4) CHECK (confidence IS NULL OR confidence BETWEEN 0 AND 1),
    map_version       text NOT NULL,
    review_status     text NOT NULL DEFAULT 'unreviewed' CHECK (review_status IN ('unreviewed','accepted','rejected','needs_review')),
    created_at        timestamptz NOT NULL DEFAULT now(),
    UNIQUE (from_concept_id, to_concept_id, relationship, mapping_authority, map_version)
);
CREATE INDEX ix_concept_relationship_from ON ref.concept_relationship(from_concept_id);
CREATE INDEX ix_concept_relationship_to ON ref.concept_relationship(to_concept_id);

CREATE TABLE ref.concept_ancestor (
    ancestor_concept_id   text NOT NULL REFERENCES ref.concept(concept_id),
    descendant_concept_id text NOT NULL REFERENCES ref.concept(concept_id),
    min_levels            integer,
    max_levels            integer,
    source_vocabulary     text,
    PRIMARY KEY (ancestor_concept_id, descendant_concept_id)
);
CREATE INDEX ix_concept_ancestor_desc ON ref.concept_ancestor(descendant_concept_id);

CREATE TABLE ref.concept_synonym (
    synonym_id    uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    concept_id    text NOT NULL REFERENCES ref.concept(concept_id),
    synonym       text NOT NULL,
    language      text DEFAULT 'en',
    source        text,
    is_preferred  boolean NOT NULL DEFAULT false,
    UNIQUE (concept_id, synonym, language)
);
CREATE INDEX ix_concept_synonym_text ON ref.concept_synonym USING gin(to_tsvector('simple', synonym));

CREATE TABLE ref.event_type (
    event_type_id  text PRIMARY KEY,
    event_family   text NOT NULL CHECK (event_family IN ('condition','symptom','medication','measurement','procedure')),
    code           text NOT NULL,
    display_name   text NOT NULL,
    is_active      boolean NOT NULL DEFAULT true,
    UNIQUE (code),
    UNIQUE (event_type_id, event_family)
);

CREATE TABLE ref.relation_type (
    relation_type_id text PRIMARY KEY,
    code             text NOT NULL UNIQUE,
    display_name     text NOT NULL,
    is_directional   boolean NOT NULL DEFAULT true
);

-- ---------------------------------------------------------------------------
-- 3.1 ref：两病种范围与配置（当前启用：HF 心力衰竭、T2DM 2型糖尿病）
-- ---------------------------------------------------------------------------
CREATE TABLE ref.disease (
    disease_id          text PRIMARY KEY,                 -- HF / T2DM
    name                text NOT NULL,
    description         text,
    definition_version  text NOT NULL,
    definition_rule     jsonb NOT NULL DEFAULT '{}'::jsonb,
    is_active           boolean NOT NULL DEFAULT true,
    created_at          timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE ref.disease_code (
    disease_id       text NOT NULL REFERENCES ref.disease(disease_id) ON DELETE CASCADE,
    vocabulary       text NOT NULL REFERENCES ref.vocabulary(vocabulary_code),
    code             text NOT NULL,
    code_title       text,
    diagnosis_scope  text NOT NULL DEFAULT 'principal' CHECK (diagnosis_scope IN ('principal','any')),
    is_inclusion     boolean NOT NULL DEFAULT true,
    PRIMARY KEY (disease_id, vocabulary, code)
);
CREATE INDEX ix_disease_code_code ON ref.disease_code(vocabulary, code);

CREATE TABLE ref.disease_metric (
    disease_id    text NOT NULL REFERENCES ref.disease(disease_id) ON DELETE CASCADE,
    concept_id    text NOT NULL REFERENCES ref.concept(concept_id),
    metric_role   text NOT NULL CHECK (metric_role IN ('diagnostic','monitoring','safety')),
    priority      smallint NOT NULL DEFAULT 100,
    display_name  text,
    is_core       boolean NOT NULL DEFAULT false,
    PRIMARY KEY (disease_id, concept_id, metric_role)
);

-- ---------------------------------------------------------------------------
-- 4. stg：抽取运行与候选
-- ---------------------------------------------------------------------------
CREATE TABLE stg.extraction_run (
    run_id             uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    dataset_version_id uuid NOT NULL REFERENCES meta.dataset_version(dataset_version_id),
    task_type          text NOT NULL,
    model_name         text,
    model_version      text,
    prompt_version     text NOT NULL,
    schema_version     text NOT NULL,
    run_config         jsonb NOT NULL DEFAULT '{}'::jsonb,
    started_at         timestamptz NOT NULL DEFAULT now(),
    finished_at        timestamptz,
    status             text NOT NULL DEFAULT 'running' CHECK (status IN ('running','completed','failed','superseded'))
);

CREATE TABLE stg.extraction_candidate (
    candidate_id       uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    run_id             uuid NOT NULL REFERENCES stg.extraction_run(run_id),
    source_doc_id      uuid NOT NULL REFERENCES raw.source_doc(doc_id),
    raw_response       text,
    candidate_json     jsonb NOT NULL,
    validation_status  text NOT NULL DEFAULT 'pending' CHECK (validation_status IN ('pending','passed','rejected','needs_review')),
    validation_errors  jsonb NOT NULL DEFAULT '[]'::jsonb,
    created_at         timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX ix_candidate_run ON stg.extraction_candidate(run_id);
CREATE INDEX ix_candidate_doc ON stg.extraction_candidate(source_doc_id);

-- ---------------------------------------------------------------------------
-- 5. core：患者、身份链接与就诊
-- ---------------------------------------------------------------------------
CREATE TABLE core.patient (
    patient_id    uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    display_code  text UNIQUE NOT NULL,
    is_synthetic  boolean NOT NULL DEFAULT true,
    sex           text,
    anchor_age    numeric,
    anchor_year   integer,
    created_at    timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE core.patient_link (
    link_id             uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    patient_id          uuid NOT NULL REFERENCES core.patient(patient_id),
    dataset_version_id  uuid NOT NULL REFERENCES meta.dataset_version(dataset_version_id),
    source_patient_id   text NOT NULL,
    facility_id         text,
    role                text NOT NULL CHECK (role IN ('anchor','external')),
    link_method         text NOT NULL,
    link_rule_version   text,
    is_synthetic        boolean NOT NULL DEFAULT true,
    UNIQUE (patient_id, dataset_version_id, source_patient_id)
);

CREATE TABLE core.encounter (
    encounter_id         uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    patient_id           uuid NOT NULL REFERENCES core.patient(patient_id),
    dataset_version_id   uuid NOT NULL REFERENCES meta.dataset_version(dataset_version_id),
    source_doc_id        uuid NOT NULL REFERENCES raw.source_doc(doc_id),
    source_encounter_id  text NOT NULL,
    facility_id          text,
    encounter_type       text,
    start_time           timestamp without time zone,
    end_time             timestamp without time zone,
    time_basis           text NOT NULL DEFAULT 'synthetic_aligned',
    UNIQUE (dataset_version_id, source_encounter_id)
);

CREATE TABLE core.patient_disease (
    patient_disease_id    uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    patient_id            uuid NOT NULL REFERENCES core.patient(patient_id),
    disease_id            text NOT NULL REFERENCES ref.disease(disease_id),
    index_encounter_id    uuid REFERENCES core.encounter(encounter_id),
    inclusion_rule        text NOT NULL,
    rule_version          text NOT NULL,
    joined_at             timestamptz NOT NULL DEFAULT now(),
    is_current            boolean NOT NULL DEFAULT true,
    UNIQUE (patient_id, disease_id, rule_version)
);
CREATE INDEX ix_patient_disease_disease ON core.patient_disease(disease_id);

-- ---------------------------------------------------------------------------
-- 6. core：事件主表
-- ---------------------------------------------------------------------------
CREATE TABLE core.clinical_event (
    event_id             uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    patient_id           uuid NOT NULL REFERENCES core.patient(patient_id),
    encounter_id         uuid REFERENCES core.encounter(encounter_id),
    event_type_id        text NOT NULL,
    event_family         text NOT NULL,
    concept_id           text REFERENCES ref.concept(concept_id),
    event_time           timestamp without time zone,
    end_time             timestamp without time zone,
    time_precision       text,
    assertion            text NOT NULL DEFAULT 'present' CHECK (assertion IN ('present','absent','possible','conditional','unknown')),
    temporality          text NOT NULL DEFAULT 'current' CHECK (temporality IN ('current','past','hypothetical','unknown')),
    subject              text NOT NULL DEFAULT 'patient' CHECK (subject IN ('patient','family','other','unknown')),
    review_status        text NOT NULL DEFAULT 'auto_validated' CHECK (review_status IN ('auto_validated','human_verified','needs_review')),
    is_current           boolean NOT NULL DEFAULT true,
    supersedes_event_id  uuid REFERENCES core.clinical_event(event_id),
    created_from_run_id  uuid REFERENCES stg.extraction_run(run_id),
    created_at           timestamptz NOT NULL DEFAULT now(),
    FOREIGN KEY (event_type_id, event_family) REFERENCES ref.event_type(event_type_id, event_family)
);
CREATE INDEX ix_event_patient_time ON core.clinical_event(patient_id, event_time);
CREATE INDEX ix_event_family_type ON core.clinical_event(event_family, event_type_id);
CREATE INDEX ix_event_concept ON core.clinical_event(concept_id);
CREATE INDEX ix_event_current ON core.clinical_event(patient_id, event_time) WHERE is_current;

-- ---------------------------------------------------------------------------
-- 7. core：五类事件明细
-- ---------------------------------------------------------------------------
CREATE TABLE core.event_condition (
    event_id      uuid PRIMARY KEY REFERENCES core.clinical_event(event_id) ON DELETE CASCADE,
    course_status text,
    severity      text,
    stage         text,
    body_site     text,
    laterality    text
);

CREATE TABLE core.event_symptom (
    event_id      uuid PRIMARY KEY REFERENCES core.clinical_event(event_id) ON DELETE CASCADE,
    severity      text,
    body_site     text,
    course        text,
    laterality    text
);

CREATE TABLE core.event_medication (
    event_id             uuid PRIMARY KEY REFERENCES core.clinical_event(event_id) ON DELETE CASCADE,
    phase                text NOT NULL CHECK (phase IN ('order','administration','statement')),
    drug_name_text       text,
    dose_value           numeric,
    dose_unit            text,
    route                text,
    frequency            text,
    course_start         timestamp without time zone,
    course_end           timestamp without time zone,
    change_type          text,
    indication_event_id  uuid REFERENCES core.clinical_event(event_id)
);

CREATE TABLE core.event_measurement (
    event_id         uuid PRIMARY KEY REFERENCES core.clinical_event(event_id) ON DELETE CASCADE,
    value_num        numeric,
    value_text       text,
    unit             text,
    original_unit    text,
    ref_low          numeric,
    ref_high         numeric,
    abnormal_flag    text,
    specimen         text,
    method           text
);

CREATE TABLE core.event_procedure (
    event_id       uuid PRIMARY KEY REFERENCES core.clinical_event(event_id) ON DELETE CASCADE,
    order_status   text,
    body_site      text,
    report_type    text
);

-- ---------------------------------------------------------------------------
-- 8. core：证据与事件证据
-- ---------------------------------------------------------------------------
CREATE TABLE core.evidence (
    evidence_id         uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    source_doc_id       uuid NOT NULL REFERENCES raw.source_doc(doc_id),
    evidence_kind       text NOT NULL CHECK (evidence_kind IN ('note_span','structured_field')),
    field_name          text,
    section_path        text,
    span_start          integer,
    span_end            integer,
    quote               text,
    raw_value           jsonb,
    normalized_value    jsonb,
    created_by_run_id   uuid REFERENCES stg.extraction_run(run_id),
    review_status       text NOT NULL DEFAULT 'active' CHECK (review_status IN ('active','rejected')),
    created_at          timestamptz NOT NULL DEFAULT now(),
    search_vector       tsvector GENERATED ALWAYS AS (
        to_tsvector('simple', coalesce(quote,'') || ' ' || coalesce(field_name,'') || ' ' || coalesce(section_path,''))
    ) STORED,
    CHECK (
        (evidence_kind='note_span' AND quote IS NOT NULL AND span_start IS NOT NULL AND span_end IS NOT NULL
         AND span_start >= 0 AND span_end > span_start)
        OR
        (evidence_kind='structured_field' AND field_name IS NOT NULL AND span_start IS NULL AND span_end IS NULL)
    )
);
CREATE INDEX ix_evidence_source ON core.evidence(source_doc_id);
CREATE INDEX ix_evidence_search ON core.evidence USING gin(search_vector);

CREATE TABLE core.event_evidence (
    event_id    uuid NOT NULL REFERENCES core.clinical_event(event_id) ON DELETE CASCADE,
    evidence_id uuid NOT NULL REFERENCES core.evidence(evidence_id),
    field_path  text NOT NULL DEFAULT '*',
    role        text NOT NULL DEFAULT 'defining' CHECK (role IN ('defining','supporting','conflicting')),
    note        text,
    PRIMARY KEY (event_id, evidence_id, field_path, role)
);
CREATE INDEX ix_event_evidence_evidence ON core.event_evidence(evidence_id);

-- ---------------------------------------------------------------------------
-- 9. core：事件关系与关系证据
-- ---------------------------------------------------------------------------
CREATE TABLE core.event_relation (
    relation_id        uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    from_event_id      uuid NOT NULL REFERENCES core.clinical_event(event_id),
    to_event_id        uuid NOT NULL REFERENCES core.clinical_event(event_id),
    relation_type_id   text NOT NULL REFERENCES ref.relation_type(relation_type_id),
    assertion          text NOT NULL DEFAULT 'present' CHECK (assertion IN ('present','absent','possible','conditional','unknown')),
    review_status      text NOT NULL DEFAULT 'auto_validated' CHECK (review_status IN ('auto_validated','human_verified','needs_review')),
    valid_from         timestamp without time zone,
    valid_to           timestamp without time zone,
    created_at         timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX ix_relation_from ON core.event_relation(from_event_id);
CREATE INDEX ix_relation_to ON core.event_relation(to_event_id);

CREATE TABLE core.relation_evidence (
    relation_id uuid NOT NULL REFERENCES core.event_relation(relation_id) ON DELETE CASCADE,
    evidence_id uuid NOT NULL REFERENCES core.evidence(evidence_id),
    role        text NOT NULL DEFAULT 'defining' CHECK (role IN ('defining','supporting','conflicting')),
    PRIMARY KEY (relation_id, evidence_id, role)
);
CREATE INDEX ix_relation_evidence_evidence ON core.relation_evidence(evidence_id);



-- ---------------------------------------------------------------------------
-- 3.2 两个当前启用病种的初始配置
-- 完整 ICD 编码清单随小数据集提供：小数据集/disease_codes.csv
-- ---------------------------------------------------------------------------
INSERT INTO ref.disease (disease_id, name, description, definition_version, definition_rule, is_active)
VALUES
    ('HF', '心力衰竭', '当前试点病种：心力衰竭。', 'sample-2026-12',
     '{"diagnosis_scope":"principal","min_target_admissions":2,"min_age":18,"exclude_other_target_primary":true}'::jsonb, true),
    ('T2DM', '2型糖尿病', '当前试点病种：2型糖尿病。', 'sample-2026-12',
     '{"diagnosis_scope":"principal","min_target_admissions":2,"min_age":18,"exclude_other_target_primary":true}'::jsonb, true)
ON CONFLICT (disease_id) DO NOTHING;

-- ============================================================================
-- 范围说明：本设计聚焦事件分类、标准化语义与证据关系。
-- 读模型：v_timeline、v_lab_series、v_medication_course、v_problem_episode、
-- v_event_evidence、v_evidence_search 均从 core 派生。
-- 后续扩展：知识图谱投影、向量检索、GraphRAG 与自然语言查询。
-- ============================================================================
