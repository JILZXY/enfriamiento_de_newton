"""Funciones de exportación: guardar gráfico y resultados.

Se implementa aquí una versión ligera que no importa otros módulos
del paquete para evitar importaciones circulares con `core`.
"""

from __future__ import annotations
import os
import csv
from typing import Dict, Any

def guardar_png(resultado: Dict[str, Any], params: Dict[str, Any],
                ruta_salida: str = "figures/chart.png") -> str:
    """Dibuja T(t) y guarda un PNG. Retorna la ruta del archivo.
    Implementación sencilla para la UI y reporting.
    """
    import matplotlib.pyplot as plt

    # Asegurar carpeta de salida (usar ruta absoluta)
    abs_path = os.path.abspath(ruta_salida)
    os.makedirs(os.path.dirname(abs_path) or ".", exist_ok=True)
    t = resultado.get("t", [])
    T = resultado.get("T", [])

    fig, ax = plt.subplots(figsize=(6, 3.5))
    ax.plot(t, T, color="#d9534f", linewidth=2)
    ax.set_xlabel("Tiempo (min)")
    ax.set_ylabel("Temperatura (°C)")
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(abs_path, dpi=150)
    plt.close(fig)
    # Devolver ruta absoluta con forward slashes para compatibilidad con QML
    return abs_path.replace('\\', '/')


def guardar_csv(resultado: Dict[str, Any], ruta_salida: str = "data/resultados.csv") -> str:
    """Guarda `resultado` en CSV con columnas t,T,dT_dt.
    Retorna la ruta del archivo creado.
    """
    abs_path = os.path.abspath(ruta_salida)
    os.makedirs(os.path.dirname(abs_path) or ".", exist_ok=True)
    t_list = resultado.get("t", [])
    T_list = resultado.get("T", [])
    dT_dt = resultado.get("dT_dt", [None] * len(t_list))

    with open(ruta_salida, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["t", "T", "dT_dt"])
        for i in range(len(t_list)):
            writer.writerow([t_list[i], T_list[i] if i < len(T_list) else "", dT_dt[i] if i < len(dT_dt) else ""])

    return abs_path.replace('\\', '/')


__all__ = ["guardar_png", "guardar_csv"]