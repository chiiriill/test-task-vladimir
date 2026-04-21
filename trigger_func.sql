-- DROP FUNCTION public.handle_payin_update();

CREATE OR REPLACE FUNCTION public.handle_payin_update()
 RETURNS trigger
 LANGUAGE plpgsql
AS $function$
            DECLARE
                s_before NUMERIC;
                s_delta NUMERIC;
                w_commission NUMERIC;
                r_commission_total NUMERIC;
				team_id INTEGER;
				referral_record RECORD;
            BEGIN
                IF TG_OP = 'UPDATE' AND (NEW.status = 'auto_success' OR NEW.status = 'hand_success') THEN
                    BEGIN
                        s_before := (SELECT balance FROM workers WHERE id = OLD."workerId");
                        s_delta := (SELECT "workerAmount" FROM deals WHERE "innerId" = NEW."innerId") * -1;

                        INSERT INTO worker_balance_changes("userId", type, "operationId", before, delta, after, registered)
                        VALUES (OLD."workerId", 'Прием', NEW."innerId",
                               s_before,
                               s_delta,
                               s_before + s_delta,
                               GREATEST(COALESCE(NEW."updatedAt", '2020-04-29 20:59:09.284'), COALESCE(NEW."closedAt", '2020-04-29 20:59:09.284')));

                        UPDATE workers SET balance = s_before + s_delta WHERE id = OLD."workerId";
                        UPDATE workers SET "holdBalance" = "holdBalance" - OLD.amount WHERE id = OLD."workerId";
                    EXCEPTION
                        WHEN OTHERS THEN
                            RAISE EXCEPTION 'Ошибка при обновлении SUCCESS "workerId"=%: %', OLD."workerId", SQLERRM;
                    END;

					BEGIN
					    FOR referral_record IN
					        SELECT dr."workerId", dr.amount
					        FROM deals_ref dr
					        WHERE dr."dealId" = OLD.id
					    LOOP
					        s_before := COALESCE((SELECT balance FROM workers WHERE id = referral_record."workerId"), 0);
					        s_delta := referral_record.amount;
					        INSERT INTO ref_balance_changes("userId", type, "operationId", before, delta, after, registered)
					        VALUES (referral_record."workerId", 'Прием', NEW."innerId",
                                s_before, s_delta, s_before + s_delta,
								GREATEST(COALESCE(NEW."updatedAt", '2020-04-29 20:59:09.284'), COALESCE(NEW."closedAt", '2020-04-29 20:59:09.284')));
						    UPDATE workers SET balance = balance + s_delta WHERE id = referral_record."workerId";
                        END LOOP;
					EXCEPTION
                        WHEN OTHERS THEN
                            RAISE EXCEPTION 'Ошибка при обновлении SUCCESS "workerId"=%: %', OLD."workerId", SQLERRM;
                    END;
                ELSEIF TG_OP = 'INSERT' AND NEW.status = 'waiting' THEN
	                BEGIN
	                    team_id := (SELECT "teamId" FROM workers WHERE id = NEW."workerId");
	                    w_commission := COALESCE((SELECT commission FROM workers_methods_type WHERE active = true AND "workerId" = NEW."workerId" AND
										"lowerLimit" <= NEW.amount AND "upperLimit" >= NEW.amount AND active = TRUE AND ("methodTypeId" = NEW."methodTypeId" OR NEW."methodTypeId" IS NULL) LIMIT 1), 0);
	                    UPDATE deals SET "workerAmount" = (NEW.amount * (1 - (w_commission/100))) / NEW."courseWorker" WHERE id = NEW.id;
	                    INSERT INTO deals_ref("dealId", "workerId", percent, amount)
	                    SELECT
	                        NEW.id,
	                        tr."workerId",
	                        tr.percent,
	                        (NEW.amount * (tr.percent/100)) / NEW."courseWorker"
	                       FROM teams_ref tr
	                       JOIN workers w ON w.id = tr."workerId"
	                       WHERE tr."teamId" = team_id
	                        AND w.rights = 1
	                        AND COALESCE(tr.percent, 0) <> 0;
	                       r_commission_total := COALESCE((
	                            SELECT SUM(dr.amount)
	                            FROM deals_ref dr
	                            WHERE dr."dealId" = NEW.id
	                       ), 0);
	                    UPDATE deals SET "refAmount" = r_commission_total WHERE id = NEW.id;
					EXCEPTION
	                    WHEN OTHERS THEN
	                        RAISE EXCEPTION 'Ошибка при обновлении WAITING "dealId"=%: %', NEW."innerId", SQLERRM;
	                END;

                END IF;

                RETURN NEW;
            END;
            $function$
;
