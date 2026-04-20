# src/utils.py
# Funciones auxiliares generales

def celsius_a_fahrenheit(c):
    return c * 9/5 + 32

def fahrenheit_a_celsius(f):
    return (f - 32) * 5/9

def formatear_tiempo(minutos):
    """Convierte minutos a string legible. Ej: 90 → '1h 30min'"""
    if minutos < 60:
        return f"{minutos:.1f} min"
    horas = int(minutos // 60)
    mins  = minutos % 60
    return f"{horas}h {mins:.0f}min"