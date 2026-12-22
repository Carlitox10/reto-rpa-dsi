# Bitácora de trabajo con IA

## Preparación local

- Herramienta empleada. ChatGPT para interpretar el reto y Codex como agente con acceso al espacio local para preparar el repositorio.
- Trabajo delegado. Organizar las carpetas, preparar documentos de trabajo, definir exclusiones y redactar la guía de ejecución. El analizador sigue pendiente.
- Comprobación del agente. Se revisaron las reglas de exclusión con git check-ignore y rutas de ejemplo. El repositorio se inicializó en main sin un remoto.
- Tratamiento inicial de los datos. El documento compartido con la IA incluía los anexos con datos sintéticos de pacientes sin enmascarar. Ese archivo no se copió al repositorio. Para las siguientes etapas se usarán ejemplos ficticios o muestras previamente anonimizadas.
- Verificación personal del candidato y decisiones propias pendientes de registrar.

## Registro de cada etapa

Repite este apartado por cada tarea y sustituye las indicaciones con hechos comprobables.

- Fecha, herramienta, modalidad y referencia a la sesión revisada.
- Qué delegué y cómo dividí el trabajo.
- Cómo comprobé el resultado y qué evidencia obtuve.
- Qué salió mal, cómo lo detecté y cómo lo corregí, si ocurrió.
- Qué decidí personalmente y qué quedó fuera por tiempo.
- Cómo protegí la información antes de compartirla.

## Tres reglas

1. [Qué delegaría a un agente.]
2. [Qué nunca delegaría.]
3. [Qué verificaría antes de actuar en producción.]

## Parte 1 — Diagnóstico del turno del 19 de octubre de 2026

- Codex redactó `DIAGNOSTICO.md` a partir del análisis previo de los anexos A, B y C en esta conversación. Separó la causa de la caída de los fallos de recuperación y señaló qué hipótesis siguen abiertas.
- El agente verificó con Python la conversión de UTC a Bogotá, los días de la semana, el saldo del lote y la variación de duración de Autorizaciones. El saldo coincide en cantidad con la cola. Falta conciliar los registros individuales.
- Privacidad. En una etapa posterior a la preparación inicial, el agente extrajo los anexos originales en la carpeta local ignorada por Git y los consultó durante el análisis previo. El diagnóstico usa cifras y referencias sin transcribir datos de pacientes. No se incorporaron anexos al control de versiones.
- Quedan pendientes la revisión del candidato, sus propias comprobaciones y el registro de la sesión depurada que apruebe. No se realizaron acciones en producción.

El candidato confirmó que el comportamiento descrito para los cinco robots coincide con su lectura y propuso una tabla de resumen. Codex incorporó la tabla y simplificó la redacción. En Informes internos se precisó que solo se revisaron tres de los 18 mensajes.

## Parte 2 — Priorización y decisiones del turno

- El candidato validó el orden de atención y adoptó como criterio recuperar la operación sin causar otro problema. También confirmó que la falta de respuesta durante la guardia no autoriza intervenir la infraestructura.
- Codex redactó `TRIAGE.md` a partir de esa decisión y del diagnóstico. Propuso los horarios, las condiciones para probar la recuperación y los motivos para detenerla. Los horarios son una propuesta de trabajo para la simulación.
- El agente contrastó los cinco robots con el diagnóstico y comprobó la cobertura de las dos horas. Queda pendiente la revisión del candidato sobre el plan detallado. No se enviaron mensajes ni se ejecutaron acciones en producción.

- A petición del candidato, Codex acortó el texto y conservó el orden de atención, los horarios y los límites de la guardia.

## Parte 3 — Comunicaciones del turno

- Codex preparó tres borradores para la simulación a partir del diagnóstico, el plan del turno y el enunciado de la parte 3. No envió mensajes ni realizó consultas externas.
- El agente propuso pedir una respuesta a las 08:15, actualizar a la coordinadora a las 09:30 y a las 12:00, y revisar los comprobantes antes de radicar a mano. El descuento queda sujeto a revisión comercial.
- Queda pendiente que el candidato revise los horarios y decida si mantiene la propuesta de las 11:00.
- Codex verificó los límites de los tres mensajes (5, 5 y 6 líneas), las tres líneas de justificación y que la confirmación de la ampliación aparezca solo en la actualización de las 11:00 y su justificación.
- El candidato pidió leer los mensajes tal como los recibiría el cliente. Codex ajustó el tono, separó la justificación interna y volvió a comprobar los límites de líneas.
