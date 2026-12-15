from datetime import datetime, timedelta

import pytest

from citas_api.aplicacion.citas import CancelarCita, ConsultarHistorial, ReservarCita
from citas_api.dominio.errores import CitaNoEncontrada, OperacionNoPermitida, SinDisponibilidad
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

AHORA = datetime(2026, 11, 23, 9)
LUNES = "2026-11-30T10:00:00"


@pytest.fixture
def deps():
    return RepositorioEnMemoria(), NotificadorEspia(), RelojFijo(AHORA)


def test_reserva_notifica(deps):
    repo, espia, reloj = deps
    c = ReservarCita(repo, espia, reloj)("A", "600 111 222", "dermatologia", LUNES)
    assert (c.id, c.profesional.nombre) == (1, "Dr. Pablo Santos")
    assert c.fin == datetime(2026, 11, 30, 10, 30)
    assert espia.enviados == [
        (
            "600111222",
            "Cita confirmada",
            "ReservaSalud: cita de dermatologia el 30/11/2026 a las 10:00"
            " con Dr. Pablo Santos. Ref. 1",
        )
    ]
    assert ConsultarHistorial(repo)("600 111 222") == [c]


def test_segundo_profesional_y_agotados(deps):
    repo, espia, reloj = deps
    reservar = ReservarCita(repo, espia, reloj)
    reservar("A", "600111222", "dermatologia", LUNES)
    assert reservar("B", "600111333", "dermatologia", LUNES).profesional.id == 5
    with pytest.raises(SinDisponibilidad):
        reservar("C", "600111444", "dermatologia", LUNES)
    assert len(espia.enviados) == 2


def test_inexistente(deps):
    with pytest.raises(CitaNoEncontrada):
        CancelarCita(*deps)(999)


@pytest.mark.parametrize(
    ("minutos", "valida"),
    [(1441, True), (1440, True), (1439, False), (-1, False)],
    ids=["24h01", "24h", "23h59", "pasada"],
)
def test_cancelacion_limites(deps, minutos, valida):
    repo, espia, reloj = deps
    cita = ReservarCita(*deps)("A", "600111222", "dermatologia", LUNES)
    reloj.momento = cita.inicio - timedelta(minutes=minutos)
    if valida:
        CancelarCita(*deps)(cita.id)
        assert repo.obtener(cita.id).estado == "cancelada"
        assert espia.enviados[-1][1] == "Cita cancelada"
    else:
        with pytest.raises(OperacionNoPermitida):
            CancelarCita(*deps)(cita.id)
        assert repo.obtener(cita.id).estado == "activa"
        assert len(espia.enviados) == 1
