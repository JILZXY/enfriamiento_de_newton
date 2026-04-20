import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation, PillowWriter
from src.simulacion import ejecutar_simulacion

def _temp_a_color(temp, T_min, T_max):
    """Interpola color: azul (frío) → rojo (caliente)"""
    ratio = np.clip((temp - T_min) / (T_max - T_min), 0, 1)
    return (ratio, 0.15, 1.0 - ratio)

def generar_gif(params: dict, ruta_salida: str = "gifs/enfriamiento.gif",
                fps: int = 30, n_frames: int = 120) -> str:
    """
    Genera el GIF animado con:
      - Panel izquierdo: termómetro visual con cambio de color
      - Panel derecho:   curva T(t) dibujándose progresivamente
    Retorna la ruta del archivo guardado.
    """
    T0  = params["T0"]
    Ta  = params["Ta"]
    k   = params["k"]
    t_max = params["t_max"]

    resultado = ejecutar_simulacion(T0, Ta, k, t_max, n_frames * 4, params.get("T_target", Ta + 5))
    t_arr = np.array(resultado["t"])
    T_arr = np.array(resultado["T"])

    # Submuestrear a n_frames para el GIF
    indices = np.linspace(0, len(t_arr) - 1, n_frames, dtype=int)
    t_gif = t_arr[indices]
    T_gif = T_arr[indices]

    fig, (ax_thermo, ax_chart) = plt.subplots(
        1, 2, figsize=(10, 5),
        facecolor="#1a1a2e"
    )
    fig.tight_layout(pad=3.0)

    def update(frame):
        ax_thermo.clear()
        ax_chart.clear()

        temp  = T_gif[frame]
        color = _temp_a_color(temp, Ta, T0)

        # ── Termómetro ──────────────────────────────────────────────────────
        ax_thermo.set_facecolor("#1a1a2e")
        ax_thermo.set_xlim(0, 1)
        ax_thermo.set_ylim(0, 1)
        ax_thermo.axis("off")

        # Tubo fondo
        ax_thermo.add_patch(patches.FancyBboxPatch(
            (0.38, 0.15), 0.24, 0.65,
            boxstyle="round,pad=0.02", color="#2a2a4a"
        ))
        # Nivel de mercurio
        nivel = 0.15 + 0.65 * ((temp - Ta) / (T0 - Ta))
        ax_thermo.add_patch(patches.FancyBboxPatch(
            (0.38, 0.15), 0.24, nivel,
            boxstyle="round,pad=0.02", color=color
        ))
        # Bulbo
        ax_thermo.add_patch(plt.Circle((0.5, 0.13), 0.1, color=color, zorder=5))
        # Temperatura actual
        ax_thermo.text(0.5, 0.88, f"{temp:.1f}°C",
                       ha="center", va="center", fontsize=15,
                       fontweight="bold", color=color)
        ax_thermo.text(0.5, 0.05, f"t = {t_gif[frame]:.1f} min",
                       ha="center", va="center", fontsize=9, color="#aaaacc")
        ax_thermo.set_title("Thermal State", color="white", fontsize=11, pad=8)

        # ── Gráfica progresiva ───────────────────────────────────────────────
        ax_chart.set_facecolor("#1a1a2e")
        ax_chart.plot(t_gif[:frame+1], T_gif[:frame+1],
                      color=color, linewidth=2.5)
        ax_chart.axhline(Ta, color="#4488ff", linestyle="--",
                         alpha=0.6, linewidth=1, label=f"Ta = {Ta}°C")
        ax_chart.set_xlim(0, t_max)
        ax_chart.set_ylim(Ta - 5, T0 + 5)
        ax_chart.set_xlabel("Tiempo (min)", color="#aaaacc")
        ax_chart.set_ylabel("Temperatura (°C)", color="#aaaacc")
        ax_chart.set_title("T(t) — Newton's Cooling", color="white", fontsize=11)
        ax_chart.tick_params(colors="#aaaacc")
        for spine in ax_chart.spines.values():
            spine.set_edgecolor("#333355")
        ax_chart.legend(facecolor="#1a1a2e", labelcolor="white", fontsize=8)

    anim = FuncAnimation(fig, update, frames=n_frames, interval=1000 // fps)
    anim.save(ruta_salida, writer=PillowWriter(fps=fps))
    plt.close(fig)
    print(f"[animacion] GIF guardado en: {ruta_salida}")
    return ruta_salida