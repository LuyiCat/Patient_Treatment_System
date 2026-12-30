-- The importer owns these tables. The web role can only call the scoped API.
CREATE SCHEMA hosp;
CREATE SCHEMA api;
REVOKE ALL ON SCHEMA public FROM PUBLIC;
REVOKE TEMP ON DATABASE teaching_hospital FROM PUBLIC;
ALTER DEFAULT PRIVILEGES REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;
CREATE UNIQUE INDEX source_identity ON core.patient_link(dataset_version_id,source_patient_id);
CREATE UNIQUE INDEX patient_encounter ON core.encounter(patient_id,encounter_id);
CREATE INDEX ix_doc_case ON raw.source_doc(dataset_version_id,source_encounter_id,source_table);

CREATE TABLE hosp.department (
    code text PRIMARY KEY, title text NOT NULL,
    portal text NOT NULL CHECK (portal IN ('outpatient','emergency','inpatient')),
    kind text NOT NULL CHECK (kind IN ('service','unit','clinic','support')),
    source_name text UNIQUE
);
CREATE TABLE hosp.movement (
    doc_id uuid PRIMARY KEY REFERENCES raw.source_doc,
    encounter_id uuid NOT NULL REFERENCES core.encounter,
    department text REFERENCES hosp.department,
    event text NOT NULL, starts timestamp NOT NULL, ends timestamp
);
CREATE TABLE hosp.admission (
    encounter_id uuid PRIMARY KEY REFERENCES core.encounter,
    service text NOT NULL REFERENCES hosp.department, ward text NOT NULL REFERENCES hosp.department,
    diagnosis text NOT NULL, icd text NOT NULL, icd_version int NOT NULL,
    expired boolean NOT NULL
);
-- A replay references a single admission and carries no new clinical assertions.
CREATE TABLE hosp.case_file (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    portal text NOT NULL CHECK (portal IN ('outpatient','emergency','inpatient')),
    patient_id uuid NOT NULL REFERENCES core.patient,
    encounter_id uuid NOT NULL,
    department text NOT NULL REFERENCES hosp.department,
    station text NOT NULL REFERENCES hosp.department,
    ticket text NOT NULL, starts timestamp NOT NULL, ends timestamp NOT NULL,
    simulation boolean NOT NULL,
    UNIQUE (portal,encounter_id), UNIQUE(portal,ticket),
    FOREIGN KEY (patient_id,encounter_id) REFERENCES core.encounter(patient_id,encounter_id),
    CHECK (starts <= ends AND simulation=(portal='outpatient'))
);
CREATE TABLE hosp.fact (
    doc_id uuid PRIMARY KEY REFERENCES raw.source_doc,
    encounter_id uuid NOT NULL REFERENCES core.encounter,
    kind text NOT NULL CHECK(kind IN ('labs','orders','administrations')),
    occurred timestamp NOT NULL, available timestamp NOT NULL,
    label text NOT NULL, result text, unit text, flagged boolean NOT NULL
);
CREATE INDEX fact_scope ON hosp.fact(encounter_id,kind,occurred DESC);

CREATE TABLE hosp.job (
    code text PRIMARY KEY, title text NOT NULL, duty text NOT NULL,
    scope text NOT NULL CHECK(scope IN ('service','station','supervised','none')),
    fields text[] NOT NULL, actions text[] NOT NULL
);
CREATE TABLE hosp.staff (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(), login text NOT NULL UNIQUE,
    name text NOT NULL, department text NOT NULL REFERENCES hosp.department,
    job text NOT NULL REFERENCES hosp.job,
    manager uuid REFERENCES hosp.staff, password_hash text NOT NULL,
    enabled boolean NOT NULL DEFAULT true, failures int NOT NULL DEFAULT 0,
    locked_until timestamptz, CHECK(manager IS DISTINCT FROM id)
);
CREATE TABLE hosp.shift (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    employee uuid NOT NULL REFERENCES hosp.staff,
    starts timestamptz NOT NULL, ends timestamptz NOT NULL,
    CHECK (ends > starts AND ends <= starts + interval '12 hours'),
    UNIQUE(employee,starts)
);
CREATE TABLE hosp.assignment (
    employee uuid NOT NULL REFERENCES hosp.staff,
    case_id uuid NOT NULL REFERENCES hosp.case_file,
    supervisor uuid REFERENCES hosp.staff,
    alias uuid NOT NULL UNIQUE DEFAULT gen_random_uuid(),
    starts timestamptz NOT NULL DEFAULT now(), ends timestamptz NOT NULL,
    revoked_at timestamptz, PRIMARY KEY(employee,case_id),
    CHECK (ends>starts AND employee IS DISTINCT FROM supervisor)
);
CREATE INDEX assignment_case ON hosp.assignment(case_id);
CREATE TABLE hosp.session (
    digest text PRIMARY KEY, employee uuid NOT NULL REFERENCES hosp.staff,
    expires timestamptz NOT NULL, last_seen timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE hosp.audit (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    occurred timestamptz NOT NULL DEFAULT clock_timestamp(),
    employee uuid REFERENCES hosp.staff, portal text NOT NULL,
    operation text NOT NULL, case_id uuid REFERENCES hosp.case_file, allowed boolean NOT NULL
);
CREATE INDEX audit_staff ON hosp.audit(employee,occurred DESC);
CREATE TABLE hosp.activity (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    employee uuid NOT NULL, case_id uuid NOT NULL, task text NOT NULL,
    completed timestamptz NOT NULL DEFAULT now(),
    FOREIGN KEY(employee,case_id) REFERENCES hosp.assignment,
    UNIQUE(employee,case_id,task)
);
