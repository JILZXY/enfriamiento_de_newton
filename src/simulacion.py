import numpy as np
from scipy.integrate import odeint
from src.modelo import edo_enfriamiento, tiempo_para_temperatura

def ejecutar_simulacion(T0: float, Ta: float, k: float,
                        t_max: float, n_puntos: int,
                        T_target: float) -> dict:
    """
    Corre la simulación completa y devuelve un dict con todos
    los datos que necesitan la UI y el reporte.
    """
    t = np.linspace(0, t_max, n_puntos)

    # ── Resolver EDO numéricamente ──────────────────────────────────────────
    T_num = odeint(edo_enfriamiento, T0, t, args=(k, Ta)).flatten()

    # ── Derivada numérica (ΔT/Δt) para la tabla de log ─────────────────────
    dT_dt = np.gradient(T_num, t)

    # ── Tiempo estimado para alcanzar T_target ──────────────────────────────
    t_estimado = tiempo_para_temperatura(T_target, T0, Ta, k)

    # ── Temperatura final de la simulación ──────────────────────────────────
    T_final = float(T_num[-1])

    # ── Tabla de log (muestreo al 10%) ──────────────────────────────────────
    step = max(1, n_puntos // 10)
    indices_log = list(range(0, n_puntos, step))

    # Agregar el índice donde se alcanza T_target si existe
    if t_estimado is not None and t_estimado <= t_max:
        idx_target = int(np.argmin(np.abs(t - t_estimado)))
        if idx_target not in indices_log:
            indices_log.append(idx_target)
            indices_log.sort()

    tabla_log = []
    for i in indices_log:
        if i >= n_puntos:
            continue
        status = "INITIAL" if i == 0 else \
                 "THRESHOLD" if (t_estimado and abs(t[i] - t_estimado) < (t_max / n_puntos * 2)) else \
                 "STABLE"
        tabla_log.append({
            "timestamp": round(float(t[i]), 2),
            "temp":      round(float(T_num[i]), 3),
            "dT_dt":     round(float(dT_dt[i]), 3),
            "status":    status,
        })

    return {
        "t":           t.tolist(),
        "T":           T_num.tolist(),
        "dT_dt":       dT_dt.tolist(),
        "t_estimado":  round(t_estimado, 2) if t_estimado else None,
        "T_final":     round(T_final, 2),
        "tabla_log":   tabla_log,
        "paso":        round(t_max / n_puntos, 4),
        "n_puntos":    n_puntos,
    }