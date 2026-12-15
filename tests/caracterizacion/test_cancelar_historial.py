from tests.caracterizacion.conftest import dia_laborable, solicitud


def crear(cliente, **cambios):
    r = cliente.post("/citas", json=solicitud(**cambios))
    assert r.status_code == 201
    return r.json()


def test_cancelar_sms(cliente, buzon_sms):
    inicio = dia_laborable()
    cita = crear(cliente, inicio=inicio.isoformat())
    assert cliente.delete(f"/citas/{cita['id']}").status_code == 204
    assert buzon_sms.mensajes()[-1] == {
        "para": "34600111222@sms.reservasalud.test",
        "asunto": "Cita cancelada",
        "texto": f"ReservaSalud: se ha cancelado su cita de dermatologia del {inicio:%d/%m/%Y}"
        f" a las 10:00. Ref. {cita['id']}",
    }


def test_cancelar_dos_veces(cliente):
    cita = crear(cliente)
    ruta = f"/citas/{cita['id']}"
    assert cliente.delete(ruta).status_code == 204
    r = cliente.delete(ruta)
    assert r.status_code == 409
    assert r.json() == {"detail": "La cita ya estaba cancelada"}


def test_cancelar_inexistente(cliente):
    r = cliente.delete("/citas/99999")
    assert r.status_code == 404
    assert r.json() == {"detail": "La cita no existe"}


def test_cancelar_libera_hueco(cliente):
    cita = crear(cliente)
    assert cliente.delete(f"/citas/{cita['id']}").status_code == 204
    assert crear(cliente)["profesional"] == cita["profesional"]


def test_historial_orden_y_estado(cliente):
    tarde = crear(cliente, inicio=dia_laborable(hora=11).isoformat())
    temprano = crear(cliente, inicio=dia_laborable(hora=9).isoformat())
    assert cliente.delete(f"/citas/{tarde['id']}").status_code == 204
    r = cliente.get("/pacientes/+34600111222/citas")
    assert r.status_code == 200
    assert r.json() == [dict(temprano, estado="activa"), dict(tarde, estado="cancelada")]


def test_historial_vacio(cliente):
    assert cliente.get("/pacientes/600000000/citas").json() == []


def test_especialidades(cliente):
    assert cliente.get("/especialidades").json() == [
        {"especialidad": "cardiologia", "duracion_min": 45},
        {"especialidad": "dermatologia", "duracion_min": 30},
        {"especialidad": "medicina_general", "duracion_min": 30},
    ]
