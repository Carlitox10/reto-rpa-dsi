"""Resumen del turno RPA a partir de los tres anexos locales."""

import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, DecimalException
from pathlib import Path

from monitor import Monitor, vigilar

NIVELES = ("DEBUG", "INFO", "WARN", "ERROR", "FATAL")
COLOMBIA = timezone(timedelta(hours=-5))  # UTC-5, también en Windows sin tzdata
UMBRAL_AUMENTO = 50
UMBRAL_DLQ = 100

EVENTO = re.compile(
    r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\s+UTC\s+"
    r"(DEBUG|INFO|WARN|ERROR|FATAL)\b\s*(.*)$"
)
OMISION = re.compile(r"(\d+)\s+l[ií]neas\s+(?:id[eé]nticas|omitidas)", re.I)
PACIENTE = re.compile(
    r"paciente|patient|nombre|apellido|documento|diagn[oó]stico|diagnosis|c[eé]dula|"
    r"\b(?:doc|dx|cc|dni|(?:first|last|full|sur)?[ _-]?name|(?:cie|icd)[ _-]?10)\b",
    re.I,
)
ERROR_MEMORIA = re.compile(
    r"\[kernel\] Out of memory"
    r"(?:: Killed process [0-9]+ \(python3?\) total-vm:[0-9]+kB anon-rss:[0-9]+kB)?"
)
IDENTIFICADOR = re.compile(r"[a-zA-Z][\w.-]*")
DATOS_OCULTOS = "[nombre, documento y diagnóstico ocultos]"


def detalle_error(mensaje, numero):
    """Solo se reproduce un formato técnico cerrado, sin texto libre."""
    if ERROR_MEMORIA.fullmatch(mensaje):
        return mensaje
    texto = mensaje.lower()
    if "out of memory" in texto:
        causa = "Out of memory"
    elif "timeout" in texto or "tiempo de espera" in texto:
        causa = "Tiempo de espera agotado"
    else:
        causa = "Detalle oculto por privacidad"
    return f"Línea {numero} | {causa}"


def analizar_log(lineas):
    conteo = Counter()
    omitidas = 0
    primero = None
    pacientes = []
    for numero, linea in enumerate(lineas, 1):
        evento = EVENTO.match(linea.strip())
        if not evento:
            nota = OMISION.search(linea)
            if nota:
                omitidas += int(nota[1])
            continue

        fecha, nivel, mensaje = evento.groups()
        conteo[nivel] += 1
        sensible = PACIENTE.search(mensaje)
        if sensible:
            pacientes.append(f"Línea {numero} | {fecha} UTC | {nivel} | {DATOS_OCULTOS}")

        if nivel == "ERROR" and primero is None:
            utc = datetime.fromisoformat(fecha).replace(tzinfo=timezone.utc)
            local = utc.astimezone(COLOMBIA)
            detalle = DATOS_OCULTOS if sensible else detalle_error(mensaje, numero)
            primero = (
                f"Primer ERROR: {fecha} UTC | {local:%Y-%m-%d %H:%M:%S} Colombia "
                f"| {detalle}"
            )

    if not conteo:
        raise ValueError("Sin eventos reconocibles")
    resumen = [
        " | ".join(f"{nivel}: {conteo[nivel]}" for nivel in NIVELES),
        f"Líneas omitidas según el extracto (fuera del conteo): {omitidas}",
        primero or "Sin ERROR visible.",
    ]
    return resumen, pacientes


@dataclass
class Dia:
    fecha: date
    esperadas: int
    tasa: Decimal
    duracion: Decimal


def decimal(texto):
    valor = Decimal(texto.strip().replace(",", "."))
    if not valor.is_finite() or valor < 0:
        raise ValueError("Valor fuera de rango")
    return valor


def leer_tablero(lineas):
    por_bot = defaultdict(list)
    registros = set()
    lector = csv.DictReader(lineas, strict=True)
    columnas = {"bot", "fecha", "ejecuciones_esperadas", "tasa_exito", "duracion_promedio_min"}
    if not columnas.issubset(lector.fieldnames or []):
        raise ValueError("Faltan columnas del tablero")
    for fila in lector:
        if None in fila or None in fila.values():
            raise ValueError("Cantidad de columnas incorrecta")
        bot = fila["bot"].strip()
        fecha = date.fromisoformat(fila["fecha"].strip())
        if not IDENTIFICADOR.fullmatch(bot) or (bot, fecha) in registros:
            raise ValueError("Bot o fecha incorrectos")
        registros.add((bot, fecha))
        esperadas = int(fila["ejecuciones_esperadas"])
        if esperadas == 0:
            # Conservar la fecha para reconocer un último día sin programación.
            por_bot[bot].append(Dia(fecha, 0, Decimal(0), Decimal(0)))
            continue
        tasa = decimal(fila["tasa_exito"].strip().rstrip("%"))
        duracion = decimal(fila["duracion_promedio_min"])
        if esperadas < 0 or tasa > 100:
            raise ValueError("Indicadores fuera de rango")
        por_bot[bot].append(Dia(fecha, esperadas, tasa, duracion))
    if not por_bot:
        raise ValueError("Sin datos en el tablero")
    return por_bot


def indicadores_tablero(lineas):
    """Calcula la variación una sola vez para el informe y el monitor."""
    for bot, dias in sorted(leer_tablero(lineas).items()):
        dias.sort(key=lambda dia: dia.fecha)
        programados = [dia for dia in dias if dia.esperadas > 0]
        ultimo = dias[-1]
        demora = None
        suma = sum(dia.duracion for dia in programados[:3])
        if ultimo.esperadas and len(programados) >= 4 and suma > 0:
            aumento = (ultimo.duracion * 3 - suma) * 100 / suma
            if aumento > UMBRAL_AUMENTO:
                demora = (
                    f"{bot} | {ultimo.fecha} | promedio inicial: {suma / 3:.2f} min | "
                    f"último día: {ultimo.duracion} min | +{aumento:.2f}%"
                )
        yield bot, ultimo, programados, demora


def analizar_tablero(lineas):
    demoras, fallos = [], []
    for bot, _, programados, demora in indicadores_tablero(lineas):
        for dia in programados:
            if dia.tasa < 100:
                fallos.append(f"{bot} | {dia.fecha} | {dia.tasa}%")
        if demora:
            demoras.append(demora)
    return demoras, fallos


def colas_en_alerta(lineas):
    trabajo, errores = {}, {}
    en_tabla = False
    hay_colas = False
    for linea in lineas:
        campos = linea.split()
        if campos[:4] == ["cola", "mensajes_listos", "sin_confirmar", "consumidores"]:
            en_tabla = True
            continue
        if not en_tabla or not campos:
            continue
        if campos[0].startswith("=="):
            break  # Las secciones siguientes son muestras, no filas de la tabla.
        cola = campos[0]
        if not IDENTIFICADOR.fullmatch(cola):
            raise ValueError("Identificador de cola incorrecto")
        listos, sin_confirmar, consumidores = map(int, campos[1:4])
        if min(listos, sin_confirmar, consumidores) < 0:
            raise ValueError("Conteo negativo")
        hay_colas = True
        if cola.lower().endswith(".dlq"):
            total = listos + sin_confirmar
            if total > UMBRAL_DLQ:
                errores[cola] = total
        elif listos > 0 and consumidores == 0:
            trabajo[cola] = listos
    if not hay_colas:
        raise ValueError("Falta la tabla de colas o está vacía")
    return trabajo, errores


def analizar_colas(lineas):
    trabajo, errores = colas_en_alerta(lineas)
    return (
        [f"{cola} | {n} en espera | 0 consumidores" for cola, n in trabajo.items()],
        [f"{cola} | {n} mensajes" for cola, n in errores.items()],
    )


def leer(ruta, analizar):
    try:
        with ruta.open(encoding="utf-8-sig", newline="") as archivo:
            return analizar(archivo)
    except (OSError, ValueError, csv.Error, DecimalException, OverflowError):
        # Las excepciones de conversión pueden incluir datos del archivo.
        raise ValueError(
            f"Revisa {ruta.name}: archivo ausente, ilegible o con formato inválido."
        ) from None


def generar_reporte(carpeta):
    log, pacientes = leer(carpeta / "A.log", analizar_log)
    demoras, fallos = leer(carpeta / "B.csv", analizar_tablero)
    trabajo, errores = leer(carpeta / "C.txt", analizar_colas)
    return "\n".join([
        "1. Eventos visibles de A.log", *log,
        "\n2. Líneas de pacientes enmascaradas", *(pacientes or ["Sin coincidencias."]),
        f"\n3. Aumento de duración > {UMBRAL_AUMENTO}% (último día frente a los tres primeros programados)",
        *(demoras or ["Sin alertas."]),
        "\n4. Días programados con éxito inferior al 100%", *(fallos or ["Sin alertas."]),
        "\n5. Colas de RabbitMQ",
        "Trabajo pendiente sin consumidores:", *(trabajo or ["Sin alertas."]),
        f"Colas de errores (DLQ) con más de {UMBRAL_DLQ} mensajes:", *(errores or ["Sin alertas."]),
    ])


def alertas_log(lineas):
    """Agrupa el extracto por tipo. Nunca envía al monitor el texto del evento."""
    eventos = Counter()
    ultima_hora = {}
    acciones = {
        "FATAL": "Verificar si el robot se recuperó y escalar si sigue detenido.",
        "ERROR": "Revisar el primer error y los reintentos.",
        "WARN": "Revisar las advertencias del registro.",
        "Privacidad": "Reportar a Seguridad sin adjuntar datos de pacientes.",
    }
    for linea in lineas:
        evento = EVENTO.match(linea.strip())
        if not evento:
            continue
        fecha, nivel, mensaje = evento.groups()
        eventos[nivel] += 1
        if nivel in acciones:
            ultima_hora[nivel] = fecha
        if PACIENTE.search(mensaje):
            eventos["Privacidad"] += 1
            ultima_hora["Privacidad"] = fecha
    if not eventos:
        raise ValueError("Sin eventos reconocibles")
    return {
        (tipo, ultima_hora[tipo]): (
            f"{tipo} | registros: {eventos[tipo]} | último: {ultima_hora[tipo]} UTC. {accion}"
        )
        for tipo, accion in acciones.items() if tipo in ultima_hora
    }


def alertas_tablero(lineas):
    avisos = {}
    for bot, ultimo, programados, demora in indicadores_tablero(lineas):
        if not ultimo.esperadas:
            continue
        if ultimo.tasa < 100:
            racha = 0
            for dia in reversed(programados):
                if dia.tasa == 100:
                    break
                racha += 1
            tipo = "Sin éxitos" if ultimo.tasa == 0 else "Fallo parcial"
            avisos[tipo, bot, ultimo.fecha] = (
                f"{tipo} | {bot} | {ultimo.fecha} | éxito {ultimo.tasa}% | "
                f"días programados seguidos con fallos: {racha}. Revisar la última ejecución."
            )
        if demora:
            avisos["Demora", bot, ultimo.fecha] = f"Demora | {demora}. Revisar tiempos de espera."
    return avisos


def alertas_colas(lineas):
    trabajo, errores = colas_en_alerta(lineas)
    avisos = {}
    for cola, n in trabajo.items():
        avisos["Sin consumidores", cola] = (
            f"Sin consumidores | {cola} | {n} en espera. Verificar si el robot sigue activo."
        )
    for cola, n in errores.items():
        avisos["DLQ", cola] = (
            f"DLQ | {cola} | {n} mensajes. Revisar la causa antes de reprocesar."
        )
    return avisos


def crear_monitor(carpeta):
    fuentes = {"A.log": alertas_log, "B.csv": alertas_tablero, "C.txt": alertas_colas}
    return Monitor(carpeta, fuentes, leer)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vigilar", action="store_true",
                        help="Avisar en la terminal al detectar incidentes en los archivos locales.")
    args = parser.parse_args()
    carpeta = Path("anexos")
    if args.vigilar:
        vigilar(crear_monitor(carpeta), COLOMBIA)
        return 0
    try:
        print(generar_reporte(carpeta))
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
