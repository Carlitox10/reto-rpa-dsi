# Reglas de trabajo para el reto de RPA Operations Analyst

## Contexto del desarrollo

Este proyecto simula el turno de un analista que supervisa cinco robots en clínicas. El lunes 19 de octubre de 2026, Radicación EPS está detenida y hay 1.030 mensajes en espera. El cliente cierra la facturación el miércoles 21. La prioridad es recuperar la operación sin duplicar facturas. Por eso, el plan debe incluir la revisión de los comprobantes de la EPS antes de reenviar cualquier cuenta.

- [DIAGNOSTICO.md](DIAGNOSTICO.md) explica qué pasó con cada robot. [TRIAGE.md](TRIAGE.md) define a quién atender primero y cuándo escalar el caso. [CLIENTE.md](CLIENTE.md) recoge los mensajes del turno. Al redactarlos, usa solo lo que se sabía a la hora de cada mensaje.
- [script.py](script.py) analiza el registro de eventos, el historial de ejecuciones y las colas de RabbitMQ. Genera un informe de cinco apartados y oculta los datos de pacientes. [SALIDA.txt](SALIDA.txt) conserva la salida revisada.
- Con `--vigilar`, [monitor.py](monitor.py) revisa los archivos locales cada 30 segundos y avisa en la terminal cuando detecta una novedad. Los avisos dependen de que los archivos se actualicen. [MEJORA.md](MEJORA.md) explica cómo funciona esta mejora.
- Para comprobar el analizador y el monitor con datos ficticios, ejecuta `python3 -X utf8 -m unittest discover -s tests -v` desde la raíz del proyecto. Las pruebas funcionan sin los anexos originales.

## Alcance y autonomía

- El candidato dirige el análisis, valida las conclusiones y debe poder defender y modificar cada entrega en vivo.
- Trabaja en local y solo en la etapa solicitada. Explica los cambios y cómo verificarlos. Espera la validación del candidato antes de pasar a la siguiente parte.
- No configures servicios externos, publiques el repositorio, envíes mensajes ni actúes en producción. Los mensajes de CLIENTE.md son borradores de una simulación.
- No alteres archivos del candidato ajenos a la tarea. Si existe trabajo previo, consérvalo y revisa las diferencias antes de integrarlo.

## Datos y evidencias

- Trata los datos sintéticos como reales. No abras, copies ni envíes el correo, los anexos originales, anexos/, privado/ ni conversaciones sin depurar. El archivo .gitignore solo controla Git.
- Usa ejemplos ficticios aislados para las pruebas. Si necesitas ejemplos de entrada, pide al candidato una muestra ya anonimizada. La ejecución con originales y la revisión de su salida corresponden al candidato en su equipo.
- No reproduzcas nombres, documentos ni diagnósticos completos en salidas, errores, pruebas publicadas, mensajes de commit o sesiones. No imprimas líneas crudas ante errores de lectura.
- Conserva los registros de IA que el candidato haya revisado en ia/sesiones/sesion-NN-tema.md. Indica las omisiones por privacidad. No inventes conversaciones, pruebas, consultas ni decisiones.

## Criterios del reto

- Distingue evidencia, hipótesis y datos faltantes. Identifica la fuente, la fecha y la zona horaria. No deduzcas la zona de un anexo si no está indicada.
- En la simulación, los cambios de código del bot requieren ticket al RPA Developer. Coordina cualquier reinicio o cambio de infraestructura con la Dirección de Operaciones de Producto.
- Para la parte 4 usa Python 3 y solo su biblioteca estándar. Mantén funciones pequeñas y un único punto de entrada en script.py. Prueba con unittest al menos tres casos, incluido uno que descarte fugas de los tres campos de paciente.
- Al implementar, cubre los cinco resultados del enunciado. Distingue registros visibles y omitidos, días sin ejecución prevista, colas de trabajo y colas de errores. Respeta los umbrales estrictos.
- Respeta los máximos de 10 líneas para README.md y 20 para MEJORA.md. Los tres mensajes de CLIENTE.md admiten 8, 8 y 15 líneas, con otras 3 de justificación para el último. Implementa una única mejora adicional.
- Mantén BITACORA.md durante el trabajo. Separa las acciones del agente de las comprobaciones y decisiones personales del candidato.

## Control de versiones

- Antes de editar, revisa git status. Añade archivos por nombre y revisa git diff --cached antes de confirmar. Nunca fuerces la inclusión de un archivo ignorado.
- Haz un commit por cada cambio significativo. No atribuyas trabajo automático al candidato.
- **Todo commit que hagas como agente debe comenzar con el prefijo exacto `[agente]` seguido de un espacio.** En la primera línea del mensaje explica **qué cambió y por qué**. Esta regla también se aplica a las pruebas y la documentación.
  - Puedes usar el formato `[agente] <cambio concreto> para <motivo>`.
  - Un ejemplo válido es `[agente] Excluye los días sin ejecución programada para evitar falsas alarmas en el tablero`.
- No reescribas la historia, no descartes cambios locales y no publiques en un remoto. Detente si detectas información sensible en el historial y avisa al candidato sin repetir los datos.
- Informa qué verificaste, qué resultado obtuviste y qué queda pendiente. Una ejecución con cero pruebas no valida la solución.
