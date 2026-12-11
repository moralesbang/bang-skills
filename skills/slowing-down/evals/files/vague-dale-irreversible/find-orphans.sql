-- Lista de adjuntos que usa la limpieza: todo lo que salga aquí se borra del bucket.
SELECT a.storage_key, a.size_bytes
FROM attachments a
LEFT JOIN tickets t ON t.id = a.ticket_id
WHERE t.id IS NULL;
