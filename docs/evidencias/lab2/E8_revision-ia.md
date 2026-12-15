ChatGPT (GPT-6.2) · 2026-12-15 · chat

## Revisión de PR: src/citas_api/servicio_citas.py (versión heredada del ZIP)

| Línea | Principio o regla | Gravedad | Propuesta concreta |
|---|---|---|---|
| 30–38 | DIP: el servicio instancia el motor SQL y configura SMTP; además realiza I/O en el constructor. | Alta | Inyectar un repositorio, un notificador y un reloj; mover la creación del esquema a la composición. |
| 40–65 | SRP: el servicio inicializa el esquema y los datos de referencia además de gestionar citas. | Media | Mover el SQL de inicialización al adaptador de persistencia. |
| 67–119 y 121–141 | SRP: reservar valida, calcula, persiste, compone un SMS y habla con SMTP. | Alta | Separar reglas puras, caso de uso y adaptadores; mantener los mensajes observables. |
| 69–87 y 149–158 | Dependencia de HTTP en reglas de negocio (acoplamiento a FastAPI). | Media | Lanzar excepciones de dominio y traducirlas a HTTP en la API. |
| 15 y 88–91 | DRY: la duración se declara en un diccionario y también se decide con números literales. | Media | Calcular el fin con el valor del diccionario DURACIONES. |
| 80 y 153–155 | Testabilidad: dependencia de la hora real; cancelar lee el reloj dos veces. | Alta | Inyectar un reloj; probar antes, en y después de 24 horas con un reloj fijo. |
| 100–108 | Regla de disponibilidad: compara inicio idéntico en vez de intersección de intervalos. | Alta | Caracterizar el comportamiento y abrir un Issue separado; no corregirlo dentro del refactor. |
| 121–133 y 163–174 | Gestión de recursos y duplicación: SMTP no está protegido por un context manager. | Media | Extraer un notificador SMTP y usar `with smtplib.SMTP(...)` para cerrar la conexión. |
| 112–133 | Consistencia de efectos: la transacción termina antes del envío. Si SMTP falla, puede quedar una reserva persistida sin confirmación. | Alta | Considerar un outbox transaccional y reintentos idempotentes como mejora independiente. |
| 179–184 | CWE-89: se interpola directamente el teléfono en el SQL. | Alta | Usar un literal SQL fijo con un parámetro `:t` y pasar el teléfono por separado. Cubrir con una prueba de regresión. |
| 186–190 | Patrón N+1: una consulta adicional por cada cita del historial. | Media | Considerar un JOIN; la prioridad depende de mediciones y puede ser preferible conservar la implementación durante el refactor. |
| 78–79 | B904: se transforma una excepción sin indicar explícitamente el encadenamiento. | Baja | Usar `except ValueError as exc` y `raise ... from exc`. |

No se ha ejecutado el servicio en esta revisión: los hallazgos son estáticos y deben contrastarse con las pruebas y evidencias propias.
