# ─── Constantes del modelo ───────────────────────────────────────────────────
ESCENARIOS = {
    "Coffee Cooling (Ceramic)": {"k": 0.045, "T0": 95.0, "Ta": 22.0},
    "Electronic Device":        {"k": 0.08,  "T0": 75.0, "Ta": 25.0},
    "Metal Block":              {"k": 0.02,  "T0": 200.0, "Ta": 20.0},
}

# ─── EDO: dT/dt = -k(T - Ta) ─────────────────────────────────────────────────
def edo_enfriamiento(T, t, k, Ta):
    """
    Ecuación diferencial de Newton.
    T  : temperatura actual del objeto (°C)
    t  : tiempo (min)
    k  : constante de enfriamiento (1/min)
    Ta : temperatura ambiente (°C)
    Retorna: dT/dt
    """
    return -k * (T - Ta)

# ─── Solución analítica: T(t) = Ta + (T0 - Ta) * e^(-kt) ────────────────────
def solucion_analitica(t, T0, Ta, k):
    """
    Calcula la temperatura en el tiempo t de forma exacta.
    """
    import numpy as np
    return Ta + (T0 - Ta) * np.exp(-k * t)

# ─── Tiempo estimado para alcanzar temperatura objetivo ──────────────────────
def tiempo_para_temperatura(T_target, T0, Ta, k):
    """
    Despeja t de la solución analítica.
    Retorna None si T_target no es alcanzable.
    """
    import numpy as np
    if T_target <= Ta or T_target >= T0:
        return None
    return -np.log((T_target - Ta) / (T0 - Ta)) / k