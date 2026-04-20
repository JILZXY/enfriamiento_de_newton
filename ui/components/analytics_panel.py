# ui/components/analytics_panel.py

import customtkinter as ctk
import tkinter as tk

class AnalyticsPanel(ctk.CTkFrame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, width=190, corner_radius=8,
                         fg_color="#0d0d1a", **kwargs)
        self.pack_propagate(False)

        self._current_temp = 95.0
        self._min_temp     = 22.0
        self._max_temp     = 95.0
        self._anim_job     = None

        self._build()

    def _build(self):
        pad = {"padx": 14, "pady": 4}

        ctk.CTkLabel(self,
                     text="LIVE ANALYTICS",
                     font=ctk.CTkFont(size=9),
                     text_color="#888aaa").pack(padx=14, pady=(14, 4))

        # Termómetro Canvas
        self.thermo_canvas = tk.Canvas(self,
                                       width=60, height=180,
                                       bg="#0d0d1a",
                                       highlightthickness=0)
        self.thermo_canvas.pack(pady=8)
        self._draw_thermometer(self._current_temp)

        # Current Flux
        ctk.CTkLabel(self,
                     text="CURRENT FLUX",
                     font=ctk.CTkFont(size=9),
                     text_color="#666888").pack(padx=14, pady=(8, 0))

        self.flux_label = ctk.CTkLabel(self,
                                       text="-- °C",
                                       font=ctk.CTkFont(size=22, weight="bold"),
                                       text_color="#ffffff")
        self.flux_label.pack(padx=14, pady=(0, 0))

        self.delta_label = ctk.CTkLabel(self,
                                        text="↘  --",
                                        font=ctk.CTkFont(size=11, weight="bold"),
                                        text_color="#ff6b6b")
        self.delta_label.pack(padx=14, pady=(0, 4))

        # Separador
        ctk.CTkFrame(self, height=1,
                     fg_color="#1a1a2e").pack(fill="x", padx=14, pady=6)

        # Tiempo estimado
        ctk.CTkLabel(self,
                     text="ESTIMATED TIME TO TARGET",
                     font=ctk.CTkFont(size=9),
                     text_color="#666888").pack(padx=14, pady=(4, 0))

        self.time_label = ctk.CTkLabel(self,
                                       text="0.00 MIN",
                                       font=ctk.CTkFont(size=26, weight="bold"),
                                       text_color="#ffffff")
        self.time_label.pack(**pad)

        # Temperatura final
        ctk.CTkLabel(self,
                     text="FINAL TEMPERATURE",
                     font=ctk.CTkFont(size=9),
                     text_color="#666888").pack(padx=14, pady=(4, 0))

        self.final_label = ctk.CTkLabel(self,
                                        text="0.00 °C",
                                        font=ctk.CTkFont(size=20, weight="bold"),
                                        text_color="#ffffff")
        self.final_label.pack(**pad)

        # Separador
        ctk.CTkFrame(self, height=1,
                     fg_color="#1a1a2e").pack(fill="x", padx=14, pady=6)

        # Scenario Summary
        ctk.CTkLabel(self,
                     text="SCENARIO SUMMARY",
                     font=ctk.CTkFont(size=9),
                     text_color="#666888").pack(padx=14, pady=(4, 0))

        self.summary_box = ctk.CTkTextbox(self,
                                          height=110,
                                          font=ctk.CTkFont(size=10),
                                          fg_color="#13131f",
                                          text_color="#aaaacc",
                                          wrap="word",
                                          state="disabled")
        self.summary_box.pack(fill="x", padx=14, pady=4)

    # ── Termómetro ───────────────────────────────────────────────────────────

    def _temp_to_hex(self, temp):
        ratio = max(0.0, min(1.0, (temp - self._min_temp) /
                                   (self._max_temp - self._min_temp)))
        r = int(ratio * 220)
        b = int((1.0 - ratio) * 220)
        g = 30
        return f"#{r:02x}{g:02x}{b:02x}"

    def _draw_thermometer(self, temp):
        c     = self.thermo_canvas
        color = self._temp_to_hex(temp)
        ratio = max(0.0, min(1.0, (temp - self._min_temp) /
                                   (self._max_temp - self._min_temp)))
        c.delete("all")

        cx      = 30
        tube_x1 = 22;  tube_x2 = 38
        tube_y1 = 20;  tube_y2 = 148
        tube_h  = tube_y2 - tube_y1
        bulb_cy = 161; bulb_r  = 12

        # Fondo tubo
        c.create_rectangle(tube_x1, tube_y1, tube_x2, tube_y2,
                            fill="#2a2a4a", outline="")

        # Nivel de temperatura
        nivel_y = tube_y2 - int(tube_h * ratio)
        if nivel_y < tube_y2:
            c.create_rectangle(tube_x1, nivel_y,
                                tube_x2, tube_y2,
                                fill=color, outline="")

        # Tapa superior redondeada
        c.create_oval(tube_x1, tube_y1 - 5,
                      tube_x2, tube_y1 + 5,
                      fill="#2a2a4a", outline="")

        # Tapa inferior redondeada
        fill_bottom = color if ratio > 0.02 else "#2a2a4a"
        c.create_oval(tube_x1, tube_y2 - 5,
                      tube_x2, tube_y2 + 5,
                      fill=fill_bottom, outline="")

        # Bulbo
        c.create_oval(cx - bulb_r, bulb_cy - bulb_r,
                      cx + bulb_r, bulb_cy + bulb_r,
                      fill=color, outline="")

        # Temperatura arriba
        c.create_text(cx, 10,
                      text=f"{temp:.1f}°C",
                      fill=color,
                      font=("Arial", 9, "bold"))

    # ── API pública ──────────────────────────────────────────────────────────

    def update_results(self, resultado, params):
        self._min_temp = params["Ta"]
        self._max_temp = params["T0"]

        t_est = resultado.get("t_estimado") or 0.0
        t_fin = resultado.get("T_final", 0.0)
        dT    = resultado["dT_dt"][0] if resultado.get("dT_dt") else 0.0

        self.time_label.configure(text=f"{t_est:.2f} MIN")
        self.final_label.configure(text=f"{t_fin:.2f} °C")

        arrow = "↘" if dT < 0 else "↗"
        color = "#ff6b6b" if dT < 0 else "#66ff99"
        self.delta_label.configure(
            text=f"{arrow}  {dT:.3f}", text_color=color)

        summary = (
            f'"{params["escenario"]} cooling. '
            f'T\u2080={params["T0"]}°C, Ta={params["Ta"]}°C, '
            f'k={params["k"]}. '
            f'Target de {params["T_target"]}°C alcanzado '
            f'en {t_est:.1f} min."'
        )
        self.summary_box.configure(state="normal")
        self.summary_box.delete("1.0", "end")
        self.summary_box.insert("1.0", summary)
        self.summary_box.configure(state="disabled")

        # Arrancar animación
        self._animate_thermometer(resultado["T"])

    def _animate_thermometer(self, T_list):
        if self._anim_job:
            self.after_cancel(self._anim_job)
        step   = max(1, len(T_list) // 80)
        frames = T_list[::step]
        self._run_frame(frames, 0)

    def _run_frame(self, frames, index):
        if index >= len(frames):
            return
        temp = frames[index]
        self._current_temp = temp
        self.flux_label.configure(text=f"{temp:.1f} °C")
        self._draw_thermometer(temp)
        self._anim_job = self.after(50, self._run_frame, frames, index + 1)

    def reset(self):
        if self._anim_job:
            self.after_cancel(self._anim_job)
        self._current_temp = self._max_temp
        self._draw_thermometer(self._max_temp)
        self.flux_label.configure(text="-- °C")
        self.time_label.configure(text="0.00 MIN")
        self.final_label.configure(text="0.00 °C")
        self.delta_label.configure(text="↘  --")
        self.summary_box.configure(state="normal")
        self.summary_box.delete("1.0", "end")
        self.summary_box.configure(state="disabled")