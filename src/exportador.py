import matplotlib.pyplot as plt
import numpy as np
import csv, os

def guardar_png(resultado: dict, params: dict,
                ruta: str = "figures/grafica_t_vs_t.png"):
    """Exporta gráfica estática de alta calidad para el reporte LaTeX."""
    t   = np.array(resultado["t"])
    T   = np.array(resultado["T"])
    Ta  = params["Ta"]
    T_target = params.get("T_target")
    t_est    = resultado.get("t_estimado")

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(t, T, color="#1e90ff", linewidth=2, label="T(t) simulada")
    ax.axhline(Ta, color="#ff6b6b", linestyle="--",
               linewidth=1.2, label=f"$T_a$ = {Ta}°C")
    if t_est and T_target:
        ax.axvline(t_est, color="#ffd700", linestyle=":", linewidth=1.2,
                   label=f"Target alcanzado: {t_est} min")
        ax.scatter([t_est], [T_target], color="#ffd700", zorder=5)
    ax.set_xlabel("Tiempo (min)")
    ax.set_ylabel("Temperatura (°C)")
    ax.set_title("Enfriamiento de Newton — T(t) vs Tiempo")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    fig.savefig(ruta, dpi=150)
    plt.close(fig)
    return ruta

def guardar_csv(resultado: dict, ruta: str = "data/resultados.csv"):
    """Exporta todos los puntos de la simulación a CSV."""
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["tiempo_min", "temperatura_C", "dT_dt"])
        for t, T, dT in zip(resultado["t"], resultado["T"], resultado["dT_dt"]):
            writer.writerow