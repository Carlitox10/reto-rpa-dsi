# Analizador del turno RPA
[Diagnóstico](DIAGNOSTICO.md) · [Prioridades](TRIAGE.md) · [Mensajes](CLIENTE.md) · [Informe](SALIDA.txt) · [Bitácora](BITACORA.md)

Usa Python 3.7 o posterior desde la raíz del proyecto. Solo necesitas la biblioteca estándar. En Windows cambia `python3` por `py -3`.
- Para probar el proyecto sin anexos, ejecuta `python3 -X utf8 -m unittest discover -s tests -v`.
- Para generar el informe, guarda los archivos en UTF-8 en `anexos/A.log`, `anexos/B.csv` y `anexos/C.txt`. Ejecuta `python3 -X utf8 script.py`.
- Para recibir [alertas en la terminal](MEJORA.md), ejecuta `python3 -X utf8 script.py --vigilar`. Sal con Ctrl+C.

Los anexos son privados. Consulta la [guía local](INSTRUCCIONES.txt) para preparar los archivos y comparar tu resultado con el informe.
