# Bitácora de trabajo con IA

Antes de que Codex tocara el proyecto, dejé en [AGENTS.md](AGENTS.md) las reglas para cuidar los datos de los pacientes. Le pedí que tratara los datos ficticios como reales, que no abriera los anexos originales y que hiciera las pruebas con ejemplos inventados.

Para entonces ya había compartido el reto con ChatGPT sin ocultar esos datos. El [`.gitignore`](.gitignore) evitó que los anexos llegaran a GitHub, pero Codex los leyó durante el análisis. Más adelante, yo mismo le pedí que ejecutara el analizador con ellos.

Hoy prepararía una copia anonimizada antes de abrir el chat y probaría el programa con los originales por mi cuenta.

## 21 de diciembre de 2026 · Qué atender primero

Usé [ChatGPT](ia/sesiones/sesion-01-chatgpt.md) con Astra 6.3 y esfuerzo alto para entender el caso. Luego trabajé por partes con [Codex](ia/sesiones/sesion-02-codex.md) en el repositorio.

El [diagnóstico](DIAGNOSTICO.md) coincidía con mi lectura de los anexos. Pedí una tabla para ver de un vistazo qué pasaba con cada robot. Kardex, por ejemplo, marcaba 0 % el fin de semana porque solo trabaja de lunes a viernes.

Faltaban dos días para el cierre y mi [prioridad](TRIAGE.md) era recuperar Radicación sin duplicar envíos. Codex comprobó que, de las 1.842 facturas del lote, quedaban 1.030 pendientes. La cifra coincidía con los mensajes en la cola. Para saber si eran las mismas facturas, revisaría los comprobantes de la EPS antes de reenviar cualquiera de ellas.

Revisé el orden de atención y pedí un plan corto para la guardia. Si nadie me responde, sigo investigando, insisto por los canales de escalamiento y mantengo al cliente al tanto. Eso no me autoriza a reiniciar el servidor por mi cuenta.

Al revisar Git vi que cuatro commits figuraban a nombre de otra persona. Pedí corregirlos y Codex [reescribió esa parte del historial](ia/sesiones/sesion-02-codex.md#autoría-de-los-cambios), aunque el reto pedía conservarlo. Los archivos y mensajes quedaron iguales. Debimos cambiar la configuración solo para los commits siguientes.

## 22 de diciembre de 2026 · Qué corregí y qué probó Codex

El primer borrador me explicaba el problema a mí. Pedí un [mensaje para la coordinadora](CLIENTE.md) y la justificación aparte. En la simulación de las 11:00 ya sabíamos que ampliarían la memoria, pero seguíamos sin saber cuándo volvería el servicio. Lo que sí podía prometerle era que volvería a escribirle a las 12:00.

Le encargué a Codex el [analizador en Python](script.py). Al probarlo, detectó que una tabla de colas vacía daba la impresión de que todo iba bien y que una fila incompleta del CSV interrumpía el programa. Corrigió ambos fallos. Decidí llamar a los archivos `script.py` y `tests/test_turno.py` y le pedí que los renombrara.

La idea de [recibir alertas](MEJORA.md) sin tocar los robots ni la infraestructura fue mía. Codex propuso revisar los archivos cada 30 segundos. En una prueba, una cola se quedó sin consumidores. El aviso apareció una vez y solo se repitió cuando la cola se recuperó y volvió a fallar.

## Revisión de la entrega

Al comparar el trabajo con el enunciado, Codex encontró dos pendientes. Faltaba dar prioridad al aviso a Seguridad y el primer error podía mostrar datos si cambiaban los nombres de los campos. Propuso reportar el incidente de inmediato como P2 provisional y corrigió el programa para que oculte el texto libre.

Codex verificó los cálculos, los horarios y la extensión de los mensajes. Pasaron las [16 pruebas del analizador](tests/test_turno.py) y las [6 del monitor](tests/test_monitor.py) con datos ficticios. El [informe](SALIDA.txt) corresponde a la ejecución anterior con los anexos. En esta revisión el agente no volvió a leerlos.

Me queda revisar por mi cuenta los cálculos, el plan de guardia y los avisos en mi equipo, y comparar mi ejecución con el informe.

Para documentar el trabajo usé Codex con GPT-6. El historial no identifica el modelo de cada intervención anterior. Guardé los dos intercambios disponibles del chat inicial y [extractos de la revisión](ia/sesiones/sesion-02-codex.md#copia-de-la-revisión). Omití adjuntos, enlaces privados y datos personales.

## Tres reglas

1. Pídele al agente que revise registros sin datos sensibles y compare el historial para detectar posibles fallas. También puede solicitar ejecuciones y proponer mejoras.
2. Mantén los datos de pacientes fuera de su alcance y nunca dejes que haga cambios en producción por su cuenta.
3. Antes de actuar, revisa el diagnóstico y las pruebas. Confirma que el cambio cumple los requisitos y los estándares de seguridad, que tienes autorización y que sabes cómo revertirlo.
