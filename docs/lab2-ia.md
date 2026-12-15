He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E010


<!--
Si usáis IA: borrad la línea «No he usado IA.» y copiad el bloque de abajo una vez por cada uso,
numerando las entradas (## Entrada 1, ## Entrada 2…). La entrada de ejemplo sin tocar no cuenta.
Los siete campos son obligatorios; si fue solo como tutor o para la ortografía, escribid
«no aplica» en «Código recibido» y en «Evidencia de ejecución».

## Entrada N

- **Herramienta:**
- **Prompt (literal, copiado tal cual):**
- **Código recibido (el fragmento, o la ruta del archivo donde está):**
- **Dónde lo usé (parte, archivo o pregunta):**
- **Propósito (para qué lo necesitaba):**
- **Qué hace (con mis palabras; línea a línea si es corto):**
- **Evidencia de ejecución:**
-->
He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E010

## Entrada 1

- **Herramienta:** ChatGPT.
- **Prompt (literal, copiado tal cual):** Ayudame con la nueva tarea de calidad
- **Código recibido:** No aplica.
- **Dónde lo usé:** Parte A, configuración del repositorio.
- **Propósito:** Entender cómo configurar las reglas de protección de la rama principal.
- **Qué hace:** La protección impide realizar cambios directamente en main y obliga a utilizar Pull Requests.
- **Evidencia de ejecución:** E2 y E2b.

## Entrada 2

- **Herramienta:** ChatGPT.
- **Prompt (literal, copiado tal cual):** tenemos que tener en cuenta el reviwer
- **Código recibido:** No aplica.
- **Dónde lo usé:** Gestión de Pull Requests y revisiones.
- **Propósito:** Conocer cuándo es necesaria la intervención del compañero revisor.
- **Qué hace:** Orientación sobre el proceso de revisión, aprobación y fusión de cambios.
- **Evidencia de ejecución:** Historial de Pull Requests del repositorio.

## Entrada 3

- **Herramienta:** ChatGPT.
- **Prompt (literal, copiado tal cual):** dame el siguiente comando
- **Código recibido:** Comandos de Git, scripts de evidencias, make entorno y make arrancar.
- **Dónde lo usé:** Partes A y B.
- **Propósito:** Agrupar los comandos de preparación del entorno.
- **Qué hace:** Prepara el entorno virtual, instala las dependencias, comprueba la protección de main y arranca los servicios de la aplicación.
- **Evidencia de ejecución:** E1, E2 y E2b.

## Entrada 4

- **Herramienta:** ChatGPT.
- **Prompt (literal, copiado tal cual):** crea un zip adicional para automatizar los comandos
- **Código recibido:** Paquete ReservaSalud-ayuda.zip, generado posteriormente a partir del proyecto original.
- **Dónde lo usé:** Partes B, C, E, F, G, H e I.
- **Propósito:** Agilizar la implementación técnica y agrupar las tareas.
- **Qué hace:** Contiene código, pruebas, configuraciones y scripts que permiten realizar distintas fases del laboratorio de forma ordenada.
- **Evidencia de ejecución:** E3, E5, E6, E7a, E7b, E9, E10a, E10b, E11a, E11b y E14a.

## Entrada 5

- **Herramienta:** ChatGPT.
- **Prompt:** Continuación de la solicitud anterior mediante el paquete ReservaSalud-ayuda.zip.
- **Código recibido:** tests/caracterizacion/.
- **Dónde lo usé:** Parte E.
- **Propósito:** Preparar las pruebas de caracterización antes de modificar la aplicación.
- **Qué hace:** Comprueba el funcionamiento de las reservas, cancelaciones, horarios, historiales y validaciones de los datos.
- **Evidencia de ejecución:** E6. Se superaron 30 pruebas después de la corrección de seguridad.

## Entrada 6

- **Herramienta:** ChatGPT.
- **Prompt:** Continuación de la solicitud del paquete y envío de la captura de las pruebas de caracterización.
- **Código recibido:** tests/caracterizacion/test_seguridad.py y modificación de src/citas_api/servicio_citas.py.
- **Dónde lo usé:** Parte E.
- **Propósito:** Detectar y corregir la vulnerabilidad de inyección SQL.
- **Qué hace:** Reproduce el fallo mediante una prueba y sustituye la construcción insegura de la consulta por una consulta parametrizada.
- **Evidencia de ejecución:** E7a, E7b y E6.

## Entrada 7

- **Herramienta:** ChatGPT.
- **Prompt:** Solicitud del paquete ReservaSalud-ayuda.zip.
- **Código recibido:** docs/evidencias/lab2/E8_revision-ia.md.
- **Dónde lo usé:** Parte F.
- **Propósito:** Obtener una revisión asistida por IA del código original.
- **Qué hace:** Identifica posibles problemas de diseño, seguridad, mantenibilidad y pruebas que requieren una comprobación personal.
- **Evidencia de ejecución:** E8.

## Entrada 8

- **Herramienta:** ChatGPT.
- **Prompt:** Continuación de la solicitud del paquete ReservaSalud-ayuda.zip.
- **Código recibido:** src/citas_api/dominio/, src/citas_api/aplicacion/, src/citas_api/adaptadores/, src/citas_api/api/ y src/citas_api/main.py.
- **Dónde lo usé:** Parte G.
- **Propósito:** Refactorizar el servicio mediante una arquitectura de puertos y adaptadores.
- **Qué hace:** Separa las reglas de negocio, los casos de uso y las dependencias externas para reducir el acoplamiento del código.
- **Evidencia de ejecución:** E9 y PR #10.

## Entrada 9

- **Herramienta:** ChatGPT.
- **Prompt:** Captura de pantalla del error E501 de Ruff durante la refactorización.
- **Código recibido:** Corrección de las dos consultas largas de src/citas_api/adaptadores/repositorio_sql.py.
- **Dónde lo usé:** Parte G.
- **Propósito:** Solucionar el error de longitud de línea detectado por Ruff.
- **Qué hace:** Divide las cadenas SQL en varias líneas sin cambiar el contenido de las consultas.
- **Evidencia de ejecución:** E9 y ejecución correcta de las 30 pruebas de caracterización.

## Entrada 10

- **Herramienta:** ChatGPT.
- **Prompt:** Continuación de la solicitud del paquete ReservaSalud-ayuda.zip.
- **Código recibido:** tests/unit/ y contratos de import-linter en pyproject.toml.
- **Dónde lo usé:** Partes G y H.
- **Propósito:** Comprobar la independencia de las pruebas unitarias y las restricciones de la arquitectura.
- **Qué hace:** Utiliza dobles de prueba para evitar dependencias externas y verifica que las capas respetan las relaciones permitidas.
- **Evidencia de ejecución:** E10a, E10b, E11a y E11b.

## Entrada 11

- **Herramienta:** ChatGPT.
- **Prompt (literal, copiado tal cual):** no encuentro lo de my acound
- **Código recibido:** No aplica.
- **Dónde lo usé:** Parte I, configuración de SonarQube Cloud.
- **Propósito:** Localizar el apartado de generación de tokens de SonarQube.
- **Qué hace:** Orientación para generar el token y almacenarlo como secreto del repositorio sin publicarlo.
- **Evidencia de ejecución:** PR #14 y E13b.

## Entrada 12

- **Herramienta:** ChatGPT.
- **Prompt:** Captura de pantalla del falso positivo detectado por Gitleaks.
- **Código recibido:** Configuración del archivo .gitleaksignore.
- **Dónde lo usé:** Parte I.
- **Propósito:** Resolver la detección incorrecta del identificador público de SonarQube.
- **Qué hace:** Excluye ese hallazgo concreto sin desactivar la detección de secretos reales.
- **Evidencia de ejecución:** PR #14 y E12a.
