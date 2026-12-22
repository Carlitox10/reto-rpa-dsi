# ChatGPT · Análisis del reto técnico

Usé **Astra 6.3 con esfuerzo alto** en ChatGPT. Antes de programar quería entender qué debía resolver en el turno y qué tenía que entregar.

La vista previa solo muestra parte de la conversación. Aquí copié fragmentos de los dos intercambios disponibles. Omití el adjunto, los enlaces privados y el saludo con información personal.

## Entender el problema

**Yo**

> Actúa como un arquitecto de software senior y mentor técnico.

> Primero quiero entender el reto, visualizar cómo se construye y tener una ruta clara de trabajo. Después iremos desarrollándolo juntos, paso a paso, hasta tener una solución funcional y profesional.

**ChatGPT**

> Quieren saber si pueden confiarte la operación de sus automatizaciones cuando algo falla y tienes un cliente esperando respuestas.

> La clave estará en **cruzar la información de los tres anexos**.

Eso me ayudó a ordenar el trabajo. Primero tenía que explicar qué había pasado, a quién atendería y qué le diría al cliente. El analizador vendría después.

## Preparar el repositorio

**Yo**

> crea la arquitectura de el repositorio para comenzar a realizar la prueba técnica, pon las reglas los git ignore adecuados para la ejecución y el control de versiones. también crea un txt con las instrucciones necesarias para la ejecución de el proyecto. trabaja en local ya que aun no he creado el repositorio en github

**ChatGPT**

> Preparé la estructura base del proyecto para comenzar la prueba técnica, con Git inicializado localmente y sin conexión a GitHub.

> El repositorio cuenta con dos commits reales de preparación.

En el historial se pueden revisar esos dos cambios. El primero (`ab3775f`) dejó las [reglas del agente](../../AGENTS.md) y las [exclusiones de Git](../../.gitignore). El segundo (`4ad6961`) agregó las plantillas y la [guía de ejecución](../../INSTRUCCIONES.txt). El programa y las pruebas todavía estaban pendientes.

**Una precaución que me faltó.** El adjunto que compartí al principio ya incluía datos sintéticos de pacientes sin enmascarar. Preparar el `.gitignore` después evitó que los anexos entraran en Git, pero la IA ya había recibido el documento.

[Continuar con el trabajo en Codex](sesion-02-codex.md) · [Volver a la bitácora](../../BITACORA.md)
