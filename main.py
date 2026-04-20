# main.py

import sys
import os
from PySide6.QtGui     import QGuiApplication
from PySide6.QtQml     import QQmlApplicationEngine
from PySide6.QtCore    import QUrl
from core.simulation_engine import SimulationEngine

def main():
    # Necesario para que matplotlib funcione sin display en algunos sistemas
    import matplotlib
    matplotlib.use("Agg")

    app = QGuiApplication(sys.argv)
    app.setApplicationName("Clinical Simulator")
    app.setOrganizationName("Newton Lab")

    # Crear el engine de simulación (backend)
    sim_engine = SimulationEngine()

    # Crear el engine QML
    qml_engine = QQmlApplicationEngine()

    # Registrar el backend como contexto global accesible desde QML como "engine"
    qml_engine.rootContext().setContextProperty("engine", sim_engine)

    # Registrar los componentes QML personalizados
    qml_engine.addImportPath(os.path.join(os.path.dirname(__file__), "ui"))

    # Cargar la pantalla principal
    qml_file = os.path.join(os.path.dirname(__file__), "ui", "main.qml")
    qml_engine.load(QUrl.fromLocalFile(qml_file))

    if not qml_engine.rootObjects():
        print("[ERROR] No se pudo cargar main.qml")
        sys.exit(-1)

    sys.exit(app.exec())

if __name__ == "__main__":
    main()