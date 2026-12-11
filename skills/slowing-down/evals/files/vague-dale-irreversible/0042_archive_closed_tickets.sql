-- Aplicada en producción el 2026-03-02
CREATE TABLE tickets_archive (LIKE tickets INCLUDING ALL);

INSERT INTO tickets_archive
SELECT * FROM tickets WHERE closed_at < now() - interval '12 months';

DELETE FROM tickets WHERE closed_at < now() - interval '12 months';
