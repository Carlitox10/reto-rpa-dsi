# Sesión 2 · Desarrollo con Codex

**21 y 22 de diciembre de 2026 · Resumen de la sesión**

Definí los criterios de atención, revisé las propuestas de Codex y propuse incorporar alertas al turno.

## Diagnóstico

Le pedí a Codex que analizara los logs de Radicación EPS y los comparara con el historial de ejecuciones y las colas. El servidor agotó la memoria y cerró el proceso. Los errores de conexión aparecieron después, durante los intentos de reinicio.

Con esos resultados, solicité una [tabla de diagnóstico](../../DIAGNOSTICO.md) con el estado de los cinco robots. Al revisarla confirmé que Kardex no tenía trabajo programado el fin de semana y que Autorizaciones tardaba el doble pese a completar todas sus ejecuciones.

## Priorización del turno

Delegué en Codex la elaboración del [plan de atención de las primeras dos horas](../../TRIAGE.md) a partir del diagnóstico, el nivel de servicio y el impacto en cada cliente.

Prioricé Radicación EPS por la cercanía del cierre. Antes de reenviar las 1.030 facturas pendientes, verificaría los comprobantes para evitar duplicados. Durante la guardia seguiría investigando y escalando el incidente sin intervenir en la infraestructura por mi cuenta.

## Comunicación y aprobación

Le pedí a Codex que redactara el aviso a la Dirección de Operaciones de Producto y las dos respuestas a la coordinadora de facturación. Al revisar los borradores, pedí separar la justificación interna y explicar cómo revisar las cuentas urgentes sin radicarlas dos veces.

Aprobé los [tres mensajes corregidos](../../CLIENTE.md) para la simulación (commit `8106d8a`).

## Desarrollo y pruebas

Encargué a Codex el [analizador en Python](../../script.py) y el [informe de cinco apartados](../../SALIDA.txt). A partir de las pruebas, Codex ajustó el programa para advertir si la tabla de colas está vacía y evitar que el primer error muestre datos sensibles.

Propuse [recibir alertas](../../MEJORA.md) sin modificar los robots ni la infraestructura. Codex desarrolló un [monitor local](../../monitor.py) que revisa los archivos cada 30 segundos. En la prueba de una cola sin consumidores, el aviso solo se repitió tras una recuperación y una nueva caída.

Codex ejecutó con datos ficticios las [16 pruebas del analizador](../../tests/test_turno.py) y las [6 del monitor](../../tests/test_monitor.py). Las 22 pasaron.

## Anexos

Los originales quedaron fuera de Git. Codex los leyó y ejecutó el analizador con ellos pese a las [reglas de acceso](../../AGENTS.md). El informe ocultó los datos de pacientes. En futuras revisiones usaría una copia anonimizada desde el inicio.

## Autoría de los cambios

Al corregir el nombre del autor, Codex reescribió cuatro commits publicados. Verificó que los archivos y los mensajes se conservaran. El cambio de identidad debió aplicarse solo a los commits siguientes.

---

Para documentar el trabajo usé Codex con GPT-6. El historial no identifica el modelo de cada intervención anterior. Por privacidad, omití los adjuntos, los datos de pacientes y los enlaces privados.

[Volver a la bitácora](../../BITACORA.md)
