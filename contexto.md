<img src="https://r2cdn.perplexity.ai/pplx-full-logo-primary-dark%402x.png" style="height:64px;margin-right:32px"/>

# ahora dame un resumen .md con el contexto del codigo creado

```markdown
# Enfriamiento de Newton — Resumen del Proyecto

## Descripción General
Simulador de escritorio del **Modelo de Enfriamiento de Newton** construido con:
- **Backend:** Python (numpy, scipy, matplotlib, pillow)
- **GUI:** PySide6 + QML
- **Arquitectura:** MVC — separación total entre lógica, puente y vista

---

## Estructura del Proyecto

```

enfriamiento_newton/
├── main.py                        \# Entry point
├── requirements.txt
├── src/                           \# Backend puro (Model)
│   ├── modelo.py
│   ├── simulacion.py
│   ├── animacion.py
│   └── exportador.py
├── core/                          \# Puente Python ↔ QML (Controller)
│   ├── simulation_engine.py
│   └── gif_worker.py
├── ui/                            \# Interfaz visual (View)
│   ├── main.qml
│   └── components/
│       ├── Thermometer.qml
│       ├── ParamSlider.qml
│       ├── LiveAnalytics.qml
│       └── CalcLogTable.qml
├── figures/                       \# PNGs exportados
├── gifs/                          \# GIFs exportados
└── data/                          \# CSVs exportados

```

---

## Archivos y Responsabilidades

### `src/modelo.py`
- Define la EDO: `dT/dt = -k(T - Ta)`
- Solución analítica: `T(t) = Ta + (T0 - Ta) * e^(-kt)`
- Función `tiempo_para_temperatura()` — despeja t dado un T objetivo
- Diccionario `ESCENARIOS` con presets (café, dispositivo electrónico, bloque metálico)

### `src/simulacion.py`
- Resuelve la EDO numéricamente con `scipy.integrate.odeint`
- Calcula derivada numérica `ΔT/Δt` con `numpy.gradient`
- Genera la tabla de log con muestreo al 10%
- Retorna un `dict` completo con: `t`, `T`, `dT_dt`, `t_estimado`, `T_final`, `tabla_log`, `paso`, `n_puntos`

### `src/animacion.py`
- Genera el GIF animado con `matplotlib.animation` + `PillowWriter`
- **Panel izquierdo:** termómetro visual con nivel y color dinámico (rojo caliente → azul frío)
- **Panel derecho:** curva T(t) dibujándose progresivamente
- Función `generar_gif(params, ruta_salida, fps, n_frames) → str`

### `src/exportador.py`
- `guardar_png()` — gráfica estática de alta calidad (150 dpi) para insertar en LaTeX
- `guardar_csv()` — exporta todos los puntos de la simulación

### `core/simulation_engine.py`
- Clase `SimulationEngine(QObject)` — puente principal Python ↔ QML
- **Propiedades de entrada** (QML escribe, Python lee): `T0`, `Ta`, `k`, `tMax`, `nPuntos`, `tTarget`, `escenario`
- **Propiedades de salida** (Python escribe, QML lee): `currentTemp`, `deltaRate`, `tEstimado`, `tFinal`, `tablaLog`, `scenarioSummary`, `chartImagePath`, `stepSize`
- **Slots** (QML puede llamar): `runSimulation()`, `resetState()`, `savePng()`, `saveCsv()`, `saveGif()`
- **Señales**: `resultsReady`, `gifSaved`, `pngSaved`, `errorOcurred`, `liveDataUpdated`
- `QTimer` interno que anima el termómetro en vivo frame a frame tras correr la simulación
- Al cambiar el dropdown de escenario, auto-carga los parámetros correspondientes

### `core/gif_worker.py`
- Clase `GifWorker(QThread)` — genera el GIF en hilo separado
- Evita que la UI se congele durante la generación
- Emite señal `finished(str)` con la ruta del archivo al terminar

### `ui/main.qml`
- Ventana principal `ApplicationWindow` (1140×820)
- **Header:** barra de navegación con menú FILE/EDIT/VIEW/TOOLS/HELP + botones RESET y EXPORT DATA
- **Sidebar izquierdo (240px):** sliders de T0, Ta, k — campos MAX TIME y RESOLUTION — dropdown de escenario — campo Target Threshold — botones RUN SIMULATION y RESET STATE
- **Centro:** cabecera con título + botones SAVE GIF / SAVE PNG — área de gráfica (Image recargada desde archivo PNG) — tabla Calculation Log
- **Panel derecho:** LiveAnalytics embebido
- Toasts de notificación para GIF guardado y errores
- Conexiones `Connections { target: engine }` para reaccionar a señales Python

### `ui/components/Thermometer.qml`
- Termómetro visual con tubo, nivel dinámico y bulbo
- Propiedades: `currentTemp`, `minTemp`, `maxTemp`
- Color interpolado: `Qt.rgba(ratio, 0.15, 1.0 - ratio, 1.0)` — rojo (caliente) → azul (frío)
- Animaciones suaves con `Behavior on height` y `Behavior on color`

### `ui/components/ParamSlider.qml`
- Slider reutilizable con label, valor actual y unidad
- Propiedades: `label`, `value`, `minVal`, `maxVal`, `decimals`, `unit`
- Emite señal `valueChanged(real)`

### `ui/components/LiveAnalytics.qml`
- Panel derecho completo con: termómetro, current flux, delta rate, tiempo estimado, temperatura final, scenario summary
- Propiedades: `currentTemp`, `deltaRate`, `tEstimado`, `tFinal`, `minTemp`, `maxTemp`, `summary`

### `ui/components/CalcLogTable.qml`
- Tabla de resultados numéricos con columnas: TIMESTAMP, TEMP(°C), ΔT/DT, STATUS
- Badges de color por status: INITIAL (azul), STABLE (gris), THRESHOLD (dorado)
- Propiedad: `tableData` — lista de objetos `{timestamp, temp, dT_dt, status}`

### `main.py`
- Inicializa `QGuiApplication` y `QQmlApplicationEngine`
- Registra `SimulationEngine` como contexto global `"engine"` accesible desde todo el QML
- Agrega ruta de importación `ui/` para los componentes QML
- Fuerza `matplotlib.use("Agg")` para evitar conflictos con el display de Qt

---

## Flujo de Datos

```

Usuario interactúa en QML
↓
Slot en SimulationEngine (core/)
↓
Funciones en src/ (modelo, simulacion, exportador)
↓
Señal emitida desde Python
↓
QML actualiza: gráfica + termómetro + analytics + tabla

```

---

## Ejecución

```bash
# Activar entorno virtual
venv\Scripts\activate          # Windows
source venv/bin/activate       # Mac/Linux

# Instalar dependencias
pip install PySide6 numpy scipy matplotlib pillow

# Ejecutar
python main.py
```


---

## Entregables que cubre el proyecto

| Entregable | Cómo se genera |
| :-- | :-- |
| Código fuente `.py` | `src/` + `core/` + `main.py` |
| Gráfica PNG | Botón SAVE PNG → `figures/grafica_t_vs_t.png` |
| GIF animado | Botón SAVE GIF → `gifs/enfriamiento.gif` |
| CSV de datos | Botón EXPORT DATA → `data/resultados.csv` |
| Reporte LaTeX | `report/main.tex` (manual, usando las figuras generadas) |


---

## Dependencias

```
PySide6>=6.6
numpy>=1.26
scipy>=1.12
matplotlib>=3.8
pillow>=10.0
```

```
```

