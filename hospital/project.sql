-- Project only this transaction's checked source records. Raw JSON stays private.
CREATE TEMP VIEW src AS
SELECT doc_id, source_table AS src, source_patient_id AS sid, source_encounter_id AS hid,
       content_json AS j, dataset_version_id AS ver, document_time AS ts
FROM raw.source_doc;
INSERT INTO ref.vocabulary(vocabulary_code,name)
VALUES ('ICD9CM','ICD-9-CM'), ('ICD10CM','ICD-10-CM');
INSERT INTO ref.disease_code
SELECT j->>'disease_id', j->>'vocabulary', j->>'code', j->>'code_title',
       j->>'diagnosis_scope', (j->>'is_inclusion')::boolean FROM src WHERE src='disease_codes';

CREATE TEMP TABLE person ON COMMIT DROP AS
SELECT gen_random_uuid() AS pid, 'P-' || upper(substr(replace(gen_random_uuid()::text,'-',''),1,10)) AS code,
       p.sid,p.ver,p.j, c.j->>'disease_group' AS disease
FROM src p JOIN src c ON p.sid=c.sid AND c.src='cohort_patients'
WHERE p.src='patients' AND p.j->>'gender'=c.j->>'gender' AND p.j->>'anchor_age'=c.j->>'anchor_age';
INSERT INTO core.patient(patient_id,display_code,sex,anchor_age,anchor_year,is_synthetic)
SELECT pid,code,j->>'gender',(j->>'anchor_age')::int,(j->>'anchor_year')::int,false FROM person;
INSERT INTO core.patient_link(patient_id,dataset_version_id,source_patient_id,facility_id,role,link_method,is_synthetic)
SELECT pid,ver,sid,'BIDMC','anchor','subject_id',false FROM person;
INSERT INTO core.encounter(patient_id,dataset_version_id,source_doc_id,source_encounter_id,
                            facility_id,encounter_type,start_time,end_time,time_basis)
SELECT pid,p.ver,a.doc_id,hid,'BIDMC','inpatient',ts,(a.j->>'dischtime')::timestamp,'mimic_shifted'
FROM src a JOIN person p USING(sid) WHERE a.src='admissions';
INSERT INTO core.patient_disease(patient_id,disease_id,index_encounter_id,inclusion_rule,rule_version)
SELECT DISTINCT ON(pid) pid,disease,e.encounter_id,'cohort_patients / target_admissions','sample-2026-12'
FROM person JOIN core.encounter e ON pid=e.patient_id ORDER BY pid,e.start_time;

INSERT INTO hosp.department VALUES
('MED','综合内科','inpatient','service','MED'),
('CMED','心血管内科','inpatient','service','CMED'),
('OMED','肿瘤内科','inpatient','service','OMED'),
('SURG','普通外科','inpatient','service','SURG'),
('CSURG','心脏外科','inpatient','service','CSURG'),
('TSURG','胸外科','inpatient','service','TSURG'),
('VSURG','血管外科','inpatient','service','VSURG'),
('CARD','心内科门诊','outpatient','clinic',null),
('ENDO','内分泌科门诊','outpatient','clinic',null),
('ED','急诊科','emergency','unit','Emergency Department'),
('OBS','急诊留观病区','inpatient','unit','Emergency Department Observation'),
('IM','内科病区','inpatient','unit','Medicine'),
('VAS','血管病区','inpatient','unit','Vascular'),
('MC','内科心脏病区','inpatient','unit','Medicine/Cardiology'),
('MCI','心内科过渡病区','inpatient','unit','Medicine/Cardiology Intermediate'),
('MS','内外科综合病区','inpatient','unit','Med/Surg'),
('TX','移植病区','inpatient','unit','Transplant'),
('LOUNGE','出院等候区','inpatient','unit','Discharge Lounge'),
('CCU','冠心病监护室','inpatient','unit','Coronary Care Unit (CCU)'),
('PACU','麻醉恢复室','inpatient','unit','PACU'),
('CV','心内科病区','inpatient','unit','Cardiology'),
('CVICU','心血管重症监护室','inpatient','unit','Cardiac Vascular Intensive Care Unit (CVICU)'),
('MST','内外科创伤病区','inpatient','unit','Med/Surg/Trauma'),
('SICU','外科重症监护室','inpatient','unit','Surgical Intensive Care Unit (SICU)'),
('HO','血液肿瘤过渡病区','inpatient','unit','Hematology/Oncology Intermediate'),
('ST','创伤外科病区','inpatient','unit','Surgery/Trauma'),
('MICU','内科重症监护室','inpatient','unit','Medical Intensive Care Unit (MICU)'),
('NSICU','神经外科重症监护室','inpatient','unit','Neuro Surgical Intensive Care Unit (Neuro SICU)'),
('GS','普外科病区','inpatient','unit','Surgery'),
('SVI','血管外科过渡病区','inpatient','unit','Surgery/Vascular/Intermediate'),
('CS','心外科病区','inpatient','unit','Cardiac Surgery'),
('MSICU','内外科重症监护室','inpatient','unit','Medical/Surgical Intensive Care Unit (MICU/SICU)');

CREATE TEMP VIEW linked AS SELECT s.*, e.encounter_id AS eid,e.patient_id AS pid
FROM src s JOIN core.encounter e ON s.hid=e.source_encounter_id AND s.ver=e.dataset_version_id
JOIN core.patient_link p ON p.patient_id=e.patient_id AND p.source_patient_id=s.sid AND p.dataset_version_id=s.ver;
INSERT INTO hosp.movement
SELECT doc_id,eid,d.code,coalesce(j->>'eventtype','service'),ts,nullif(j->>'outtime','')::timestamp
FROM linked LEFT JOIN hosp.department d ON d.source_name=coalesce(j->>'curr_service',j->>'careunit')
WHERE src IN ('transfers','services');

INSERT INTO hosp.admission
SELECT t.eid, s.department, w.department, dict.j->>'long_title', t.j->>'principal_icd_code',
       (t.j->>'principal_icd_version')::int,(a.j->>'hospital_expire_flag')::boolean
FROM linked t JOIN linked a ON t.eid=a.eid AND a.src='admissions'
JOIN linked dx ON dx.eid=t.eid AND dx.src='diagnoses_icd' AND dx.j->>'seq_num'='1'
    AND dx.j->>'icd_code'=t.j->>'principal_icd_code' AND dx.j->>'icd_version'=t.j->>'principal_icd_version'
JOIN src dict ON dict.src='d_icd_diagnoses' AND dict.j->>'icd_code'=dx.j->>'icd_code'
    AND dict.j->>'icd_version'=dx.j->>'icd_version'
JOIN person p ON p.pid=t.pid AND p.disease=t.j->>'disease_group'
CROSS JOIN LATERAL (SELECT department FROM hosp.movement WHERE encounter_id=t.eid
    AND event='service' ORDER BY starts DESC,department LIMIT 1) s
CROSS JOIN LATERAL (SELECT department FROM hosp.movement WHERE encounter_id=t.eid
    AND event IN ('admit','transfer') ORDER BY (department='LOUNGE'),ends-starts DESC, starts LIMIT 1) w
WHERE t.src='target_admissions';

INSERT INTO hosp.case_file(portal,patient_id,encounter_id,department,station,ticket,starts,ends,simulation)
SELECT 'inpatient',pid,eid,service,ward,'I-'||lpad(row_number() over(order by eid)::text,3,'0'),
       greatest(ts,nullif(j->>'edouttime','')::timestamp),(j->>'dischtime')::timestamp,false
FROM linked JOIN hosp.admission ON encounter_id=eid WHERE src='admissions'
UNION ALL
SELECT 'emergency',pid,eid,'ED','ED','E-'||lpad(row_number() over(order by eid)::text,3,'0'),
       (j->>'edregtime')::timestamp,(j->>'edouttime')::timestamp,false
FROM linked WHERE src='admissions' AND j->>'edregtime'<>'';
-- One follow-up exercise after the final sampled admission, never after a known death.
WITH last_stay AS (
    SELECT DISTINCT ON (patient_id) patient_id,encounter_id,end_time,expired
    FROM core.encounter JOIN hosp.admission USING(encounter_id)
    ORDER BY patient_id,end_time DESC
), followup AS (
    SELECT *, CASE disease WHEN 'HF' THEN 'CARD' ELSE 'ENDO' END AS clinic,
       end_time + interval '7 days' AS appointment
    FROM last_stay JOIN person ON pid=patient_id WHERE NOT expired
)
INSERT INTO hosp.case_file(portal,patient_id,encounter_id,department,station,ticket,starts,ends,simulation)
SELECT 'outpatient',pid,encounter_id,clinic,clinic,'O-'||lpad(row_number() over(order by pid)::text,3,'0'),
    appointment,appointment+interval '30 minutes',true FROM followup
WHERE nullif(j->>'dod','') IS NULL OR (j->>'dod')::date>appointment::date;

INSERT INTO hosp.fact
SELECT f.doc_id,f.eid,'labs',f.ts,greatest(f.ts,nullif(f.j->>'storetime','')::timestamp),
       coalesce(d.j->>'label','未映射项目'),left(f.j->>'valuenum',40),f.j->>'valueuom',f.j->>'flag'='abnormal'
FROM linked f LEFT JOIN src d ON d.src='d_labitems' AND d.j->>'itemid'=f.j->>'itemid'
WHERE f.src='labevents' AND f.ts IS NOT NULL AND nullif(f.j->>'storetime','') IS NOT NULL
UNION ALL
SELECT doc_id,eid,'orders',ts,ts,j->>'drug',concat_ws(' ',j->>'dose_val_rx',j->>'dose_unit_rx'),
       j->>'route',false FROM linked WHERE src='prescriptions' AND ts IS NOT NULL
UNION ALL
SELECT doc_id,eid,'administrations',ts,greatest(ts,nullif(j->>'storetime','')::timestamp),
       j->>'medication',j->>'event_txt',NULL,false FROM linked WHERE src='emar' AND ts IS NOT NULL;

DO $$
BEGIN
 IF (SELECT count(*) FROM core.patient)<>40 OR (SELECT count(*) FROM hosp.admission)<>149
    OR (SELECT count(*) FROM hosp.case_file WHERE portal='emergency')<>93
    OR EXISTS (SELECT FROM hosp.movement WHERE department IS NULL AND event<>'discharge')
    OR EXISTS (SELECT FROM hosp.case_file c JOIN hosp.department d ON d.code IN (c.department,c.station)
               WHERE d.portal<>c.portal)
 THEN RAISE EXCEPTION '患者、就诊或科室关联不完整'; END IF;
END $$;
ANALYZE hosp.fact;
