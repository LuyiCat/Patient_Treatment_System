-- Private helper functions run with the privileges of the restricted API's owner.
CREATE OR REPLACE FUNCTION hosp.on_shift(who uuid) RETURNS boolean LANGUAGE sql STABLE AS $$
    SELECT EXISTS (SELECT 1 FROM hosp.shift s WHERE s.employee=who AND now()>=starts AND now()<ends)
$$;

CREATE OR REPLACE FUNCTION hosp.allowed_cases(who uuid)
RETURNS TABLE(alias uuid, cid uuid) LANGUAGE sql STABLE AS $$
    SELECT a.alias,c.id
    FROM hosp.staff u JOIN hosp.job j ON j.code=u.job JOIN hosp.department d ON d.code=u.department
    JOIN hosp.assignment a ON a.employee=u.id JOIN hosp.case_file c ON c.id=a.case_id
    WHERE u.id=who AND u.enabled AND hosp.on_shift(u.id) AND d.portal=c.portal
      AND a.revoked_at IS NULL AND now()>=a.starts AND now()<a.ends
      AND CASE j.scope
        WHEN 'service' THEN u.department=c.department
        WHEN 'station' THEN u.department=c.station
        WHEN 'supervised' THEN EXISTS (
          SELECT FROM hosp.staff m JOIN hosp.assignment ma ON ma.employee=m.id AND ma.case_id=c.id
          WHERE m.id=a.supervisor AND m.id=u.manager AND m.enabled AND hosp.on_shift(m.id)
          AND ma.revoked_at IS NULL AND now()>=ma.starts AND now()<ma.ends
          AND m.department=u.department AND (
            (u.job='intern' AND m.job='attending' AND u.department=c.department)
            OR (u.job='student' AND m.job='preceptor' AND u.department=c.station)))
        ELSE false END
$$;

-- Upgrade the initial development hashes once. The web role can only retrieve the salt.
UPDATE hosp.staff SET password_hash=split_part(password_hash,':',1)||':'||
    encode(sha256(decode(split_part(password_hash,':',2),'hex')),'hex')
WHERE length(split_part(password_hash,':',2))=128;
DROP FUNCTION IF EXISTS api.sign_in(text,text,boolean,text);
CREATE OR REPLACE FUNCTION api.credential(account text, site text)
RETURNS text LANGUAGE sql SECURITY DEFINER SET search_path=pg_catalog AS $$
    SELECT split_part(password_hash,':',1) FROM hosp.staff u JOIN hosp.department d ON u.department=d.code
    WHERE login=account AND d.portal=site AND u.enabled AND hosp.on_shift(u.id)
      AND (locked_until IS NULL OR locked_until<=now()) FOR UPDATE OF u
$$;

CREATE OR REPLACE FUNCTION api.sign_in(account text,site text,proof bytea,token text)
RETURNS boolean LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog AS $$
DECLARE uid uuid; valid boolean;
BEGIN
    SELECT id INTO uid FROM hosp.staff WHERE login=account;
    valid := api.credential(account,site) IS NOT NULL AND EXISTS (
        SELECT FROM hosp.staff WHERE id=uid
        AND split_part(password_hash,':',2)=encode(sha256(proof),'hex'));
    IF valid THEN
        UPDATE hosp.staff SET failures=0,locked_until=NULL WHERE id=uid;
        DELETE FROM hosp.session WHERE employee=uid OR expires<=now();
        INSERT INTO hosp.session(digest,employee,expires) VALUES(token,uid,now()+interval '8 hours');
    ELSIF api.credential(account,site) IS NOT NULL THEN
        UPDATE hosp.staff SET failures=(failures+1)%5,
          locked_until=CASE WHEN failures>=4 THEN now()+interval '15 minutes' END WHERE id=uid;
    END IF;
    INSERT INTO hosp.audit(employee,portal,operation,allowed) VALUES(uid,site,'login',valid);
    RETURN valid;
END $$;

CREATE OR REPLACE FUNCTION hosp.summary(who uuid, ref uuid, c hosp.case_file, fields text[])
RETURNS jsonb LANGUAGE sql STABLE AS $$
    SELECT jsonb_strip_nulls(jsonb_build_object(
        'id',ref,'ticket',CASE WHEN 'band'=ANY(fields) THEN '教学 '||upper(left(ref::text,5)) ELSE c.ticket END,
        'done',EXISTS(SELECT FROM hosp.activity ac WHERE ac.case_id=c.id AND ac.employee=who),
        'simulated',c.simulation,
        'date',CASE WHEN 'profile'=ANY(fields) OR 'orders'=ANY(fields) THEN c.starts::date END,
        'age',CASE WHEN 'profile'=ANY(fields) THEN p.anchor_age END,
        'sex',CASE WHEN 'profile'=ANY(fields) THEN p.sex END,
        'band',CASE WHEN 'band'=ANY(fields) THEN
            CASE WHEN p.anchor_age>=80 THEN '80 岁及以上'
                 ELSE (floor(p.anchor_age/10)*10)::int::text||' 至 '||
                      (floor(p.anchor_age/10)*10+9)::int::text||' 岁' END END,
        'patient',CASE WHEN 'history'=ANY(fields) THEN p.display_code END,
        'diagnosis',CASE WHEN 'diagnosis'=ANY(fields) AND c.portal<>'emergency' THEN a.diagnosis END,
        'icd',CASE WHEN 'diagnosis'=ANY(fields) AND c.portal<>'emergency' THEN
            'ICD-'||a.icd_version||' · '||a.icd END
    )) FROM core.patient p JOIN hosp.admission a ON a.encounter_id=c.encounter_id
       WHERE p.patient_id=c.patient_id
$$;

CREATE OR REPLACE FUNCTION hosp.details(who uuid,ref uuid,c hosp.case_file,fields text[])
RETURNS jsonb LANGUAGE plpgsql STABLE AS $$
DECLARE result jsonb; section jsonb; nursing boolean;
BEGIN
    result := hosp.summary(who,ref,c,fields);
    SELECT j.scope='station' OR u.job='student' INTO nursing
      FROM hosp.staff u JOIN hosp.job j ON j.code=u.job WHERE u.id=who;
    IF 'history'=ANY(fields) THEN
        SELECT coalesce(jsonb_agg(jsonb_build_object('date',e.start_time::date,'end',e.end_time::date,
            'service',d.title,'diagnosis',a.diagnosis,'code',a.icd) ORDER BY e.end_time DESC),'[]') INTO section
        FROM core.encounter e JOIN hosp.admission a USING(encounter_id)
        JOIN hosp.department d ON d.code=a.service
        WHERE e.patient_id=c.patient_id AND e.end_time<c.starts AND
              (c.portal='outpatient' OR e.encounter_id<>c.encounter_id);
        result := result || jsonb_build_object('history',section);
    END IF;
    IF 'team'=ANY(fields) OR 'progress'=ANY(fields) THEN
        SELECT coalesce(jsonb_agg(jsonb_build_object('name',u.name,'job',j.title,
            'done',EXISTS(SELECT FROM hosp.activity ac WHERE ac.employee=u.id AND ac.case_id=c.id))
            ORDER BY j.code,u.login),'[]') INTO section
        FROM hosp.assignment a JOIN hosp.staff u ON a.employee=u.id JOIN hosp.job j ON j.code=u.job
        WHERE a.case_id=c.id AND a.revoked_at IS NULL AND now()>=a.starts AND now()<a.ends
            AND u.enabled AND hosp.on_shift(u.id)
            AND (NOT nursing OR (u.department=c.station AND (j.scope='station' OR u.job='student')))
            AND j.code NOT IN ('clerk','desk');
        result := result || jsonb_build_object('team',section);
    END IF;
    -- No transfer of historical hospital records to the simulated clinic's nurses.
    IF c.portal='outpatient' AND nursing THEN RETURN result; END IF;
    IF fields && ARRAY['labs','orders','administrations','teaching','counts'] THEN
        WITH visible AS (
            SELECT f.* FROM hosp.fact f
            WHERE f.encounter_id=c.encounter_id
              AND (f.kind=ANY(fields) OR ('teaching'=ANY(fields) AND f.kind='labs')
                OR ('counts'=ANY(fields) AND f.kind='administrations'))
              AND f.available <= c.ends AND f.occurred <= c.ends
              AND (c.portal<>'emergency' OR f.kind<>'orders')
              AND ((c.portal='outpatient' AND f.occurred>=c.starts-interval '10 days'
                    AND f.occurred<=(SELECT end_time FROM core.encounter WHERE encounter_id=c.encounter_id))
                  OR (c.portal<>'outpatient' AND f.occurred>=c.starts))
              AND (NOT nursing OR c.portal<>'inpatient' OR EXISTS(
                 SELECT FROM hosp.movement m WHERE m.encounter_id=c.encounter_id AND m.department=c.station
                 AND m.event IN ('admit','transfer') AND f.occurred>=m.starts AND f.occurred<m.ends
                 AND f.available<=m.ends))
        ), grouped AS (
            SELECT kind, CASE
              WHEN 'counts'=ANY(fields) THEN jsonb_build_object('count',count(*))
              WHEN 'teaching'=ANY(fields) THEN jsonb_agg(DISTINCT jsonb_build_object(
                   'name',label,'flag',flagged))
              ELSE jsonb_agg(jsonb_build_object('time',to_char(occurred,'YYYY-MM-DD HH24:MI'),
                   'name',label,'result',nullif(visible.result,''),'unit',unit,'flag',flagged)
                   ORDER BY occurred DESC,doc_id) END AS items
            FROM visible GROUP BY kind
        ) SELECT coalesce(jsonb_object_agg(CASE WHEN 'counts'=ANY(fields) THEN 'counts'
                     WHEN 'teaching'=ANY(fields) THEN 'teaching' ELSE kind END,items),'{}')
          INTO section FROM grouped;
        result := result || section;
    END IF;
    RETURN result;
END $$;
