# core/gif_worker.py

from PySide6.QtCore import QThread, Signal
from src.animacion import generar_gif

class GifWorker(QThread):
    """
    Genera el GIF en un hilo separado.
    La UI sigue respondiendo mientras se procesa.
    """
    finished = Signal(str)   # emite la ruta cuando termina
    progress = Signal(int)   # emite 0-100 para barra de progreso (opcional)

    def __init__(self, params: dict, parent=None):
        super().__init__(parent)
        self.params = params

    def run(self):
        try:
            ruta = generar_gif(
                self.params,
                ruta_salida="gifs/enfriamiento.gif",
                fps=24,
                n_frames=100
            )
            self.finished.emit(ruta)
        except Exception as e:
            self.finished.emit(f"ERROR: {e}")