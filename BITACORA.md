# Bitácora de trabajo con IA

## 21 de diciembre de 2026

Cuando leí el reto, lo primero que me llamó la atención fue el plazo. El cliente llevaba tres días sin ver nuevas radicaciones y faltaban dos para el cierre. ¿Qué podía resolver durante mi turno?

Empecé con [ChatGPT](ia/sesiones/sesion-01-chatgpt.md) usando Astra 6.3 con esfuerzo alto. Antes de que [Codex](ia/sesiones/sesion-02-codex.md) trabajara en el proyecto, le dejé en [AGENTS.md](AGENTS.md) las reglas para proteger los datos de los pacientes. Le pedí que no abriera los anexos originales y que hiciera las pruebas con datos ficticios.

Para revisar el [diagnóstico](DIAGNOSTICO.md), pedí una tabla con los cinco robots. Dos cifras me llamaron la atención. Kardex marcaba 0 % el fin de semana porque no tenía trabajo programado. Autorizaciones marcaba 100 % y aun así tardaba el doble.

Mi [prioridad](TRIAGE.md) era recuperar Radicación sin duplicar envíos. Codex calculó que quedaban 1.030 facturas pendientes. En la cola había 1.030 mensajes. ¿Cómo saber si eran las mismas facturas? Antes de reenviar una sola, revisaría los comprobantes de la EPS.

También pedí un plan corto para la guardia. Si a las tres de la mañana nadie me contesta, sigo investigando, insisto por los canales de escalamiento y mantengo al cliente informado. Que nadie responda no me autoriza a reiniciar el servidor.

## 22 de diciembre de 2026

El primer [mensaje al cliente](CLIENTE.md) sonaba a una explicación para mí. Le pedí a Codex que le escribiera directamente a la coordinadora y dejara la justificación aparte. A las 11:00 aún no sabíamos cuándo volvería el servicio. Sí podía explicarle cómo adelantar la revisión de las cuentas urgentes y comprometerme a escribirle al mediodía.

Le encargué a Codex el [analizador en Python](script.py). Al probarlo encontró que una fila incompleta del CSV detenía el programa y una tabla de colas vacía daba a entender que todo iba bien. Corrigió ambos casos para que el programa indicara qué archivo revisar.

Propuse [recibir alertas](MEJORA.md) sin tocar los robots ni la infraestructura. Codex creó un monitor que revisa los archivos cada 30 segundos. En una prueba, una cola perdió su consumidor. El aviso apareció una vez y solo se repitió cuando la cola se recuperó y volvió a fallar.

## Cómo revisamos la entrega

Yo revisé el diagnóstico, el orden de atención y los mensajes. Codex comprobó los cálculos, los horarios y la extensión de los textos. También propuso avisar de inmediato a Seguridad y corrigió un fallo que dejaba ver datos en el primer error si cambiaban los nombres de los campos.

Pasaron las [16 pruebas del analizador](tests/test_turno.py) y las [6 del monitor](tests/test_monitor.py) con datos ficticios. Me queda repetir los cálculos, revisar los tiempos de la guardia y probar los avisos en mi equipo. También compararé mi ejecución con [SALIDA.txt](SALIDA.txt), que se generó antes de la última corrección.

Para documentar el trabajo usé Codex con GPT-6. El historial no identifica el modelo de cada respuesta anterior. Guardé lo que pude recuperar del chat inicial y [extractos de la revisión](ia/sesiones/sesion-02-codex.md#copia-de-la-revisión) sin adjuntos, enlaces privados ni datos personales.

## Qué haría distinto

Me concentré en que los anexos no llegaran a GitHub. Para entonces ya había compartido el reto con ChatGPT sin ocultar los datos ficticios de los pacientes. El [`.gitignore`](.gitignore) evitó que los archivos se publicaran, pero Codex los leyó y luego le pedí que ejecutara el programa con ellos.

Hoy anonimizaría los datos antes de abrir el chat y usaría los originales solo en mi equipo, fuera del alcance del agente.

También revisaría la identidad de Git antes del primer commit. Cuando vi que cuatro figuraban a nombre de otra persona, pedí corregirlos. Codex [reescribió esa parte del historial](ia/sesiones/sesion-02-codex.md#autoría-de-los-cambios), aunque el reto pedía conservarlo. Los archivos y mensajes quedaron iguales. Debimos ajustar la configuración solo para los commits siguientes.

## Tres reglas

1. Pídele al agente que revise registros sin datos sensibles, compare ejecuciones y te avise si detecta señales de falla. También puede solicitar ejecuciones y proponer mejoras.
2. Mantén los datos de pacientes fuera de su alcance. Nunca dejes que haga cambios en producción por su cuenta.
3. Antes de actuar, revisa el diagnóstico y las pruebas. Confirma que el cambio cumple los requisitos y los estándares de seguridad, que tienes autorización y que sabes cómo revertirlo.
