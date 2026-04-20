import QtQuick 2.15
import QtQuick.Controls 2.15
import QtQuick.Layouts 1.15

ApplicationWindow {
    id: window
    visible: true
    width: 1140; height: 820
    title: "Clinical Simulator — Newton's Cooling"
    color: "#0d0d1a"

    // ── Barra superior ──────────────────────────────────────────────────────
    header: Rectangle {
        width: parent.width
        height: 44
        color: "#0d0d1a"
        border.color: "#1a1a2e"
        border.width: 1

        Row {
            anchors.verticalCenter: parent.verticalCenter
            anchors.left: parent.left
            anchors.leftMargin: 16
            spacing: 20

            Text {
                text: "CLINICAL SIMULATOR"
                color: "#ffffff"
                font.pixelSize: 13
                font.bold: true
                font.letterSpacing: 1
            }

            Repeater {
                model: ["FILE", "EDIT", "VIEW", "TOOLS", "HELP"]
                delegate: Item {
                    width: menuLabel.implicitWidth
                    height: 44

                    Text {
                        id: menuLabel
                        text: modelData
                        color: index === 0 ? "#4fc3f7" : "#888aaa"
                        font.pixelSize: 11
                        font.letterSpacing: 1
                        anchors.centerIn: parent
                    }
                    // Subrayado en FILE
                    Rectangle {
                        visible: index === 0
                        anchors.bottom: parent.bottom
                        width: parent.width
                        height: 2
                        color: "#4fc3f7"
                    }
                }
            }
        }

        // Botones derecha: RESET + EXPORT DATA
        Row {
            anchors.verticalCenter: parent.verticalCenter
            anchors.right: parent.right
            anchors.rightMargin: 16
            spacing: 12

            Text {
                text: "RESET"
                color: "#888aaa"
                font.pixelSize: 11
                font.letterSpacing: 1
                anchors.verticalCenter: parent.verticalCenter

                MouseArea {
                    anchors.fill: parent
                    onClicked: engine.resetState()
                }
            }

            Rectangle {
                width: 110; height: 28
                radius: 4
                color: "#4fc3f7"

                Text {
                    anchors.centerIn: parent
                    text: "EXPORT DATA"
                    color: "#0d0d1a"
                    font.pixelSize: 10
                    font.bold: true
                    font.letterSpacing: 1
                }
                MouseArea {
                    anchors.fill: parent
                    onClicked: engine.saveCsv()
                }
            }
        }
    }

    // ── Layout principal: sidebar + contenido ───────────────────────────────
    RowLayout {
        anchors.fill: parent
        spacing: 0

        // ── SIDEBAR IZQUIERDO ─────────────────────────────────────────────
        Rectangle {
            Layout.preferredWidth: 240
            Layout.fillHeight: true
            color: "#0d0d1a"
            border.color: "#1a1a2e"
            border.width: 1

            ScrollView {
                anchors.fill: parent
                anchors.margins: 16
                clip: true

                Column {
                    width: 208
                    spacing: 20

                    // Título sidebar
                    Column {
                        spacing: 2
                        Text {
                            text: "The Clinical Lens"
                            color: "#ffffff"
                            font.pixelSize: 15
                            font.bold: true
                        }
                        Text {
                            text: "THERMAL DYNAMICS ENGINE"
                            color: "#555577"
                            font.pixelSize: 9
                            font.letterSpacing: 2
                        }
                    }

                    // Separador
                    Rectangle { width: 208; height: 1; color: "#1a1a2e" }

                    // Título sección parámetros
                    Text {
                        text: "MODEL PARAMETERS"
                        color: "#888aaa"
                        font.pixelSize: 10
                        font.letterSpacing: 2
                    }

                    // Sliders de parámetros
                    ParamSlider {
                        label: "Initial Temp (T₀)"
                        value: engine.T0
                        minVal: 30.0; maxVal: 200.0
                        decimals: 1; unit: "°C"
                        onValueChanged: engine.T0 = newVal
                    }

                    ParamSlider {
                        label: "Ambient Temp (Ta)"
                        value: engine.Ta
                        minVal: 0.0; maxVal: 50.0
                        decimals: 1; unit: "°C"
                        onValueChanged: engine.Ta = newVal
                    }

                    ParamSlider {
                        label: "Cooling Constant (k)"
                        value: engine.k
                        minVal: 0.001; maxVal: 0.5
                        decimals: 3; unit: ""
                        onValueChanged: engine.k = newVal
                    }

                    // MAX TIME y RESOLUTION
                    Row {
                        spacing: 8
                        width: 208

                        Column {
                            spacing: 4
                            Text { text: "MAX TIME"; color: "#888aaa"; font.pixelSize: 9; font.letterSpacing: 1 }
                            Rectangle {
                                width: 96; height: 32
                                color: "#13131f"
                                radius: 4
                                border.color: "#2a2a4a"; border.width: 1

                                TextInput {
                                    anchors { fill: parent; margins: 8 }
                                    text: engine.tMax.toString()
                                    color: "#ffffff"
                                    font.pixelSize: 12
                                    verticalAlignment: TextInput.AlignVCenter
                                    onEditingFinished: engine.tMax = parseFloat(text)
                                }
                                Text {
                                    anchors.right: parent.right
                                    anchors.rightMargin: 8
                                    anchors.verticalCenter: parent.verticalCenter
                                    text: "min"; color: "#555577"; font.pixelSize: 10
                                }
                            }
                        }

                        Column {
                            spacing: 4
                            Text { text: "RESOLUTION"; color: "#888aaa"; font.pixelSize: 9; font.letterSpacing: 1 }
                            Rectangle {
                                width: 96; height: 32
                                color: "#13131f"; radius: 4
                                border.color: "#2a2a4a"; border.width: 1

                                TextInput {
                                    anchors { fill: parent; margins: 8 }
                                    text: engine.nPuntos.toString()
                                    color: "#ffffff"
                                    font.pixelSize: 12
                                    verticalAlignment: TextInput.AlignVCenter
                                    onEditingFinished: engine.nPuntos = parseInt(text)
                                }
                                Text {
                                    anchors.right: parent.right
                                    anchors.rightMargin: 8
                                    anchors.verticalCenter: parent.verticalCenter
                                    text: "pts"; color: "#555577"; font.pixelSize: 10
                                }
                            }
                        }
                    }

                    // Scenario dropdown
                    Column {
                        spacing: 4
                        width: 208

                        Text { text: "Simulation Scenario"; color: "#aaaacc"; font.pixelSize: 11 }

                        ComboBox {
                            width: 208
                            model: ["Coffee Cooling (Ceramic)", "Electronic Device", "Metal Block"]
                            currentIndex: 0
                            onCurrentTextChanged: engine.escenario = currentText

                            contentItem: Text {
                                leftPadding: 10
                                text: parent.displayText
                                color: "#ffffff"
                                font.pixelSize: 12
                                verticalAlignment: Text.AlignVCenter
                            }
                            background: Rectangle {
                                color: "#13131f"; radius: 4
                                border.color: "#2a2a4a"; border.width: 1
                            }
                        }
                    }

                    // Target Threshold
                    Column {
                        spacing: 4
                        width: 208

                        Text { text: "Target Threshold"; color: "#aaaacc"; font.pixelSize: 11 }

                        Rectangle {
                            width: 208; height: 36
                            color: "#13131f"; radius: 4
                            border.color: "#2a2a4a"; border.width: 1

                            TextInput {
                                anchors { fill: parent; leftMargin: 10; rightMargin: 36; topMargin: 8; bottomMargin: 8 }
                                text: engine.tTarget.toString()
                                color: "#ffffff"
                                font.pixelSize: 13
                                onEditingFinished: engine.tTarget = parseFloat(text)
                            }
                            Text {
                                anchors.right: parent.right
                                anchors.rightMargin: 10
                                anchors.verticalCenter: parent.verticalCenter
                                text: "°C"; color: "#555577"; font.pixelSize: 12
                            }
                        }
                    }

                    // Separador
                    Rectangle { width: 208; height: 1; color: "#1a1a2e" }

                    // Botón RUN SIMULATION
                    Rectangle {
                        width: 208; height: 44
                        radius: 4
                        color: "#1565c0"

                        Row {
                            anchors.centerIn: parent
                            spacing: 8
                            Text { text: "▶"; color: "#ffffff"; font.pixelSize: 12 }
                            Text {
                                text: "RUN SIMULATION"
                                color: "#ffffff"
                                font.pixelSize: 11
                                font.bold: true
                                font.letterSpacing: 1
                            }
                        }

                        MouseArea {
                            anchors.fill: parent
                            cursorShape: Qt.PointingHandCursor
                            onClicked: engine.runSimulation()
                        }
                    }

                    // Botón RESET STATE
                    Rectangle {
                        width: 208; height: 40
                        radius: 4
                        color: "#13131f"
                        border.color: "#2a2a4a"; border.width: 1

                        Row {
                            anchors.centerIn: parent
                            spacing: 8
                            Text { text: "↺"; color: "#888aaa"; font.pixelSize: 13 }
                            Text {
                                text: "RESET STATE"
                                color: "#888aaa"
                                font.pixelSize: 11
                                font.letterSpacing: 1
                            }
                        }

                        MouseArea {
                            anchors.fill: parent
                            cursorShape: Qt.PointingHandCursor
                            onClicked: engine.resetState()
                        }
                    }

                    // Separador
                    Rectangle { width: 208; height: 1; color: "#1a1a2e" }

                    // System Health + Docs
                    Row {
                        spacing: 8
                        Rectangle { width: 8; height: 8; radius: 4; color: "#66ff99"; anchors.verticalCenter: parent.verticalCenter }
                        Text { text: "System Health: Nominal"; color: "#666888"; font.pixelSize: 10 }
                    }
                    Row {
                        spacing: 8
                        Rectangle { width: 8; height: 8; radius: 4; color: "#4fc3f7"; anchors.verticalCenter: parent.verticalCenter }
                        Text { text: "Documentation"; color: "#666888"; font.pixelSize: 10 }
                    }
                }
            }
        }

        // ── CONTENIDO CENTRAL ─────────────────────────────────────────────
        Column {
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: 0

            // Cabecera del área central
            Rectangle {
                width: parent.width
                height: 70
                color: "#0d0d1a"
                border.color: "#1a1a2e"; border.width: 1

                Row {
                    anchors.verticalCenter: parent.verticalCenter
                    anchors.left: parent.left
                    anchors.leftMargin: 20
                    anchors.right: btnRow.left
                    anchors.rightMargin: 20
                    spacing: 0

                    Column {
                        spacing: 4
                        Text {
                            text: "Thermal Decay Analysis"
                            color: "#ffffff"
                            font.pixelSize: 22
                            font.bold: true
                        }
                        Text {
                            text: "Newton's Law of Cooling  •  Differential Equation Solver v4.2"
                            color: "#555577"
                            font.pixelSize: 11
                            font.italic: true
                        }
                    }
                }

                // Botones SAVE GIF / SAVE PNG
                Row {
                    id: btnRow
                    anchors.verticalCenter: parent.verticalCenter
                    anchors.right: parent.right
                    anchors.rightMargin: 20
                    spacing: 10

                    Rectangle {
                        width: 100; height: 32; radius: 4
                        color: "#13131f"
                        border.color: "#2a2a4a"; border.width: 1

                        Row {
                            anchors.centerIn: parent; spacing: 6
                            Text { text: "≈"; color: "#888aaa"; font.pixelSize: 14 }
                            Text { text: "SAVE GIF"; color: "#888aaa"; font.pixelSize: 10; font.letterSpacing: 1 }
                        }
                        MouseArea {
                            anchors.fill: parent
                            cursorShape: Qt.PointingHandCursor
                            onClicked: engine.saveGif()
                        }
                    }

                    Rectangle {
                        width: 100; height: 32; radius: 4
                        color: "#13131f"
                        border.color: "#2a2a4a"; border.width: 1

                        Row {
                            anchors.centerIn: parent; spacing: 6
                            Text { text: "□"; color: "#888aaa"; font.pixelSize: 14 }
                            Text { text: "SAVE PNG"; color: "#888aaa"; font.pixelSize: 10; font.letterSpacing: 1 }
                        }
                        MouseArea {
                            anchors.fill: parent
                            cursorShape: Qt.PointingHandCursor
                            onClicked: engine.savePng()
                        }
                    }
                }
            }
            
                        // ── Área gráfica + panel analytics ──────────────────────────
            Row {
                width: parent.width
                height: 420
                spacing: 0

                // Gráfica central con matplotlib embebido
                Rectangle {
                    width: parent.width - 180
                    height: parent.height
                    color: "#0d0d1a"
                    border.color: "#1a1a2e"
                    border.width: 1

                    // Imagen de la gráfica generada por matplotlib
                    // Se actualiza cada vez que engine emite resultsReady
                    Image {
                        id: chartImage
                        anchors.fill: parent
                        anchors.margins: 8
                        fillMode: Image.PreserveAspectFit
                        source: engine.chartImagePath
                        cache: false

                        // Placeholder cuando no hay simulación
                        Text {
                            anchors.centerIn: parent
                            visible: chartImage.source === ""
                            text: "Corre la simulación para ver la gráfica"
                            color: "#333355"
                            font.pixelSize: 13
                        }
                    }
                }

                // Panel Live Analytics derecho
                Rectangle {
                    width: 180
                    height: parent.height
                    color: "#0d0d1a"
                    border.color: "#1a1a2e"
                    border.width: 1

                    LiveAnalytics {
                        anchors.fill: parent
                        anchors.margins: 14
                        currentTemp : engine.currentTemp
                        deltaRate   : engine.deltaRate
                        tEstimado   : engine.tEstimado
                        tFinal      : engine.tFinal
                        minTemp     : engine.Ta
                        maxTemp     : engine.T0
                        summary     : engine.scenarioSummary
                    }
                }
            }

            // ── Tabla Calculation Log ────────────────────────────────────
            Rectangle {
                width: parent.width
                height: 280
                color: "#0d0d1a"
                border.color: "#1a1a2e"
                border.width: 1

                Column {
                    anchors.fill: parent
                    anchors.margins: 16
                    spacing: 10

                    // Encabezado del log
                    Row {
                        width: parent.width

                        Text {
                            text: "CALCULATION LOG (SAMPLING 10%)"
                            color: "#888aaa"
                            font.pixelSize: 10
                            font.letterSpacing: 2
                        }

                        Text {
                            anchors.right: parent.right
                            text: "Total Points: " + engine.nPuntos +
                                  "  |  Step: " + engine.stepSize.toFixed(2) + "min"
                            color: "#555577"
                            font.pixelSize: 10
                        }
                    }

                    // Tabla
                    CalcLogTable {
                        width: parent.width
                        tableData: engine.tablaLog
                    }
                }
            }
        }

        // ── PANEL DERECHO (Generate PDF) ──────────────────────────────────
        // Nota: este botón vive dentro de LiveAnalytics.qml ya incluido arriba.
        // Si prefieres un panel separado, agrégalo aquí:
        Rectangle {
            Layout.preferredWidth: 0   // ya está embebido en LiveAnalytics
            Layout.fillHeight: true
            color: "transparent"
        }
    }

    // ── Conexiones con el engine ────────────────────────────────────────────
    Connections {
        target: engine

        // Cuando la simulación termina, forzar recarga de la imagen
        function onResultsReady() {
            chartImage.source = ""
            chartImage.source = "file:///" + engine.chartImagePath
        }

        // Notificación cuando el GIF se guardó
        function onGifSaved(ruta) {
            gifToast.message = "GIF guardado: " + ruta
            gifToast.visible = true
            gifToastTimer.restart()
        }

        // Notificación de error
        function onErrorOcurred(msg) {
            errorToast.message = msg
            errorToast.visible = true
            errorToastTimer.restart()
        }
    }

    // ── Toast de confirmación GIF ───────────────────────────────────────────
    Rectangle {
        id: gifToast
        property string message: ""
        visible: false
        anchors.bottom: parent.bottom
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.bottomMargin: 24
        width: toastText.implicitWidth + 32
        height: 40
        radius: 6
        color: "#1a3a1a"
        border.color: "#66ff99"
        border.width: 1
        z: 999

        Text {
            id: toastText
            anchors.centerIn: parent
            text: gifToast.message
            color: "#66ff99"
            font.pixelSize: 11
        }

        Timer {
            id: gifToastTimer
            interval: 3000
            onTriggered: gifToast.visible = false
        }
    }

    // ── Toast de error ──────────────────────────────────────────────────────
    Rectangle {
        id: errorToast
        property string message: ""
        visible: false
        anchors.bottom: parent.bottom
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.bottomMargin: 24
        width: errText.implicitWidth + 32
        height: 40
        radius: 6
        color: "#3a1a1a"
        border.color: "#ff6b6b"
        border.width: 1
        z: 999

        Text {
            id: errText
            anchors.centerIn: parent
            text: errorToast.message
            color: "#ff6b6b"
            font.pixelSize: 11
        }

        Timer {
            id: errorToastTimer
            interval: 3000
            onTriggered: errorToast.visible = false
        }
    }
}