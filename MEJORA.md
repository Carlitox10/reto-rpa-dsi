# Avisos locales para el turno

Radicación EPS falló tres días seguidos. A las 07:20 había 1.030 mensajes en espera y ningún consumidor. El cliente ya había escrito cinco minutos antes.
Elegí acortar el tiempo entre una falla y el aviso al analista. Con el cierre tan cerca, cada hora cuenta.

## Cómo funciona
Desde la raíz del proyecto ejecuto `python3 -X utf8 script.py --vigilar`. Dejo la terminal abierta y salgo con Ctrl+C.
Cada 30 segundos el [monitor](monitor.py) revisa los archivos locales. Si hay novedades, muestra un aviso y pide a la terminal que emita un sonido.
- En el registro agrupa advertencias y errores. Avisa de posibles datos sensibles sin copiar el mensaje.
- En el tablero detecta fallos consecutivos en días programados y aumentos de duración superiores al 50 %.
- En las colas avisa si hay trabajo sin consumidores o más de 100 mensajes en una cola de errores.

## Cómo lo comprobé
En una [prueba con datos ficticios](tests/test_monitor.py), una cola perdió su consumidor. El monitor avisó una vez, aunque siguieron llegando mensajes. Cuando la cola se recuperó y volvió a fallar, avisó de nuevo.

## Límites
El monitor depende de que los archivos se actualicen. Si uno falla, avisa y sigue leyendo los demás. Al reiniciarlo vuelve a evaluar todas las alertas.
El sonido depende de la terminal. Los avisos son locales y no requieren acceso a los robots ni cambios de infraestructura.
