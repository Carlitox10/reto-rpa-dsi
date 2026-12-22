# Bitácora de trabajo con IA

## Herramientas y modelos

- [ChatGPT · Análisis del reto](ia/sesiones/sesion-01-chatgpt.md). Usé **Astra 6.3 con esfuerzo alto** para entender el caso y organizar el trabajo antes de programar.
- [Codex · Trabajo en el repositorio](ia/sesiones/sesion-02-codex.md). Le di acceso al proyecto para preparar documentos, escribir el analizador y ejecutar pruebas. La sesión de documentación usa **GPT-6**. El historial no identifica el modelo de cada sesión anterior.

Los registros incluyen fragmentos de las conversaciones y referencias a los cambios en Git. La copia disponible del chat inicial está incompleta. Omití los adjuntos, los enlaces privados y los datos personales.

## Preparación y manejo de los datos

Pedí trabajar en local, dejar los anexos fuera de Git y definir [qué podía hacer el agente](AGENTS.md). El proyecto empezó sin conexión a GitHub. Codex comprobó las exclusiones con `git check-ignore`.

**Compartí el documento antes de ocultar los datos sintéticos de pacientes.** Más adelante, Codex también leyó los originales en la carpeta local y ejecutó el analizador con ellos. El `.gitignore` evitó que se publicaran los archivos, pero el agente podía leerlos. Hoy prepararía una copia anonimizada antes de abrir el chat y mantendría los originales fuera del alcance del agente.

## Cómo trabajé cada parte en diciembre de 2026

### 1. Diagnóstico · 21 de diciembre

Al revisar el [diagnóstico](DIAGNOSTICO.md), confirmé que lo descrito para los cinco robots coincidía con mi lectura. Propuse resumirlo en una tabla. En Informes internos solo había evidencia de la plantilla faltante en 3 de los 18 mensajes.

Codex comprobó con Python el calendario, la conversión de UTC a hora de Colombia, la duración de Autorizaciones y el saldo del lote. De 1.842 facturas se radicaron 812. Las 1.030 restantes coinciden en cantidad con la cola. Para saber cuáles reenviar, primero contrastaría cada factura con los comprobantes de la EPS.

### 2. Prioridades · 21 de diciembre

Validé el [orden de atención](TRIAGE.md) y pedí un plan más corto. Mi prioridad era recuperar Radicación sin duplicar envíos. Aunque nadie contestara durante la guardia, seguiría escalando el caso sin intervenir la infraestructura por mi cuenta.

Codex propuso los horarios, revisó que el plan cubriera los cinco robots y las dos primeras horas, y dejó por escrito cuándo suspender una prueba de recuperación.

### 3. Mensajes · 22 de diciembre

Al leer el primer borrador sentí que la IA me explicaba el caso a mí. Le pedí que escribiera directamente a la coordinadora y dejara la justificación para el equipo. Aprobé la [versión corregida](CLIENTE.md). A las 11:00 ya se podía confirmar la ampliación de memoria, pero aún faltaba la hora. Por eso el mensaje promete una actualización a las 12:00 sin comprometer una hora de solución.

Codex contó 5, 6 y 6 líneas en los mensajes finales, más 3 de justificación. También verificó que la confirmación de la ampliación apareciera solo a partir de las 11:00. Los mensajes eran parte del ejercicio y no se enviaron.

### 4. Analizador · 22 de diciembre

Le pedí a Codex un analizador en Python y elegí los nombres [script.py](script.py) y [tests/test_turno.py](tests/test_turno.py). El programa usa la biblioteca estándar. Compara el último día con los tres primeros días programados. El diagnóstico toma como referencia los cuatro días previos al aumento de duración. Para las colas de trabajo, el programa cuenta los mensajes listos y para las de errores suma también los que están sin confirmar.

Al probar entradas ficticias, Codex encontró dos fallos. Una fila incompleta del CSV provocaba una excepción y una tabla de colas vacía parecía indicar que todo iba bien. Corrigió ambos casos para detener el informe e indicar qué archivo revisar sin mostrar su contenido.

Pasaron las 12 pruebas del analizador, incluida la que oculta los tres campos de paciente incluso en el primer error. En otra prueba, el agente confirmó que un aumento del 55 % genera una alerta y uno del 50 % exacto queda fuera. Le pedí ejecutar el programa con los anexos locales. Terminó con código 0 y Codex verificó los cinco apartados y las dos líneas enmascaradas de [SALIDA.txt](SALIDA.txt). Con ese resumen autoricé publicar el informe.

### 5. Alertas · 22 de diciembre

Propuse recibir avisos durante el turno sin tocar los robots ni la infraestructura. Mencioné Sentry como ejemplo. Codex agregó [avisos en la terminal](MEJORA.md) con `--vigilar` y un intervalo de 30 segundos. Los datos se quedan en el equipo.

Pasaron las 12 pruebas del analizador y las 5 del monitor. En dos revisiones con datos ficticios, el segundo aviso señaló únicamente la cola que acababa de perder sus consumidores. Codex también comprobó la salida con Ctrl+C, simuló el aviso sonoro y verificó que el informe normal siguiera siendo idéntico con las mismas entradas.

**Qué me falta comprobar personalmente.** Repetir los cálculos del diagnóstico, revisar los tiempos del plan de guardia y probar en mi equipo si se oye el aviso y si el intervalo de 30 segundos me sirve durante el turno.

## Tres reglas

1. **Qué delegaría.** Le pediría al agente que recopile y revise únicamente logs sin datos sensibles, compare el historial de ejecuciones y detecte patrones que ayuden a anticipar fallos. También podría solicitar ejecuciones y proponer planes de mejora.
2. **Qué nunca delegaría.** No le daría acceso a datos sensibles ni dejaría que hiciera cambios en producción por su cuenta. Antes de intervenir, revisaría el diagnóstico con el equipo responsable y confirmaría quién está autorizado para actuar.
3. **Qué verificaría antes de pasar a producción.** Comprobaría que el cambio cumpla los requisitos del proceso y los estándares de seguridad, que las pruebas hayan pasado y que exista un plan para revertirlo si falla. Por ejemplo, antes de reanudar la radicación, revisaría los acuses de la EPS para evitar duplicados.
