-- EscapeHub · Modalidad online, ejecutable una vez en Neon SQL Editor.
-- No borra ni modifica las reservas, sesiones o partidas existentes.
BEGIN;
ALTER TABLE sesiones
  ADD COLUMN IF NOT EXISTS modalidad VARCHAR(12) NOT NULL DEFAULT 'PRESENCIAL';
DO $$ BEGIN
 IF NOT EXISTS (SELECT 1 FROM pg_constraint WHERE conname='chk_sesion_modalidad') THEN
  ALTER TABLE sesiones ADD CONSTRAINT chk_sesion_modalidad
    CHECK (modalidad IN ('PRESENCIAL','ONLINE'));
 END IF;
END $$;
COMMIT;
