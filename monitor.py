"""Avisos locales. El estado dura lo que dura la sesión del turno."""

import sys
import time
from datetime import datetime

INTERVALO = 30


class Monitor:
    def __init__(self, carpeta, fuentes, leer):
        self.carpeta = carpeta
        self.fuentes = fuentes
        self.leer = leer
        self.activos = {}
        self.sin_lectura = set()

    def revisar(self):
        nuevos = []
        for archivo, detectar in self.fuentes.items():
            try:
                actuales = self.leer(self.carpeta / archivo, detectar)
            except ValueError:
                # Perder una fuente no significa que sus incidentes se resolvieron.
                if archivo not in self.sin_lectura:
                    nuevos.append(f"{archivo} | Sin lectura. Verificar archivo y formato.")
                self.sin_lectura.add(archivo)
                continue

            if archivo in self.sin_lectura:
                self.sin_lectura.remove(archivo)
                nuevos.append(f"{archivo} | Lectura restablecida.")

            anteriores = self.activos.get(archivo, set())
            for clave, mensaje in actuales.items():
                if clave not in anteriores:
                    nuevos.append(f"{archivo} | {mensaje}")
            self.activos[archivo] = set(actuales)
        return nuevos


def vigilar(monitor, zona):
    print(f"Monitor local | Revisión cada {INTERVALO} s | Ctrl+C para salir", flush=True)
    print("Los avisos dependen del último contenido de los archivos del turno.", flush=True)
    primera = True
    try:
        while True:
            avisos = monitor.revisar()
            if avisos:
                hora = datetime.now(zona)
                sonido = "\a" if sys.stdout.isatty() else ""
                print(f"{sonido}\nRevisión {hora:%Y-%m-%d %H:%M:%S} Colombia")
                print(*avisos, sep="\n", flush=True)
            elif primera:
                print("Sin alertas en los archivos disponibles.", flush=True)
            primera = False
            time.sleep(INTERVALO)
    except KeyboardInterrupt:
        print("\nMonitor detenido.")
