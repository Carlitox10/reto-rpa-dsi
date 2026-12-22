# Avisos locales para el turno
Radicación EPS falló tres días seguidos. En el corte de las 07:20, cinco minutos después del correo del cliente, había 1.030 mensajes pendientes y ningún consumidor.
Elegí avisar al analista en cuanto aparezca una señal de fallo. Con el cierre tan cerca, esperar a la siguiente revisión manual puede costar horas.

## Uso
Desde la raíz ejecuto `python3 -X utf8 script.py --vigilar` y dejo abierta la terminal. Salgo con Ctrl+C.
Cada 30 segundos, `monitor.py` revisa los archivos locales con las reglas de `script.py`. Al detectar novedades muestra el aviso y pide una señal sonora a la terminal.
- A agrupa WARN, ERROR y FATAL. Avisa de posibles datos de pacientes sin mostrar el contenido del registro.
- B revisa el último día de cada robot, cuenta los días programados consecutivos con fallos y avisa si la duración sube más del 50 %.
- C avisa de trabajo sin consumidores y de colas de errores con más de 100 mensajes.
Si falla la lectura de un archivo, el monitor lo indica y sigue revisando los demás.

## Comprobación
La prueba de `tests/test_monitor.py` simuló una cola sin consumidores. El monitor avisó una vez y solo repitió el aviso cuando la cola recuperó el consumidor y volvió a perderlo.

## Límites
Los avisos dependen de que lleguen archivos actualizados. La hora de revisión puede ser distinta de la hora del incidente.
Al reiniciar el monitor se vuelve a evaluar todo. El sonido depende de la terminal. No se conecta a Sentry ni modifica robots o infraestructura.
