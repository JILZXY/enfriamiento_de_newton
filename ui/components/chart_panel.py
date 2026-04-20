# ui/components/chart_panel.py

import customtkinter as ctk
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class ChartPanel(ctk.CTkFrame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, corner_radius=8,
                         fg_color="#0d0d1a", **kwargs)

        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=14, pady=(10, 4))

        ctk.CTkLabel(header,
                     text="Thermal Decay Analysis",
                     font=ctk.CTkFont(size=18, weight="bold"),
                     text_color="#ffffff").pack(side="left")

        ctk.CTkLabel(header,
                     text="Newton's Law of Cooling  •  Differential Equation Solver",
                     font=ctk.CTkFont(size=10),
                     text_color="#555577").pack(side="left", padx=12)

        self.fig, self.ax = plt.subplots(figsize=(8, 4.2),
                                          facecolor="#0d0d1a")
        self.ax.set_facecolor("#0d0d1a")
        self._style_axes()

        self.canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas.get_tk_widget().pack(fill="both", expand=True,
                                          padx=8, pady=(0, 8))
        self._draw_placeholder()

    def _style_axes(self):
        self.ax.tick_params(colors="#aaaacc", labelsize=9)
        self.ax.set_xlabel("Tiempo (min)", color="#aaaacc", fontsize=10)
        self.ax.set_ylabel("Temperatura (°C)", color="#aaaacc", fontsize=10)
        for spine in self.ax.spines.values():
            spine.set_edgecolor("#2a2a4a")
        self.ax.grid(color="#1a1a2e", linestyle="--",
                     linewidth=0.8, alpha=0.6)
        self.fig.tight_layout(pad=1.5)

    def _draw_placeholder(self):
        self.ax.clear()
        self._style_axes()
        self.ax.text(0.5, 0.5,
                     "Configura los parámetros\ny presiona RUN SIMULATION",
                     transform=self.ax.transAxes,
                     ha="center", va="center",
                     color="#333355", fontsize=12)
        self.canvas.draw()

    def update_chart(self, resultado, params):
        t        = np.array(resultado["t"])
        T        = np.array(resultado["T"])
        Ta       = params["Ta"]
        T_target = params.get("T_target")
        t_est    = resultado.get("t_estimado")

        self.ax.clear()
        self._style_axes()

        # Curva principal
        self.ax.plot(t, T,
                     color="#4fc3f7",
                     linewidth=2.2,
                     label="T(t) simulada",
                     zorder=3)

        # Línea de temperatura ambiente
        self.ax.axhline(Ta,
                        color="#ff6b6b",
                        linestyle="--",
                        linewidth=1.2,
                        alpha=0.8,
                        label=f"Ambient ({Ta}°C)",
                        zorder=2)

        # Marcador de target
        if t_est and T_target:
            self.ax.axvline(t_est,
                            color="#ffd700",
                            linestyle=":",
                            linewidth=1.2,
                            alpha=0.8,
                            label=f"Target: {t_est} min",
                            zorder=2)
            self.ax.scatter([t_est], [T_target],
                            color="#ffd700",
                            s=60,
                            zorder=5)
            self.ax.annotate(
                f"Target: {t_est} min",
                xy=(t_est, T_target),
                xytext=(t_est + params["t_max"] * 0.05,
                        T_target + (params["T0"] - Ta) * 0.05),
                color="#ffd700",
                fontsize=8,
                arrowprops=dict(arrowstyle="->",
                                color="#ffd700",
                                lw=0.8))

        self.ax.set_xlim(0, params["t_max"])
        self.ax.set_ylim(Ta - 5, params["T0"] + 5)
        self.ax.legend(facecolor="#13131f",
                       labelcolor="#aaaacc",
                       edgecolor="#2a2a4a",
                       fontsize=9)
        self.canvas.draw()

    def clear_chart(self):
        self._draw_placeholder()