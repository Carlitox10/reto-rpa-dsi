# Priorización y decisiones del turno

**Mi prioridad es recuperar la operación del cliente sin generar un problema adicional.** El lunes 19 de octubre de 2026 empezaría por Radicación EPS. El cierre es el miércoles 21 y, al corte de las 07:20 en Colombia, nadie estaba procesando las facturas pendientes.

## Orden de atención

Parto del nivel contratado y reviso qué está perdiendo el cliente y cuánto tiempo tiene para reaccionar. Para este turno usaría **P1** si la operación está detenida y hay un plazo crítico, **P2** si ya hay rechazos o demoras importantes y **P3** si el impacto está acotado. Propongo estas prioridades a partir del [diagnóstico](DIAGNOSTICO.md). Los tiempos del plan son orientativos.

| Orden | Robot | Nivel contratado | Prioridad | Motivo |
|---|---|---|---|---|
| 1 | Radicación EPS | Elite | P1 | Tres ejecuciones fallidas, 1.030 mensajes en espera y ningún consumidor. Perder el cierre podría retrasar el cobro un mes. |
| 2 | Facturación electrónica | Critical | P2 | Hay 3.200 mensajes rechazados por NIT inválido para un mismo cliente. La cola de trabajo sigue activa, pero esos rechazos requieren corregir el origen del problema. |
| 3 | Autorizaciones | Elite | P2 | El tiempo promedio pasó de 22 a 44 minutos. Hay 268 mensajes listos y el más antiguo lleva 72 minutos en espera. Los dos consumidores siguen activos. |
| 4 | Informes internos | Standard | P3 | Fallaron cinco de siete ejecuciones. Los tres mensajes revisados apuntan a una plantilla ausente. Confirmaría si alguna entrega urgente depende del informe. |
| — | Kardex medicamentos | Standard | Sin incidente | Cumplió las cinco ejecuciones previstas. El sábado y el domingo no tenía trabajo programado. |

Entre los dos P2 atendería primero Facturación porque ya hay rechazos confirmados. Vigilaría Autorizaciones desde el inicio. Si deja de procesar o la espera amenaza un plazo crítico, revisaría su prioridad de inmediato.

**En paralelo**, reportaría a Seguridad la presencia de datos de pacientes en el registro de depuración. Indicaría dónde aparecen para que el equipo revise los accesos y limite la exposición, sin copiar esos datos al ticket.

## Primeras dos horas, de 07:30 a 09:30 en Colombia

| Hora | Qué haría | Qué comprobaría y cuándo escalaría |
|---|---|---|
| 07:30–07:40 | Abriría el P1, alertaría a la Dirección de Operaciones de Producto y consultaría el estado actual de Radicación. | Compararía la cola, los consumidores y la última radicación confirmada con el corte de las 07:20. Si el robot sigue detenido, pediría apoyo inmediato de infraestructura. |
| 07:40–07:50 | Revisaría las métricas de memoria y conexión. Abriría un ticket al RPA Developer con la secuencia del fallo y los cinco intentos de recuperación. | Pediría revisar el consumo por lote y el manejo de reintentos. A las 07:50 concretaría con la Dirección quién puede intervenir y qué condiciones se necesitan para reanudar. |
| 07:50–08:00 | Confirmaría con facturación la hora límite del cierre. A las 08:00 informaría a la coordinadora del impacto comprobado y acordaría la siguiente actualización. | Si aún no hay responsable de la recuperación, insistiría por la vía de escalamiento prevista. Evitaría prometer una hora de solución. |
| 08:00–08:30 | Con facturación, cruzaría las 812 radicaciones registradas por el robot con los acuses del portal y los mensajes pendientes. | Separaría las facturas confirmadas, las pendientes y las dudosas. Si faltan acuses, pediría validación a facturación antes de reenviar esos casos. |
| 08:30–09:00 | Si la Dirección autoriza la recuperación, la memoria está estable y la base responde, coordinaría una prueba con un lote pequeño de pendientes verificados. | Comprobaría los acuses, el descenso de la cola y el consumo de memoria. Ante duplicados, nuevas desconexiones o memoria en aumento sostenido, detendría la prueba y avisaría a la Dirección y al desarrollador. |
| 09:00–09:30 | Actualizaría los tickets y al cliente con el avance real, los obstáculos y la próxima revisión. | Si sigue el bloqueo o el ritmo de radicación pone en riesgo el cierre, pediría a la Dirección una decisión sobre la contingencia autorizada. Mantendría abierto el P1. |

Si la prueba da un acuse único por factura y la memoria se mantiene estable, continuaría por lotes con el equipo autorizado. Si falta alguna condición para empezar, mantendría el escalamiento y pediría evaluar la contingencia de inmediato.

Mientras se atiende el P1, pediría al responsable de facturación validar el NIT de origen, a infraestructura comparar la entrada y salida de Autorizaciones y al responsable de informes revisar la plantilla `resumen_v2`. Si alguno confirma un impacto mayor, ajustaría el orden sin esperar a las 09:30.

## Acciones que descartaría

- **Reenviar el lote completo.** De las 1.842 facturas, el robot ya reportó 812 radicadas. Que el saldo coincida con los 1.030 mensajes en cola no garantiza que sean las mismas facturas.
- **Vaciar las colas o devolver los 3.200 rechazos sin corregir el NIT.** Podría perder trabajo pendiente o repetir el mismo error.
- **Reiniciar la instancia, el broker o la base por mi cuenta.** Otros robots podrían depender de esos servicios. Coordinaría cualquier intervención con la Dirección de Operaciones de Producto.
- **Modificar el código en producción.** Documentaría el fallo en un ticket para que el RPA Developer revise y pruebe el cambio.

## Guardia de las 03:00

El robot Elite sigue detenido, el procedimiento alternativo falló y los tres niveles de escalamiento llevan 40 minutos sin responder. Faltan dos días para el cierre.

**Qué haría ahora.** Mantendría activo el P1 y volvería a llamar por los canales oficiales. Si el plan de guardia incluye un suplente, lo contactaría de inmediato. Mientras gestiono el escalamiento, puedo investigar, recopilar evidencia, validar los pendientes y mantener informado al cliente. Consultaría las métricas en modo de solo lectura y dejaría fijada la hora del próximo reporte, aunque no haya novedades.

**Hasta dónde llegaría.** Que nadie responda durante una emergencia no significa que tenga autorización para intervenir la infraestructura por mi cuenta. Tampoco repetiría a ciegas el procedimiento que falló ni iniciaría una radicación manual sin coordinar cómo evitar duplicados cuando vuelva el robot.

**Qué dejaría registrado.** Anotaría la hora y zona horaria de cada intento de contacto, el canal, el nivel contactado y la respuesta o falta de ella. Incluiría el resultado del procedimiento alternativo, el último acuse confirmado, los pendientes, el riesgo para el cierre, lo comunicado al cliente y la decisión que sigue pendiente. Mantendría el seguimiento hasta que otro responsable confirme que recibe el caso.
