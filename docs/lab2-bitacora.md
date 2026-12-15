# Bitácora del Lab 2 · ReservaSalud

## Sesión 1 (Partes 0 a C)

- Configuración del repositorio y protección de main.
- Python 3.12.3, Git 2.43.0, Docker 29.9.0,
  Docker Compose 5.6.0 y Make 4.3.
- Puesta en marcha de PostgreSQL, Mailpit y la API.
- Comprobación de las reservas y el historial.
- Análisis inicial de SonarQube: 431 líneas de código.
- Complejidad de reservar: 13; cancelar: 5.
- Detección de una vulnerabilidad de inyección SQL.
- Evidencias: E1 a E5.

## Sesión 2 (Partes D a F)

- Ejecución correcta de 29 pruebas de caracterización.
- Corrección de la inyección SQL mediante parámetros.
- Resultado después de la corrección: 30 pruebas
  superadas en 6,99 segundos.
- Incorporación de la revisión asistida por IA.
- Plan ACS y auditoría personal pendientes.
- Evidencias: E6, E7a, E7b y E8.

## Sesión 3 (Partes G y H)

- Refactorización mediante puertos y adaptadores.
- Separación del dominio, aplicación, infraestructura
  y API.
- Corrección de dos errores de longitud de línea de Ruff.
- Las 30 pruebas de caracterización siguen pasando.
- Incorporación de pruebas unitarias con dobles.
- Import-linter: 3 contratos cumplidos y 0 rotos.
- Evidencias: E9, E10a, E10b, E11a y E11b.

## Sesión 4 (Partes I y J)

- Configuración de los gates G0, G1, G2 y G3.
- Resolución de un falso positivo de Gitleaks.
- Eliminación de python-multipart tras el fallo de Trivy.
- Los cuatro controles del pipeline pasan correctamente.
- Comprobación del bloqueo de secretos, imports
  prohibidos y consultas SQL dinámicas.
- Comprobación de la aprobación obligatoria.
- Cierre de los PR temporales sin fusionarlos.
- Evidencias: E12, E13 y E14.
