CREATE OR REPLACE FUNCTION api.request(token text, site text, op text, ref uuid, task_name text)
RETURNS jsonb LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog AS $$
DECLARE u record; c hosp.case_file; payload jsonb; section jsonb; status int := 403;
BEGIN
    SELECT s.id,s.login,s.name,s.department,s.job,j.title,j.duty,j.fields,j.actions,
           d.title AS unit, m.name AS manager, sh.ends
    INTO u FROM hosp.session x JOIN hosp.staff s ON s.id=x.employee
    JOIN hosp.job j ON j.code=s.job JOIN hosp.department d ON d.code=s.department
    JOIN hosp.shift sh ON sh.employee=s.id AND now()>=sh.starts AND now()<sh.ends
    LEFT JOIN hosp.staff m ON m.id=s.manager
    WHERE x.digest=token AND x.expires>now() AND x.last_seen>now()-interval '20 minutes'
        AND s.enabled AND d.portal=site AND (s.locked_until IS NULL OR s.locked_until<=now())
    FOR UPDATE OF x;
    IF NOT FOUND THEN status:=401;
    ELSE
        UPDATE hosp.session SET last_seen=now() WHERE digest=token;
        IF op='logout' THEN
            DELETE FROM hosp.session WHERE digest=token;
            payload:='{}';
        ELSIF op='board' THEN
            SELECT coalesce(jsonb_agg(hosp.summary(u.id,a.alias,k,u.fields) ORDER BY k.ticket),'[]')
            INTO section FROM hosp.allowed_cases(u.id) a JOIN hosp.case_file k ON k.id=a.cid;
            payload:=jsonb_build_object('name',u.name,'job',u.title,'unit',u.unit,'duty',u.duty,
                'manager',u.manager,'until',u.ends,'fields',u.fields,'actions',u.actions,
                'cases',section,'login',u.login);
            IF 'roster'=ANY(u.fields) THEN
                SELECT coalesce(jsonb_agg(jsonb_build_object('name',s.name,'job',j.title,
                  'on',hosp.on_shift(s.id),'load',(SELECT count(*) FROM hosp.allowed_cases(s.id)))
                  ORDER BY j.code,s.name),'[]') INTO section
                FROM hosp.staff s JOIN hosp.job j ON j.code=s.job WHERE s.department=u.department
                    AND s.enabled AND j.code<>'auditor'
                    AND (u.job='director' OR j.code IN ('head','charge','nurse','student',
                        'preceptor','treatment','rescue','triage','desk'));
                payload:=payload || jsonb_build_object('roster',section);
            END IF;
        ELSIF op='audit' AND 'audit'=ANY(u.fields) THEN
            SELECT coalesce(jsonb_agg(jsonb_build_object('time',t.occurred,'job',t.title,
                'login',t.login,'op',t.operation,'allowed',t.allowed) ORDER BY t.id DESC),'[]') INTO payload
            FROM (SELECT a.id,a.occurred,j.title,s.login,a.operation,a.allowed FROM hosp.audit a
                  LEFT JOIN hosp.staff s ON s.id=a.employee LEFT JOIN hosp.job j ON j.code=s.job
                  LEFT JOIN hosp.department d ON d.code=s.department
                  WHERE a.portal=site AND (d.portal=site OR s.id IS NULL)
                  ORDER BY a.id DESC LIMIT 200) t;
        ELSIF op IN ('detail','complete') THEN
            SELECT k.* INTO c FROM hosp.allowed_cases(u.id) a JOIN hosp.case_file k ON k.id=a.cid
            WHERE a.alias=ref AND k.portal=site;
            IF FOUND THEN
                IF op='detail' THEN payload:=hosp.details(u.id,ref,c,u.fields);
                ELSIF task_name=ANY(u.actions) THEN
                    INSERT INTO hosp.activity(employee,case_id,task) VALUES(u.id,c.id,task_name)
                        ON CONFLICT DO NOTHING;
                    IF FOUND THEN payload:='{"done":true}'; ELSE status:=409; END IF;
                END IF;
            END IF;
        END IF;
    END IF;
    INSERT INTO hosp.audit(employee,portal,operation,case_id,allowed)
    VALUES(u.id,site,op,c.id,payload IS NOT NULL);
    RETURN jsonb_build_object('status',CASE WHEN payload IS NULL THEN status ELSE 200 END,'data',payload);
END $$;
REVOKE ALL ON ALL FUNCTIONS IN SCHEMA api FROM PUBLIC;
GRANT USAGE ON SCHEMA api TO portal;
GRANT EXECUTE ON FUNCTION api.credential(text,text),api.sign_in(text,text,bytea,text),
    api.request(text,text,text,uuid,text) TO portal;
