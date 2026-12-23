# Bitácora de trabajo

## 21 de diciembre de 2026 · Diagnóstico y prioridades

Empecé con [ChatGPT](ia/sesiones/sesion-01-chatgpt.md) para organizar el reto. Antes de trabajar con [Codex](ia/sesiones/sesion-02-codex.md), dejé por escrito las [reglas para proteger los datos de los pacientes](AGENTS.md).

Al revisar la [tabla de los cinco robots](DIAGNOSTICO.md), me preocupó más el 100 % de Autorizaciones que el 0 % de Kardex. Autorizaciones completaba todas las ejecuciones, pero pasó de 22 a 44 minutos por ejecución. Kardex solo trabaja de lunes a viernes.

Decidí [recuperar primero Radicación EPS](TRIAGE.md). Faltaban dos días para el cierre de facturación y, si las cuentas quedaban por fuera, el cliente podía tardar un mes más en cobrar.

Codex calculó que quedaban 1.030 facturas pendientes. Aunque en la cola también había 1.030 mensajes, faltaba confirmar que correspondieran a esas facturas. Para evitar duplicados, propuse revisar los comprobantes de la EPS antes de reenviar cualquier cuenta.

En la guardia de las 03:00, después de 40 minutos sin respuesta, seguiría investigando, insistiría por los canales de escalamiento y mantendría informado al cliente. Que nadie responda no me autoriza a reiniciar el servidor.

## 22 de diciembre de 2026 · Comunicación y herramientas

Pedí separar la justificación interna del [mensaje a la coordinadora](CLIENTE.md). A las 11:00 aún no sabía cuándo volvería el servicio. Le propuse que su equipo revisara las cuentas urgentes sin radicarlas a mano y me comprometí a escribirle al mediodía.

Le encargué a Codex el [analizador en Python](script.py). Al probarlo, detectó que una tabla de colas vacía daba a entender que todo estaba bien. Lo corrigió y ahora el programa indica qué archivo revisar.

Propuse un [sistema de alertas](MEJORA.md) que pudiera usar durante mi turno sin pedir permisos adicionales ni modificar los robots o la infraestructura. Le encargué a Codex desarrollar el [monitor](monitor.py) y crear las [pruebas automatizadas](tests/test_monitor.py).

El monitor revisa los archivos locales cada 30 segundos. En una prueba, una cola perdió su consumidor. El aviso apareció una sola vez y se repitió cuando la cola se recuperó y volvió a fallar.

## Revisión de la entrega

Revisé el diagnóstico, las prioridades y los mensajes. Codex comprobó los cálculos y los horarios, simplificó la [guía de ejecución](INSTRUCCIONES.txt) y revisó los enlaces. En una copia limpia pasaron las [16 pruebas del analizador](tests/test_turno.py) y las [6 del monitor](tests/test_monitor.py) con datos ficticios.

Los [anexos compartidos al inicio](ia/sesiones/sesion-02-codex.md#anexos) incluían datos sintéticos de pacientes sin anonimizar. El analizador los ocultó al generar el [informe](SALIDA.txt).

Pedí corregir el nombre del autor y Codex [reescribió cuatro commits ya publicados](ia/sesiones/sesion-02-codex.md#autoría-de-los-cambios). Debimos conservarlos y ajustar la configuración de Git para los siguientes.

Me queda revisar los cálculos y los tiempos de la guardia, probar los avisos en mi equipo y comparar el resultado con `SALIDA.txt`, que se generó antes de la última corrección.

## Tres reglas

1. Le pediría al agente que revise registros sin datos sensibles, compare ejecuciones, anticipe posibles fallas y proponga mejoras.
2. Mantendría los datos de pacientes fuera del alcance del agente y nunca le permitiría hacer cambios en producción por su cuenta.
3. Antes de intervenir, revisaría el diagnóstico y las pruebas. Confirmaría que el cambio cumple los requisitos de seguridad, que tengo autorización y que sé cómo revertirlo.
