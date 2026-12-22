# Codex · Trabajo en el repositorio

Usé **Codex** como agente para editar archivos, ejecutar pruebas y revisar los cambios en Git. La sesión en la que documentamos el trabajo usa **GPT-6**. El historial anterior no identifica el modelo de cada intervención.

Agrupé los intercambios de un mismo hilo por tema. Copié fragmentos de mis mensajes y resumí el trabajo de Codex a partir de los archivos y los commits del 21 y 22 de diciembre de 2026. Omití los adjuntos, los datos de pacientes, los enlaces privados y los datos de las cuentas de Git.

## Anexos

> los anexos incluyelos en el git ignore para que no se suban

Quería tener los tres archivos disponibles para trabajar sin publicarlos. Codex los guardó en la carpeta local `anexos/` y los leyó durante el análisis. Ahí aprendí la diferencia entre excluir un archivo de Git y evitar que un agente pueda leerlo. Para otro ejercicio prepararía una copia anonimizada antes de compartirla.

## Diagnóstico

> analicemos los anexos

> listo en base a estos datos genera el diagnostico

Codex comparó el registro de Radicación con el tablero y las colas. El servidor se quedó sin memoria y cerró el proceso. Los errores de conexión aparecieron después, durante los intentos de recuperación. Quedó pendiente investigar qué hizo subir tanto el consumo de memoria.

Revisé los cinco robots y pedí una tabla para ver de inmediato cuál necesitaba atención. Un ejemplo que vale la pena explicar es Kardex. El tablero marcaba 0 % el fin de semana, pero esos días el robot no tenía trabajo programado.

El [diagnóstico](../../DIAGNOSTICO.md) pasó del primer borrador (`556a583`) a la versión con la tabla (`dd53189`).

## Prioridades

> Mi prioridad es recuperar la operación del cliente sin generar un problema adicional. Mientras gestiono el escalamiento, puedo investigar, recopilar evidencia, validar los pendientes y mantener informado al cliente. Que nadie responda durante una emergencia no significa que tenga autorización para intervenir la infraestructura por mi cuenta.

Validé que Radicación fuera primero por la caída y la cercanía del cierre. Entre los dos casos P2, Facturación ya tenía 3.200 rechazos y Autorizaciones todavía completaba su trabajo, aunque tardaba el doble. Por eso atendería primero los rechazos.

Codex propuso cómo repartir las dos primeras horas. Le pedí acortar el texto para consultarlo durante la guardia. El [plan del turno](../../TRIAGE.md) conserva el orden de atención y explica cuándo detener una prueba de recuperación (`c7dc933` y `f1e98c9`).

## Autoría de los cambios

> si es posible cambiar los anteriores commits para que aparezcan con mi nombre hazlo

Al revisar los commits, vi que aparecían a nombre de otra persona. Pedí corregir la identidad de Git para el proyecto. El prefijo `[agente]` permite distinguir los cambios que hizo Codex con mi cuenta.

## Mensajes

> esto como tal no es un mensaje para el cliente, corrigelo ya que estas aclarando para mi que se hizo cuando nuestra mision principal es redactar el mensaje para el cliente y justifiquemos por que

El borrador me sonaba a una explicación para mí. Pedí que el mensaje se pudiera enviar tal cual a la coordinadora y que la explicación de la decisión quedara aparte.

Así empezaba la [respuesta de las 11:00](../../CLIENTE.md) en el commit `2ce003d`, antes del último ajuste de tono.

> Gracias por ofrecer el apoyo de tu equipo. **Les pido que por ahora no radiquen a mano.** Cuando vuelva a funcionar el servicio, podríamos enviar las mismas cuentas dos veces.

La diferencia se puede ver al comparar `26aaa2a` con `2ce003d`. Aprobé la versión corregida (`8106d8a`). Los tres mensajes quedaron como parte de la simulación.

## Analizador

> utiliza la propuesta de el punto 4 para desarrollar el analizador con python

La conversación de ChatGPT que pude compartir se cortaba antes de esa propuesta. Codex usó los requisitos del enunciado para implementar el informe y las primeras 12 pruebas (`5c61b36`).

Una prueba mostró por qué importa revisar también los casos en los que faltan datos. Si la tabla de colas llegaba vacía, el informe daba a entender que todo estaba bien. Codex corrigió la lectura para que el programa avisara que faltaba información.

> cambia el nombre main.py a script.py y el nombre de test_main a test_turno

Codex cambió los nombres del [programa](../../script.py) y las [pruebas](../../tests/test_turno.py), actualizó los comandos y volvió a ejecutar las pruebas (`f0f0815`).

> al momento de ejecutar si clonan el repositorio deberia funcionar?

> haz la ejecucion

Las pruebas funcionan con datos ficticios desde una copia del repositorio. Para generar el informe del reto hacen falta los tres anexos locales. A petición mía, Codex ejecutó el programa con esos archivos, comprobó los cinco apartados y guardó [la salida con los datos enmascarados](../../SALIDA.txt) en `ad7017b`.

## Alertas

> como estamos en un puesto de análisis y monitoreo podemos desarrollar una solucion que nos mande alertas de cualquier caso en base a nuestras funciones, como por ejemplo utilizar sentry. pero teniendo en cuenta que no podemos tocar infra ni robots

Propuse recibir avisos durante el turno. Mencioné Sentry como ejemplo. Codex implementó [un monitor local](../../MEJORA.md) que revisa los archivos cada 30 segundos y avisa en la terminal (`7263f7f`). Si los archivos dejan de actualizarse, el monitor tampoco verá incidentes nuevos.

Una de las [pruebas](../../tests/test_monitor.py) simula que una cola se queda sin consumidores. El aviso aparece una vez. Si la cola se recupera y vuelve a fallar, aparece otro aviso. Así puedo distinguir una nueva caída de un problema que sigue abierto.

## Reglas

> a mi agente le delegaria unicamente la revision de logs sin datos sensibles, recopilacion de logs historico de logs, pedir ejecuciones predecir fallos y planes de mejora

> nunca le delegaria datos sensibles y que nunca modifique algo en tiempo real sin un diagnostico previo

Pedí comprobar los requisitos y estándares antes de actuar en producción. Codex organizó estas ideas en [tres reglas](../../BITACORA.md#tres-reglas) y sugirió incluir cómo revertir un cambio si falla (`cdab051`).

## Documentación

> documenta las sesiones de ia de manera natural y facil de explicar, comenta los modelos que se utilizaron

La vista previa del chat inicial no indicaba el modelo. Cuando Codex me preguntó, confirmé que había usado Astra 6.3 con esfuerzo alto. Codex preparó los dos registros y volvió a ejecutar las 17 pruebas con datos ficticios. Todas pasaron.

[Volver a la bitácora](../../BITACORA.md)
