class ErrorDeDominio(Exception):
    """Base de los errores de negocio."""


class DatosNoValidos(ErrorDeDominio):
    """Solicitud no válida."""


class SinDisponibilidad(ErrorDeDominio):
    """No hay profesionales disponibles."""


class CitaNoEncontrada(ErrorDeDominio):
    """No existe la cita."""


class OperacionNoPermitida(ErrorDeDominio):
    """La operación no se puede realizar en el estado actual."""
