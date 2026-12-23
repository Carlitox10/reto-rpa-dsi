# RPA Operations Analyst · Turno del 19 de octubre de 2026
Radicación EPS se detuvo con 1.030 facturas pendientes. El plan del turno prioriza recuperar el servicio sin duplicar envíos.

[Diagnóstico](DIAGNOSTICO.md) · [Prioridades](TRIAGE.md) · [Mensajes](CLIENTE.md) · [Analizador](script.py) · [Informe](SALIDA.txt) · [Mejora](MEJORA.md) · [Bitácora](BITACORA.md)

## Ejecución
Usa Python 3.7 o posterior desde la raíz del proyecto. Solo requiere la biblioteca estándar. En Windows sustituye `python3` por `py -3`.
- **Pruebas sin anexos** · `python3 -X utf8 -m unittest discover -s tests -v`
- **Informe** · [Prepara](INSTRUCCIONES.txt) `anexos/A.log`, `anexos/B.csv` y `anexos/C.txt` en UTF-8. Ejecuta `python3 -X utf8 script.py`.
- **Alertas** · Con los mismos archivos, ejecuta `python3 -X utf8 script.py --vigilar`. Sal con Ctrl+C.
