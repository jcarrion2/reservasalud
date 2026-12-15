from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_cardiologia_dura_45_minutos(cliente):
    inicio = dia_laborable(hora=9)
    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )
    assert r.status_code == 201
    assert r.json()["fin"] == (inicio + timedelta(minutes=45)).isoformat()
    assert r.json()["profesional"] == "Dra. Lucía Ferrer"


def test_segundo_profesional(cliente):
    nombres = [cliente.post("/citas", json=solicitud()).json()["profesional"] for _ in range(2)]
    assert nombres == ["Dr. Pablo Santos", "Dra. Elena Vidal"]


def test_agotados(cliente, buzon_sms):
    for _ in range(2):
        assert cliente.post("/citas", json=solicitud()).status_code == 201
    r = cliente.post("/citas", json=solicitud())
    assert r.status_code == 409
    assert r.json() == {"detail": "No hay profesionales libres"}
    assert len(buzon_sms.mensajes()) == 2


def test_telefono_normalizado(cliente, buzon_sms):
    assert cliente.post("/citas", json=solicitud(telefono="+34 600 111 222")).status_code == 201
    assert buzon_sms.mensajes()[0]["para"] == "34600111222@sms.reservasalud.test"


def test_texto_sms(cliente, buzon_sms):
    inicio = dia_laborable()
    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))
    assert r.status_code == 201
    assert buzon_sms.mensajes() == [
        {
            "para": "34600111222@sms.reservasalud.test",
            "asunto": "Cita confirmada",
            "texto": f"ReservaSalud: cita de dermatologia el {inicio:%d/%m/%Y} a las 10:00"
            f" con Dr. Pablo Santos. Ref. {r.json()['id']}",
        }
    ]


@pytest.mark.parametrize(
    ("cambios", "detalle"),
    [
        ({"especialidad": "traumatologia"}, "Especialidad desconocida"),
        ({"paciente": ""}, "Faltan datos del paciente"),
        ({"telefono": "123"}, "Teléfono no válido"),
        ({"telefono": "600-111-222"}, "Teléfono no válido"),
        ({"inicio": "no-fecha"}, "Fecha no válida"),
        ({"inicio": "2000-01-03T10:00:00"}, "No se puede reservar en el pasado"),
    ],
    ids=["especialidad", "paciente", "corto", "guiones", "fecha", "pasado"],
)
def test_entradas_invalidas(cliente, buzon_sms, cambios, detalle):
    r = cliente.post("/citas", json=solicitud(**cambios))
    assert r.status_code == 422
    assert r.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []


def test_solapamiento_heredado(cliente):
    # Comportamiento conocido: solo compara el inicio, no el intervalo completo.
    inicio = dia_laborable()
    nombres = []
    for i in [inicio, inicio + timedelta(minutes=15)]:
        r = cliente.post("/citas", json=solicitud(especialidad="cardiologia", inicio=i.isoformat()))
        assert r.status_code == 201
        nombres.append(r.json()["profesional"])
    assert nombres == ["Dra. Lucía Ferrer"] * 2
