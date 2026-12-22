# Bitácora de trabajo con IA

## Preparación local

- Herramienta empleada. ChatGPT para interpretar el reto y Codex como agente con acceso al espacio local para preparar el repositorio.
- Trabajo delegado. Organizar las carpetas, preparar documentos de trabajo, definir exclusiones y redactar la guía de ejecución. En ese momento, el analizador aún estaba pendiente.
- Comprobación del agente. Se revisaron las reglas de exclusión con git check-ignore y rutas de ejemplo. El repositorio se inicializó en main sin un remoto.
- Tratamiento inicial de los datos. El documento compartido con la IA incluía los anexos con datos sintéticos de pacientes sin enmascarar. Ese archivo no se copió al repositorio. Los pasos posteriores con los anexos se detallan en las partes 1 y 4.
- Verificación personal del candidato y decisiones propias pendientes de registrar.

## Parte 1 — Diagnóstico del turno del 19 de octubre de 2026

- Codex redactó `DIAGNOSTICO.md` a partir del análisis previo de los anexos A, B y C en esta conversación. Separó la causa de la caída de los fallos de recuperación y señaló qué hipótesis siguen abiertas.
- El agente verificó con Python la conversión de UTC a Bogotá, los días de la semana, el saldo del lote y la variación de duración de Autorizaciones. El saldo coincide en cantidad con la cola. Falta conciliar los registros individuales.
- Privacidad. En una etapa posterior a la preparación inicial, el agente extrajo los anexos originales en la carpeta local ignorada por Git y los consultó durante el análisis previo. El diagnóstico usa cifras y referencias sin transcribir datos de pacientes. No se incorporaron anexos al control de versiones.
- Quedan pendientes las comprobaciones personales del candidato y el registro de la sesión depurada que apruebe. No se realizaron acciones en producción.

El candidato confirmó que el comportamiento descrito para los cinco robots coincide con su lectura y propuso una tabla de resumen. Codex incorporó la tabla y simplificó la redacción. En Informes internos se precisó que solo se revisaron tres de los 18 mensajes.

## Parte 2 — Priorización y decisiones del turno

- El candidato validó el orden de atención y adoptó como criterio recuperar la operación sin causar otro problema. También confirmó que la falta de respuesta durante la guardia no autoriza intervenir la infraestructura.
- Codex redactó `TRIAGE.md` a partir de esa decisión y del diagnóstico. Propuso los horarios, las condiciones para probar la recuperación y los motivos para detenerla. Los horarios son una propuesta de trabajo para la simulación.
- El agente contrastó los cinco robots con el diagnóstico y comprobó la cobertura de las dos horas. Queda pendiente la revisión del candidato sobre el plan detallado. No se enviaron mensajes ni se ejecutaron acciones en producción.
- A petición del candidato, Codex acortó el texto y conservó el orden de atención, los horarios y los límites de la guardia.

## Parte 3 — Comunicaciones del turno

- Codex preparó tres borradores para la simulación a partir del diagnóstico, el plan del turno y el enunciado de la parte 3. No envió mensajes ni realizó consultas externas.
- El agente propuso pedir una respuesta a las 08:15, actualizar a la coordinadora a las 09:30 y a las 12:00, y revisar los comprobantes antes de radicar a mano. El descuento queda sujeto a revisión comercial.
- El candidato aprobó la versión corregida de los mensajes y pidió publicarla en el repositorio.
- Codex verificó los límites de los tres mensajes (5, 5 y 6 líneas), las tres líneas de justificación y que la confirmación de la ampliación aparezca solo en la actualización de las 11:00 y su justificación.
- El candidato pidió leer los mensajes tal como los recibiría el cliente. Codex ajustó el tono, separó la justificación interna y volvió a comprobar los límites de líneas.

## Parte 4 — Analizador en Python · 22 de diciembre de 2026

- Codex implementó en local los cinco apartados de la consigna en `script.py`, con Python y su biblioteca estándar. Conservó la estructura del proyecto enlazado. La vista previa de la conversación no incluía el detalle del punto 4, así que se usó el enunciado compartido.
- El programa ordena las fechas por robot y compara el último día con los tres primeros programados. El diagnóstico usaba cuatro días como referencia. Para las colas de trabajo cuenta mensajes listos y para las DLQ suma listos y sin confirmar.
- En pruebas con entradas ficticias, una fila incompleta provocó una excepción y una tabla vacía parecía no tener alertas. El agente añadió validaciones para detener el informe e identificar el archivo sin mostrar sus datos.
- Pasaron las 12 pruebas de `unittest` en Python 3.12.14. Incluyen el enmascaramiento de los tres campos, incluso en el primer error. En otra ejecución aislada con cinco robots y siete días ficticios, el programa detectó el aumento del 55 % y excluyó el del 50 % exacto.
- A petición del candidato, Codex renombró el analizador a `script.py` y las pruebas a `tests/test_turno.py`. Las 12 pruebas pasaron con los nuevos nombres.
- A solicitud del candidato, Codex ejecutó `script.py` con los tres anexos locales del entorno de trabajo. El programa terminó con código 0. El agente validó los cinco apartados y las dos líneas enmascaradas y guardó la salida íntegra en `SALIDA.txt`. Tras recibir el resumen de la verificación, el candidato autorizó publicar el informe y la bitácora.

## Parte 5 — Avisos locales del turno · 22 de diciembre de 2026

- El candidato propuso recibir alertas sin modificar los robots ni la infraestructura y mencionó Sentry como ejemplo.
- Codex implementó el modo local `--vigilar`. Propuso revisar cada 30 segundos, agrupar los avisos y usar la terminal para mantener los datos dentro del equipo. No configuró servicios externos.
- El agente verificó las 12 pruebas anteriores y cinco de monitorización. En una ejecución de dos ciclos con entradas ficticias, el segundo aviso identificó la cola que acababa de perder sus consumidores sin repetir las alertas anteriores. Comprobó que Ctrl+C detiene el proceso y que el informe normal con esas entradas coincide byte por byte con el de la parte 4.
- Se verificó la emisión de la señal de terminal en una prueba simulada. El candidato tiene pendiente validar el canal y el intervalo de revisión en su equipo.

## Mis tres reglas para usar IA en un turno de operaciones

1. **Qué delegaría.** Le pediría al agente que recopile y revise únicamente logs sin datos sensibles, compare el historial de ejecuciones y detecte patrones que ayuden a anticipar fallos. También podría solicitar ejecuciones y proponer planes de mejora.
2. **Qué nunca delegaría.** No le daría acceso a datos sensibles ni dejaría que hiciera cambios en producción por su cuenta. Antes de intervenir, revisaría el diagnóstico con el equipo responsable y confirmaría quién está autorizado para actuar.
3. **Qué verificaría antes de pasar a producción.** Comprobaría que el cambio cumpla los requisitos del proceso y los estándares de seguridad, que las pruebas hayan pasado y que exista un plan para revertirlo si falla. Por ejemplo, antes de reanudar la radicación, revisaría los acuses de la EPS para evitar duplicados.
