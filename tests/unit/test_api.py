from datetime import datetime

from fastapi.testclient import TestClient

from citas_api.api.app import Dependencias, crear_app
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria


def test_traduccion_http():
    deps = Dependencias(
        RepositorioEnMemoria(), NotificadorEspia(), RelojFijo(datetime(2026, 11, 23))
    )
    with TestClient(crear_app(deps)) as cliente:
        r = cliente.delete("/citas/999")
        assert r.status_code == 404
        assert r.json() == {"detail": "La cita no existe"}
        r = cliente.post(
            "/citas",
            json={
                "paciente": "A",
                "telefono": "600111222",
                "especialidad": "otra",
                "inicio": "2026-11-30T10:00:00",
            },
        )
        assert r.status_code == 422
        assert r.json() == {"detail": "Especialidad desconocida"}
