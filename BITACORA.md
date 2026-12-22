# Bitácora de trabajo con IA

Antes de que Codex empezara a trabajar en el proyecto, le di unas reglas para proteger los datos sensibles. Quedaron por escrito en [AGENTS.md](AGENTS.md) desde el primer commit.

Aunque los datos de los pacientes eran ficticios, le pedí que los tratara como si fueran reales. Debía dejar los anexos originales fuera de su análisis y hacer las pruebas con ejemplos inventados. También le pedí que omitiera nombres, números de documento y diagnósticos en los informes, los mensajes de error y los registros de las sesiones.

Al revisar cómo manejé los archivos, me di cuenta de que me había concentrado en evitar que los anexos terminaran en GitHub. El [`.gitignore`](.gitignore) los dejó fuera de Git, pero el agente seguía teniendo acceso a ellos.

Cuando definí las reglas, ya había compartido el reto con ChatGPT sin ocultar los datos de los pacientes. Más adelante, Codex leyó los anexos y le pedí que ejecutara el analizador con ellos. Hoy prepararía una copia anonimizada antes de abrir el chat y trabajaría yo mismo con los originales fuera del alcance del agente.

## Cómo me apoyé en la IA

Usé [ChatGPT](ia/sesiones/sesion-01-chatgpt.md) con **Astra 6.3 con esfuerzo alto** para entender el caso. Después trabajé con [Codex](ia/sesiones/sesion-02-codex.md) en el repositorio. Le fui pidiendo una cosa a la vez para revisar cada entrega antes de seguir.

Para documentar el trabajo usé Codex con **GPT-6**. El historial no indica qué modelo se usó en cada intervención anterior. Del chat inicial solo pude recuperar algunos fragmentos. Las copias que guardé aquí omiten los adjuntos, los enlaces privados y los datos personales.

## 21 de diciembre de 2026 · Por dónde empezaría el turno

El [diagnóstico](DIAGNOSTICO.md) de los cinco robots coincidía con mi lectura de los anexos. Propuse resumirlo en una tabla porque un porcentaje por sí solo podía confundir. Por ejemplo, Kardex aparecía con un 0 % el fin de semana. Al revisar su horario, todo cuadraba. Solo trabaja de lunes a viernes y cumplió las cinco ejecuciones previstas.

Codex comprobó los horarios y las cifras con Python. De las 1.842 facturas del lote, el robot reportó 812 radicadas. Quedaban 1.030, justo la cantidad de mensajes en la cola. ¿Eran las mismas facturas? Para saberlo y evitar envíos duplicados, revisaría los comprobantes de la EPS antes de reenviar una sola cuenta.

Por la cercanía del cierre, estuve de acuerdo en [atender primero Radicación](TRIAGE.md). Codex propuso cómo distribuir las dos primeras horas y le pedí que acortara el plan para poder consultarlo durante la guardia. Si nadie me contesta, puedo seguir investigando, insistir por los canales de escalamiento y mantener informado al cliente. Eso no me autoriza a reiniciar un servidor por mi cuenta.

## 22 de diciembre de 2026 · Del mensaje al cliente a las alertas del turno

Al leer el primer borrador sentí que la IA me estaba explicando el problema a mí. Le pedí que escribiera directamente a la coordinadora y dejara la justificación aparte.

Aprobé la [versión corregida](CLIENTE.md) porque le daba al equipo algo útil que hacer mientras esperaba. Podían revisar los comprobantes y marcar las cuentas urgentes sin arriesgarse a duplicar envíos. A las 11:00 seguíamos sin saber cuándo volvería el servicio, así que ofrecí darles noticias a las 12:00.

Al releer los mensajes, todavía me sonaban demasiado formales. Le pedí a Codex un tono más directo. En la respuesta de las 11:00 pusimos primero la noticia que esperaba la coordinadora y después explicamos cómo podían ayudar las dos personas de su equipo.

Codex revisó la extensión de los tres mensajes y qué información estaba confirmada a cada hora. Los mensajes eran parte de la simulación y no se enviaron.

### Qué pasó al probar el analizador

Le pedí a Codex que escribiera [el analizador en Python](script.py) y lo probara con datos ficticios. Una de las [pruebas](tests/test_turno.py) mostró un problema fácil de pasar por alto. Si la tabla de colas venía vacía, el informe daba a entender que todo estaba bien. También fallaba al leer una fila incompleta del CSV. Codex corrigió ambos casos. Ahora el programa se detiene e indica qué archivo revisar sin mostrar su contenido.

Pasaron las 12 pruebas del analizador, incluida la que comprueba que los datos del paciente queden ocultos aunque aparezcan en el primer error. Cuando le pedí ejecutar el programa con los anexos, Codex verificó los cinco apartados y las dos líneas con datos ocultos en [SALIDA.txt](SALIDA.txt). Con ese resultado autoricé publicar el informe.

### Cómo me enteraría de una nueva falla

Propuse [recibir alertas](MEJORA.md) sin tocar los robots ni la infraestructura. Mencioné Sentry como ejemplo. Codex preparó una opción local que revisa los archivos cada 30 segundos y me avisa en la terminal. Si los archivos dejan de actualizarse, tampoco veré incidentes nuevos.

Las cinco pruebas del monitor también pasaron. Una simuló que una cola se quedaba sin consumidores. El aviso apareció una vez y solo volvió a aparecer cuando la cola se recuperó y falló de nuevo.

Me queda repetir los cálculos por mi cuenta, revisar los tiempos del plan de guardia y probar el sonido y el intervalo de los avisos en mi equipo.

## Tres reglas

1. **Dale una tarea concreta.** Pídele que recopile y revise registros sin datos sensibles, compare ejecuciones anteriores y te avise si detecta señales de un posible fallo. También puede solicitar una ejecución o proponer una mejora.
2. **Limita su acceso.** Mantén los datos de los pacientes fuera de su alcance y nunca dejes que haga cambios en producción por su cuenta.
3. **Verifica antes de actuar.** Revisa el diagnóstico con el equipo responsable. Confirma que el cambio cumple los requisitos y los estándares de seguridad, que pasó las pruebas y que tienes autorización. Antes de aplicarlo, asegúrate de saber cómo revertirlo si falla.
