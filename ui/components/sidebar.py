# ui/components/sidebar.py

import customtkinter as ctk
from src.modelo import ESCENARIOS


class Sidebar(ctk.CTkFrame):
    def __init__(self, parent, on_run, on_reset, on_save_gif,
                 on_save_png, on_export_csv, **kwargs):
        super().__init__(parent, width=240, corner_radius=0, **kwargs)
        self.pack_propagate(False)

        self._on_run        = on_run
        self._on_reset      = on_reset
        self._on_save_gif   = on_save_gif
        self._on_save_png   = on_save_png
        self._on_export_csv = on_export_csv

        self.T0_var        = ctk.DoubleVar(value=95.0)
        self.Ta_var        = ctk.DoubleVar(value=22.0)
        self.k_var         = ctk.DoubleVar(value=0.045)
        self.tmax_var      = ctk.StringVar(value="120")
        self.npts_var      = ctk.StringVar(value="500")
        self.target_var    = ctk.StringVar(value="45.0")
        self.escenario_var = ctk.StringVar(value="Coffee Cooling (Ceramic)")

        self._build()

    def _build(self):
        pad  = {"padx": 14}          # solo padx, pady se pasa individualmente
        padY = {"padx": 14, "pady": 4}  # para los elementos con pady=4 normal

        ctk.CTkLabel(self,
                     text="The Clinical Lens",
                     font=ctk.CTkFont(size=14, weight="bold")
                     ).pack(padx=14, pady=(16, 0))

        ctk.CTkLabel(self,
                     text="THERMAL DYNAMICS ENGINE",
                     font=ctk.CTkFont(size=9),
                     text_color="#555577"
                     ).pack(padx=14, pady=(0, 8))

        ctk.CTkFrame(self, height=1,
                     fg_color="#1a1a2e").pack(fill="x", padx=14, pady=4)

        ctk.CTkLabel(self,
                     text="MODEL PARAMETERS",
                     font=ctk.CTkFont(size=9),
                     text_color="#888aaa"
                     ).pack(padx=14, pady=4)

        self._make_slider("Initial Temp (T₀)", self.T0_var,
                          30, 200, "°C", decimals=1)
        self._make_slider("Ambient Temp (Ta)", self.Ta_var,
                          0, 50, "°C", decimals=1)
        self._make_slider("Cooling Constant (k)", self.k_var,
                          0.001, 0.5, "", decimals=3)

        # MAX TIME + RESOLUTION
        row = ctk.CTkFrame(self, fg_color="transparent")
        row.pack(fill="x", padx=14, pady=4)

        left = ctk.CTkFrame(row, fg_color="transparent")
        left.pack(side="left", expand=True, fill="x", padx=(0, 4))
        ctk.CTkLabel(left, text="MAX TIME",
                     font=ctk.CTkFont(size=9),
                     text_color="#888aaa").pack(anchor="w")
        ctk.CTkEntry(left, textvariable=self.tmax_var,
                     placeholder_text="min", width=90).pack(fill="x")

        right = ctk.CTkFrame(row, fg_color="transparent")
        right.pack(side="left", expand=True, fill="x", padx=(4, 0))
        ctk.CTkLabel(right, text="RESOLUTION",
                     font=ctk.CTkFont(size=9),
                     text_color="#888aaa").pack(anchor="w")
        ctk.CTkEntry(right, textvariable=self.npts_var,
                     placeholder_text="pts", width=90).pack(fill="x")

        # Dropdown
        ctk.CTkLabel(self,
                     text="Simulation Scenario",
                     text_color="#aaaacc"
                     ).pack(padx=14, pady=(8, 0))

        ctk.CTkComboBox(self,
                        values=list(ESCENARIOS.keys()),
                        variable=self.escenario_var,
                        command=self._on_escenario_change,
                        width=210
                        ).pack(padx=14, pady=4)

        # Target Threshold
        ctk.CTkLabel(self,
                     text="Target Threshold",
                     text_color="#aaaacc"
                     ).pack(padx=14, pady=(8, 0))

        ctk.CTkEntry(self,
                     textvariable=self.target_var,
                     placeholder_text="°C",
                     width=210
                     ).pack(padx=14, pady=4)

        ctk.CTkFrame(self, height=1,
                     fg_color="#1a1a2e").pack(fill="x", padx=14, pady=10)

        # Botón RUN
        ctk.CTkButton(self,
                      text="▶  RUN SIMULATION",
                      fg_color="#1565c0",
                      hover_color="#1976d2",
                      font=ctk.CTkFont(size=12, weight="bold"),
                      command=self._run
                      ).pack(fill="x", padx=14, pady=(0, 6))

        # Botón RESET
        ctk.CTkButton(self,
                      text="↺  RESET STATE",
                      fg_color="#1a1a2e",
                      hover_color="#2a2a4a",
                      border_width=1,
                      border_color="#2a2a4a",
                      command=self._on_reset
                      ).pack(fill="x", padx=14)

        ctk.CTkFrame(self, height=1,
                     fg_color="#1a1a2e").pack(fill="x", padx=14, pady=10)

        # Botones exportación
        ctk.CTkButton(self,
                      text="≈  SAVE GIF",
                      fg_color="#13131f",
                      hover_color="#2a2a4a",
                      border_width=1,
                      border_color="#2a2a4a",
                      command=self._on_save_gif
                      ).pack(fill="x", padx=14, pady=(0, 4))

        ctk.CTkButton(self,
                      text="□  SAVE PNG",
                      fg_color="#13131f",
                      hover_color="#2a2a4a",
                      border_width=1,
                      border_color="#2a2a4a",
                      command=self._on_save_png
                      ).pack(fill="x", padx=14, pady=(0, 4))

        ctk.CTkButton(self,
                      text="↓  EXPORT CSV",
                      fg_color="#13131f",
                      hover_color="#2a2a4a",
                      border_width=1,
                      border_color="#2a2a4a",
                      command=self._on_export_csv
                      ).pack(fill="x", padx=14)

        ctk.CTkFrame(self, height=1,
                     fg_color="#1a1a2e").pack(fill="x", padx=14, pady=10)

        # System Health
        row_health = ctk.CTkFrame(self, fg_color="transparent")
        row_health.pack(fill="x", padx=14)

        ctk.CTkLabel(row_health,
                     text="●",
                     text_color="#66ff99",
                     width=14
                     ).pack(side="left")

        ctk.CTkLabel(row_health,
                     text="System Health: Nominal",
                     font=ctk.CTkFont(size=10),
                     text_color="#666888"
                     ).pack(side="left")

    def _make_slider(self, label, variable, from_, to, unit, decimals=1):
        frame = ctk.CTkFrame(self, fg_color="transparent")
        frame.pack(fill="x", padx=14, pady=4)

        top = ctk.CTkFrame(frame, fg_color="transparent")
        top.pack(fill="x")

        ctk.CTkLabel(top,
                     text=label,
                     font=ctk.CTkFont(size=11),
                     text_color="#aaaacc"
                     ).pack(side="left")

        val_label = ctk.CTkLabel(top,
                                 text=f"{variable.get():.{decimals}f}{unit}",
                                 font=ctk.CTkFont(size=11, weight="bold"),
                                 text_color="#4fc3f7")
        val_label.pack(side="right")

        def on_slide(val):
            val_label.configure(
                text=f"{float(val):.{decimals}f}{unit}")

        ctk.CTkSlider(frame,
                      from_=from_,
                      to=to,
                      variable=variable,
                      command=on_slide
                      ).pack(fill="x", pady=(2, 0))

    def _on_escenario_change(self, choice):
        if choice in ESCENARIOS:
            datos = ESCENARIOS[choice]
            self.T0_var.set(datos["T0"])
            self.Ta_var.set(datos["Ta"])
            self.k_var.set(datos["k"])

    def _run(self):
        try:
            params = {
                "T0":        self.T0_var.get(),
                "Ta":        self.Ta_var.get(),
                "k":         self.k_var.get(),
                "t_max":     float(self.tmax_var.get()),
                "n_puntos":  int(self.npts_var.get()),
                "T_target":  float(self.target_var.get()),
                "escenario": self.escenario_var.get(),
            }
            self._on_run(params)
        except ValueError as e:
            print(f"[Sidebar] Error en parámetros: {e}")

    def get_params(self):
        return {
            "T0":        self.T0_var.get(),
            "Ta":        self.Ta_var.get(),
            "k":         self.k_var.get(),
            "t_max":     float(self.tmax_var.get()),
            "n_puntos":  int(self.npts_var.get()),
            "T_target":  float(self.target_var.get()),
            "escenario": self.escenario_var.get(),
        }