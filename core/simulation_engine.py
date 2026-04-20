from PySide6.QtCore import QObject, Property, Signal, Slot, QTimer
from src.simulacion  import ejecutar_simulacion
from src.exportador  import guardar_png, guardar_csv
from src.modelo      import ESCENARIOS
import json

class SimulationEngine(QObject):

    # ── Señales → notifican a QML ──────────────────────────────────────────
    resultsReady     = Signal()           # simulación terminó
    gifSaved         = Signal(str)        # ruta del GIF listo
    pngSaved         = Signal(str)        # ruta del PNG guardado
    errorOcurred     = Signal(str)        # mensaje de error a mostrar en UI
    liveDataUpdated  = Signal()           # actualiza termómetro en tiempo real

    def __init__(self, parent=None):
        super().__init__(parent)
        self._resultado   = {}
        self._params      = {}
        self._is_running  = False

        # Parámetros con valores default (igual al diseño)
        self._T0       = 95.0
        self._Ta       = 22.0
        self._k        = 0.045
        self._t_max    = 120.0
        self._n_puntos = 500
        self._T_target = 45.0
        self._escenario = "Coffee Cooling (Ceramic)"

        # Valores de salida
        self._current_temp    = 95.0
        self._t_estimado      = 0.0
        self._T_final         = 0.0
        self._tabla_log       = []
        self._scenario_summary = ""
        self._chart_path       = "" 
        self._delta_rate       = 0.0

        # Timer para animación live del termómetro (opcional)
        self._live_timer = QTimer(self)
        self._live_timer.timeout.connect(self._tick_live)
        self._live_index = 0

    # ── Propiedades de ENTRADA (QML → Python) ─────────────────────────────

    T0Changed      = Signal(float)
    TaChanged      = Signal(float)
    kChanged       = Signal(float)
    tMaxChanged    = Signal(float)
    nPuntosChanged = Signal(int)
    tTargetChanged = Signal(float)
    escenarioChanged = Signal(str)

    @Property(float, notify=T0Changed)
    def T0(self): return self._T0
    @T0.setter
    def T0(self, v):
        if self._T0 != v:
            self._T0 = v; self.T0Changed.emit(v)

    @Property(float, notify=TaChanged)
    def Ta(self): return self._Ta
    @Ta.setter
    def Ta(self, v):
        if self._Ta != v:
            self._Ta = v; self.TaChanged.emit(v)

    @Property(float, notify=kChanged)
    def k(self): return self._k
    @k.setter
    def k(self, v):
        if self._k != v:
            self._k = v; self.kChanged.emit(v)

    @Property(float, notify=tMaxChanged)
    def tMax(self): return self._t_max
    @tMax.setter
    def tMax(self, v):
        if self._t_max != v:
            self._t_max = v; self.tMaxChanged.emit(v)

    @Property(int, notify=nPuntosChanged)
    def nPuntos(self): return self._n_puntos
    @nPuntos.setter
    def nPuntos(self, v):
        if self._n_puntos != v:
            self._n_puntos = v; self.nPuntosChanged.emit(v)

    @Property(float, notify=tTargetChanged)
    def tTarget(self): return self._T_target
    @tTarget.setter
    def tTarget(self, v):
        if self._T_target != v:
            self._T_target = v; self.tTargetChanged.emit(v)

    @Property(str, notify=escenarioChanged)
    def escenario(self): return self._escenario
    @escenario.setter
    def escenario(self, v):
        if self._escenario != v:
            self._escenario = v
            # Auto-cargar parámetros del escenario seleccionado
            if v in ESCENARIOS:
                datos = ESCENARIOS[v]
                self.T0 = datos["T0"]
                self.Ta = datos["Ta"]
                self.k  = datos["k"]
            self.escenarioChanged.emit(v)

    # ── Propiedades de SALIDA (Python → QML) ──────────────────────────────

    currentTempChanged    = Signal(float)
    tEstimadoChanged      = Signal(float)
    tFinalChanged         = Signal(float)
    tablaLogChanged       = Signal()
    scenarioSummaryChanged = Signal(str)

    @Property(float, notify=currentTempChanged)
    def currentTemp(self): return self._current_temp

    @Property(float, notify=tEstimadoChanged)
    def tEstimado(self): return self._t_estimado

    @Property(float, notify=tFinalChanged)
    def tFinal(self): return self._T_final

    @Property(str, notify=scenarioSummaryChanged)
    def scenarioSummary(self): return self._scenario_summary

    @Property("QVariantList", notify=tablaLogChanged)
    def tablaLog(self): return self._tabla_log

    @Property("QVariantList", notify=resultsReady)
    def chartData(self):
        """Devuelve pares [t, T] para que QML dibuje la gráfica."""
        if not self._resultado:
            return []
        return [{"x": t, "y": T}
                for t, T in zip(self._resultado["t"], self._resultado["T"])]

    # ── Slots (QML → Python, acciones) ────────────────────────────────────

    @Slot()
    def runSimulation(self):
        try:
            self._params = {
                "T0": self._T0, "Ta": self._Ta,
                "k": self._k,   "t_max": self._t_max,
                "T_target": self._T_target,
            }
            self._resultado = ejecutar_simulacion(
                self._T0, self._Ta, self._k,
                self._t_max, self._n_puntos, self._T_target
            )
            # Generar imagen del chart y notificar cambios
            try:
                self._chart_path = guardar_png(self._resultado, self._params)
                self.chartImagePathChanged.emit(self._chart_path)
            except Exception:
                # No bloquear la simulación por errores al guardar imagen
                pass
            self.stepSizeChanged.emit(self.stepSize)
            # Actualizar salidas
            self._t_estimado = self._resultado.get("t_estimado") or 0.0
            self._T_final    = self._resultado["T_final"]
            self._tabla_log  = self._resultado["tabla_log"]
            self._scenario_summary = self._generar_summary()

            # Arrancar animación live del termómetro
            self._live_index = 0
            self._live_timer.start(50)  # tick cada 50ms

            self.tEstimadoChanged.emit(self._t_estimado)
            self.tFinalChanged.emit(self._T_final)
            self.tablaLogChanged.emit()
            self.scenarioSummaryChanged.emit(self._scenario_summary)
            self.resultsReady.emit()

        except Exception as e:
            self.errorOcurred.emit(str(e))

    @Slot()
    def resetState(self):
        self._live_timer.stop()
        self._resultado   = {}
        self._current_temp = self._T0
        self._t_estimado   = 0.0
        self._T_final      = 0.0
        self._tabla_log    = []
        self._scenario_summary = ""
        self.currentTempChanged.emit(self._current_temp)
        self.resultsReady.emit()

    @Slot()
    def savePng(self):
        if not self._resultado:
            self.errorOcurred.emit("Corre la simulación primero.")
            return
        ruta = guardar_png(self._resultado, self._params)
        self.pngSaved.emit(ruta)

    @Slot()
    def saveCsv(self):
        if not self._resultado:
            return
        guardar_csv(self._resultado, "data/resultados.csv")

    @Slot()
    def saveGif(self):
        """Lanza el worker en hilo separado para no congelar la UI."""
        if not self._resultado:
            self.errorOcurred.emit("Corre la simulación primero.")
            return
        from core.gif_worker import GifWorker
        self._gif_worker = GifWorker(self._params)
        self._gif_worker.finished.connect(self.gifSaved)
        self._gif_worker.start()

    # ── Helpers privados ───────────────────────────────────────────────────

    def _tick_live(self):
        """Mueve el termómetro frame a frame después de runSimulation."""
        T_list = self._resultado.get("T", [])
        if self._live_index < len(T_list):
            self._current_temp = T_list[self._live_index]
            self.currentTempChanged.emit(self._current_temp)
            self.liveDataUpdated.emit()
            self._live_index += 5   # avanza de 5 en 5 para mayor velocidad
        else:
            self._live_timer.stop()

    def _generar_summary(self) -> str:
        t_est = self._t_estimado
        frac  = "minutos" if t_est > 1 else "menos de un minuto"
        return (
            f'"{self._escenario} cooling. '
            f'T\u2080={self._T0}°C, T_ambiente={self._Ta}°C, k={self._k}. '
            f'Target de {self._T_target}°C alcanzado en {t_est:.1f} {frac}."'
        )

    @Slot('QVariant')
    def populateChart(self, series):
        """Llenar un `LineSeries` de QML con los datos de la última simulación.
        Se espera que `series` sea el objeto QML (LineSeries) pasado desde QML.
        """
        try:
            # series es un QObject expuesto desde QML; llamar a sus métodos desde Python
            series.clear()
            t_list = self._resultado.get("t", [])
            T_list = self._resultado.get("T", [])
            for t, T in zip(t_list, T_list):
                # append acepta (x, y)
                series.append(float(t), float(T))
        except Exception as e:
            # Emitir error para depuración en QML
            self.errorOcurred.emit(f"populateChart error: {e}")
        
chartImagePathChanged = Signal(str)
stepSizeChanged       = Signal(float)

@Property(str, notify=chartImagePathChanged)
def chartImagePath(self):
    return self._chart_path

@Property(float, notify=stepSizeChanged)
def stepSize(self):
    if not self._resultado:
        return 0.0
    return self._resultado.get("paso", 0.0)