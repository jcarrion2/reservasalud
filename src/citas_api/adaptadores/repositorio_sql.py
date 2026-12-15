from dataclasses import replace

from sqlalchemy import Engine, text

from citas_api.dominio.modelos import Cita, Profesional

PROFESIONALES = [
    ("Dra. Lucía Ferrer", "cardiologia"),
    ("Dr. Andrés Molina", "cardiologia"),
    ("Dra. Carmen Ibáñez", "cardiologia"),
    ("Dr. Pablo Santos", "dermatologia"),
    ("Dra. Elena Vidal", "dermatologia"),
    ("Dr. Javier Ortega", "medicina_general"),
    ("Dra. Nuria Campos", "medicina_general"),
    ("Dr. Sergio Prieto", "medicina_general"),
]


class RepositorioCitasSQL:
    def __init__(self, engine: Engine):
        self._engine = engine

    def crear_esquema(self):
        with self._engine.begin() as conn:
            conn.execute(
                text(
                    "CREATE TABLE IF NOT EXISTS profesionales ("
                    " id SERIAL PRIMARY KEY, nombre TEXT NOT NULL,"
                    " especialidad TEXT NOT NULL)"
                )
            )
            conn.execute(
                text(
                    "CREATE TABLE IF NOT EXISTS citas ("
                    " id SERIAL PRIMARY KEY,"
                    " profesional_id INTEGER NOT NULL REFERENCES profesionales(id),"
                    " paciente TEXT NOT NULL, telefono TEXT NOT NULL,"
                    " especialidad TEXT NOT NULL, inicio TIMESTAMP NOT NULL,"
                    " fin TIMESTAMP NOT NULL, estado TEXT NOT NULL DEFAULT 'activa')"
                )
            )
            n = conn.execute(text("SELECT count(*) FROM profesionales")).scalar()
            if n == 0:
                for nombre, esp in PROFESIONALES:
                    conn.execute(
                        text("INSERT INTO profesionales (nombre, especialidad) VALUES (:n, :e)"),
                        {"n": nombre, "e": esp},
                    )

    def profesionales_de(self, especialidad):
        with self._engine.connect() as conn:
            filas = conn.execute(
                text(
                    "SELECT id, nombre, especialidad FROM profesionales"
                    " WHERE especialidad = :e ORDER BY id"
                ),
                {"e": especialidad},
            ).all()
        return [Profesional(f.id, f.nombre, f.especialidad) for f in filas]

    @staticmethod
    def _cita(f):
        return Cita(
            f.id,
            Profesional(f.pid, f.pnombre, f.pesp),
            f.paciente,
            f.telefono,
            f.especialidad,
            f.inicio,
            f.fin,
            f.estado,
        )

    def citas_activas_de(self, profesional_id):
        with self._engine.connect() as conn:
            filas = conn.execute(
                text(
                    "SELECT c.id, c.paciente, c.telefono, c.especialidad,"
                    " c.inicio, c.fin, c.estado,"
                    " p.id AS pid, p.nombre AS pnombre, p.especialidad AS pesp"
                    " FROM citas c JOIN profesionales p ON p.id = c.profesional_id"
                    " WHERE c.profesional_id = :v AND c.estado = 'activa' ORDER BY c.inicio, c.id"
                ),
                {"v": profesional_id},
            ).all()
        return [self._cita(f) for f in filas]

    def guardar(self, cita):
        with self._engine.begin() as conn:
            nuevo_id = conn.execute(
                text(
                    "INSERT INTO citas (profesional_id, paciente, telefono, especialidad,"
                    " inicio, fin, estado) VALUES (:p, :pa, :t, :e, :i, :f, :s) RETURNING id"
                ),
                {
                    "p": cita.profesional.id,
                    "pa": cita.paciente,
                    "t": cita.telefono,
                    "e": cita.especialidad,
                    "i": cita.inicio,
                    "f": cita.fin,
                    "s": cita.estado,
                },
            ).scalar_one()
        return replace(cita, id=nuevo_id)

    def obtener(self, cita_id):
        with self._engine.connect() as conn:
            f = conn.execute(
                text(
                    "SELECT c.id, c.paciente, c.telefono, c.especialidad,"
                    " c.inicio, c.fin, c.estado,"
                    " p.id AS pid, p.nombre AS pnombre, p.especialidad AS pesp"
                    " FROM citas c JOIN profesionales p ON p.id = c.profesional_id WHERE c.id = :v"
                ),
                {"v": cita_id},
            ).first()
        return self._cita(f) if f is not None else None

    def actualizar(self, cita):
        with self._engine.begin() as conn:
            conn.execute(
                text("UPDATE citas SET estado = :s WHERE id = :id"),
                {"s": cita.estado, "id": cita.id},
            )

    def historial(self, telefono):
        with self._engine.connect() as conn:
            filas = conn.execute(
                text(
                    "SELECT id, profesional_id, paciente, telefono, especialidad, inicio, fin,"
                    " estado FROM citas WHERE telefono = :t ORDER BY inicio"
                ),
                {"t": telefono},
            ).all()
            resultado = []
            for f in filas:
                p = conn.execute(
                    text("SELECT id, nombre, especialidad FROM profesionales WHERE id = :id"),
                    {"id": f.profesional_id},
                ).one()
                resultado.append(
                    Cita(
                        f.id,
                        Profesional(p.id, p.nombre, p.especialidad),
                        f.paciente,
                        f.telefono,
                        f.especialidad,
                        f.inicio,
                        f.fin,
                        f.estado,
                    )
                )
        return resultado
