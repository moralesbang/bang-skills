CREATE TABLE horarios (
  id     serial PRIMARY KEY,
  sala   text NOT NULL,
  dia    text NOT NULL,
  abre   time NOT NULL,
  cierra time NOT NULL
);
