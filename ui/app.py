# ui/app.py

import threading
import customtkinter as ctk
from src.simulacion             import ejecutar_simulacion
from src.exportador             import guardar_png, guardar_csv
from src.animacion              import generar_gif
from ui.components.sidebar      import Sidebar
from ui.components.chart_panel  import ChartPanel
from ui.components.analytics_panel import AnalyticsPanel
from ui.components.log_table    import LogTable

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Clinical Simulator — Newton's Cooling")
        self.geometry("1200x820")
        self.minsize(1000, 700)
        self.configure(fg_color="#0d0d1a")

        self._resultado = None
        self._params    = None

        self._build_header()
        self._build_body()

    # ── Header ───────────────────────────────────────────────────────────────

    def _build_header(self):
        header = ctk.CTkFrame(self, height=44, corner_radius=0,
                              fg_color="#0d0d1a",
                              border_color="#1a1a2e",
                              border_width=1)
        header.pack(fill="x")
        header.pack_propagate(False)

        ctk.CTkLabel(header,
                     text="CLINICAL SIMULATOR",
                     font=ctk.CTkFont(size=13, weight="bold"),
                     text_color="#ffffff").pack(side="left", padx=16)

        self.toast_label = ctk.CTkLabel(header,
                                        text="",
                                        font=ctk.CTkFont(size=10),
                                        text_color="#66ff99")
        self.toast_label.pack(side="left", padx=20)

    # ── Body ─────────────────────────────────────────────────────────────────

    def _build_body(self):
        body = ctk.CTkFrame(self, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=8, pady=8)

        # Sidebar izquierdo
        self.sidebar = Sidebar(body,
                               on_run=self._run_simulation,
                               on_reset=self._reset,
                               on_save_gif=self._save_gif,
                               on_save_png=self._save_png,
                               on_export_csv=self._export_csv)
        self.sidebar.pack(side="left", fill="y", padx=(0, 8))

        # Centro: gráfica + tabla
        center = ctk.CTkFrame(body, fg_color="transparent")
        center.pack(side="left", fill="both", expand=True)

        self.chart = ChartPanel(center)
        self.chart.pack(fill="both", expand=True, pady=(0, 8))

        self.log_table = LogTable(center, height=200)
        self.log_table.pack(fill="x")

        # Panel derecho: analytics
        self.analytics = AnalyticsPanel(body)
        self.analytics.pack(side="right", fill="y", padx=(8, 0))

    # ── Callbacks ────────────────────────────────────────────────────────────

    def _run_simulation(self, params):
        try:
            self._params    = params
            self._resultado = ejecutar_simulacion(
                params["T0"],
                params["Ta"],
                params["k"],
                params["t_max"],
                params["n_puntos"],
                params["T_target"],
            )
            self.chart.update_chart(self._resultado, params)
            self.analytics.update_results(self._resultado, params)
            self.log_table.update_table(
                self._resultado["tabla_log"],
                self._resultado["n_puntos"],
                self._resultado["paso"],
            )
            self._show_toast("✓ Simulación completada", "#66ff99")

        except Exception as e:
            self._show_toast(f"Error: {e}", "#ff6b6b")

    def _reset(self):
        self._resultado = None
        self._params    = None
        self.chart.clear_chart()
        self.analytics.reset()
        self.log_table.clear_table()
        self._show_toast("Estado reiniciado", "#4fc3f7")

    def _save_png(self):
        if not self._resultado:
            self._show_toast("Corre la simulación primero", "#ff6b6b")
            return
        ruta = guardar_png(self._resultado, self._params)
        self._show_toast(f"✓ PNG guardado: {ruta}", "#66ff99")

    def _export_csv(self):
        if not self._resultado:
            self._show_toast("Corre la simulación primero", "#ff6b6b")
            return
        ruta = guardar_csv(self._resultado)
        self._show_toast(f"✓ CSV guardado: {ruta}", "#66ff99")

    def _save_gif(self):
        if not self._resultado:
            self._show_toast("Corre la simulación primero", "#ff6b6b")
            return
        self._show_toast("Generando GIF... espera", "#ffd700")

        def worker():
            try:
                ruta = generar_gif(self._params)
                self.after(0, self._show_toast,
                           f"✓ GIF guardado: {ruta}", "#66ff99")
            except Exception as e:
                self.after(0, self._show_toast,
                           f"Error GIF: {e}", "#ff6b6b")

        threading.Thread(target=worker, daemon=True).start()

    def _show_toast(self, msg, color="#66ff99"):
        self.toast_label.configure(text=msg, text_color=color)
        self.after(4000, lambda: self.toast_label.configure(text=""))