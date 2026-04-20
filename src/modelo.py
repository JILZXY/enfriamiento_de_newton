ESCENARIOS = {
    "Coffee Cooling (Ceramic)": {"k": 0.045, "T0": 95.0,  "Ta": 22.0},
    "Electronic Device":        {"k": 0.08,  "T0": 75.0,  "Ta": 25.0},
    "Metal Block":              {"k": 0.02,  "T0": 200.0, "Ta": 20.0},
}

def edo_enfriamiento(T, t, k, Ta):
    """dT/dt = -k(T - Ta)"""
    return -k * (T - Ta)

def solucion_analitica(t, T0, Ta, k):
    import numpy as np
    return Ta + (T0 - Ta) * np.exp(-k * t)

def tiempo_para_temperatura(T_target, T0, Ta, k):
    import numpy as np
    if T_target <= Ta or T_target >= T0:
        return None
    return -np.log((T_target - Ta) / (T0 - Ta)) / k