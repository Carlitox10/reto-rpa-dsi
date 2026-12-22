"""Simulaciones con cortes ficticios. Solo cambian las entradas temporales."""

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from script import COLOMBIA, crear_monitor, vigilar


LOG = "2026-02-10 01:00:00 UTC INFO Inicio\n"
CSV = "bot,fecha,ejecuciones_esperadas,tasa_exito,duracion_promedio_min\n"
COLAS = "cola mensajes_listos sin_confirmar consumidores\n"


class MonitorTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.carpeta = Path(tmp.name)
        self.guardar("A.log", LOG)
        self.guardar("B.csv", CSV + "bot_demo,2026-02-10,1,100%,10\n")
        self.guardar("C.txt", COLAS + "q.demo 0 0 1\n")
        self.monitor = crear_monitor(self.carpeta)

    def guardar(self, nombre, texto):
        (self.carpeta / nombre).write_text(texto, encoding="utf-8")

    def test_avisa_al_caer_y_recaer_sin_repetir_mientras_sigue_caido(self):
        self.assertEqual(self.monitor.revisar(), [])
        self.guardar("C.txt", COLAS + "q.demo 12 0 0\n")
        alertas = self.monitor.revisar()
        self.assertEqual(len(alertas), 1)
        self.assertIn("Sin consumidores", alertas[0])
        self.guardar("C.txt", COLAS + "q.demo 18 0 0\n")
        self.assertEqual(self.monitor.revisar(), [])
        self.guardar("C.txt", COLAS + "q.demo 18 0 1\n")
        self.assertEqual(self.monitor.revisar(), [])
        self.guardar("C.txt", COLAS + "q.demo 20 0 0\n")
        self.assertIn("20 en espera", self.monitor.revisar()[0])

    def test_fallo_del_ultimo_dia_y_deterioro_sin_falsos_positivos(self):
        self.guardar("B.csv", CSV + """bot_demo,2026-02-10,1,0%,10
bot_demo,2026-02-09,0,0%,0
bot_demo,2026-02-08,2,50%,10
bot_demo,2026-02-07,1,100%,10
bot_sano,2026-02-07,1,0%,10
bot_sano,2026-02-10,1,100%,10
bot_libre,2026-02-10,0,0%,0
bot_lento,2026-02-07,1,100%,10
bot_lento,2026-02-08,1,100%,10
bot_lento,2026-02-09,1,100%,10
bot_lento,2026-02-10,1,100%,16
""")
        alertas = self.monitor.revisar()
        self.assertEqual(len(alertas), 2)
        self.assertIn("Sin éxitos | bot_demo", alertas[0])
        self.assertIn("seguidos con fallos: 2", alertas[0])
        self.assertIn("Demora | bot_lento", alertas[1])

    def test_agrupa_errores_sin_exponer_el_mensaje(self):
        registro = LOG + """2026-02-10 01:01:00 UTC ERROR dato_RESERVADO
2026-02-10 01:02:00 UTC ERROR paciente nombre=N_TEST documento=D_TEST diagnostico=X_TEST
2026-02-10 01:03:00 UTC FATAL dato_RESERVADO
"""
        self.guardar("A.log", registro)
        salida = "\n".join(self.monitor.revisar())
        for marca in ("RESERVADO", "N_TEST", "D_TEST", "X_TEST"):
            self.assertNotIn(marca, salida)
        for marca in ("Privacidad", "FATAL", "ERROR | registros: 2"):
            self.assertIn(marca, salida)
        self.assertEqual(self.monitor.revisar(), [])
        self.guardar("A.log", registro + "2026-02-10 01:05:00 UTC ERROR nuevo\n")
        self.assertEqual(len(self.monitor.revisar()), 1)

    def test_una_fuente_invalida_no_silencia_las_demas_ni_borra_alertas(self):
        colas = COLAS + "q.demo.dlq 101 0 0\n"
        self.guardar("C.txt", colas)
        self.assertIn("DLQ", self.monitor.revisar()[0])
        self.guardar("C.txt", "RESERVADO")
        self.guardar("B.csv", CSV + "bot_demo,2026-02-10,2,50%,10\n")
        avisos = self.monitor.revisar()
        self.assertEqual(len(avisos), 2)
        self.assertIn("Fallo parcial", avisos[0])
        self.assertIn("Sin lectura", avisos[1])
        self.assertNotIn("RESERVADO", avisos[1])
        self.assertEqual(self.monitor.revisar(), [])
        self.guardar("C.txt", colas)
        self.assertEqual(self.monitor.revisar(), ["C.txt | Lectura restablecida."])

    def test_avisa_de_campos_clinicos_alternativos_sin_copiar_valores(self):
        self.guardar("A.log", LOG + "2026-02-10 01:00:01 UTC DEBUG cie10=MARCA_PRIVADA\n")
        avisos = self.monitor.revisar()
        self.assertEqual(len(avisos), 1)
        self.assertIn("Privacidad", avisos[0])
        self.assertNotIn("MARCA_PRIVADA", avisos[0])
        self.assertEqual(self.monitor.revisar(), [])

    def test_aviso_sonoro_en_terminal_y_salida_con_ctrl_c(self):
        self.guardar("A.log", LOG + "2026-02-10 01:05:00 UTC WARN demora\n")
        consola = io.StringIO()
        with redirect_stdout(consola), patch.object(consola, "isatty", return_value=True):
            with patch("monitor.time.sleep", side_effect=[None, KeyboardInterrupt]):
                vigilar(self.monitor, COLOMBIA)
        self.assertEqual(consola.getvalue().count("\a"), 1)
        self.assertEqual(consola.getvalue().count("WARN"), 1)
        self.assertIn("Monitor detenido", consola.getvalue())
