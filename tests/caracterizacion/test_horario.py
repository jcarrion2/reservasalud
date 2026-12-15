from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


@pytest.mark.parametrize(
    ("hora", "minuto", "estado"),
    [
        (7, 45, 422),
        (8, 0, 201),
        (8, 15, 201),
        (19, 15, 201),
        (19, 30, 201),
        (19, 45, 422),
        (10, 7, 422),
    ],
    ids=["07:45", "08:00", "08:15", "19:15", "19:30", "19:45", "10:07"],
)
def test_horario(cliente, buzon_sms, hora, minuto, estado):
    r = cliente.post(
        "/citas", json=solicitud(inicio=dia_laborable(hora=hora, minuto=minuto).isoformat())
    )
    assert r.status_code == estado
    assert len(buzon_sms.mensajes()) == int(estado == 201)
    if estado == 422:
        detalle = (
            "Las citas empiezan cada 15 minutos" if minuto % 15 else "Fuera del horario de consulta"
        )
        assert r.json() == {"detail": detalle}


def test_fin_de_semana(cliente, buzon_sms):
    d = dia_laborable(dias_vista=14)
    sabado = d + timedelta(days=5 - d.weekday())
    r = cliente.post("/citas", json=solicitud(inicio=sabado.isoformat()))
    assert r.status_code == 422
    assert r.json() == {"detail": "La consulta no abre en fin de semana"}
    assert buzon_sms.mensajes() == []


def test_cardiologia_ultimo_inicio(cliente):
    inicio = dia_laborable(hora=19, minuto=30)
    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )
    assert r.status_code == 201
    assert r.json()["fin"] == (inicio + timedelta(minutes=45)).isoformat()
