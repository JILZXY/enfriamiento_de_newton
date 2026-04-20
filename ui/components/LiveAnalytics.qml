import QtQuick 2.15

Item {
    id: root
    width: 160
    height: 400

    property real currentTemp  : 95.0
    property real deltaRate    : -3.28
    property real tEstimado    : 0.0
    property real tFinal       : 0.0
    property real minTemp      : 22.0
    property real maxTemp      : 95.0
    property string summary    : ""

    Column {
        anchors.fill: parent
        spacing: 16

        // Título
        Text {
            text: "LIVE ANALYTICS"
            color: "#888aaa"
            font.pixelSize: 10
            font.letterSpacing: 2
        }

        // Termómetro visual
        Thermometer {
            anchors.horizontalCenter: parent.horizontalCenter
            currentTemp: root.currentTemp
            minTemp:     root.minTemp
            maxTemp:     root.maxTemp
        }

        // Current flux + delta
        Column {
            spacing: 2
            Text { text: "CURRENT FLUX";  color: "#666888"; font.pixelSize: 9; font.letterSpacing: 1 }
            Text {
                text: root.currentTemp.toFixed(1) + " °C"
                color: "#ffffff"
                font.pixelSize: 22
                font.bold: true
            }
            Text {
                text: "↘  " + root.deltaRate.toFixed(2)
                color: root.deltaRate < 0 ? "#ff6b6b" : "#66ff99"
                font.pixelSize: 11
                font.bold: true
            }
        }

        // Separador
        Rectangle { width: parent.width; height: 1; color: "#2a2a4a" }

        // Tiempo estimado
        Column {
            spacing: 2
            Text { text: "ESTIMATED TIME TO TARGET"; color: "#666888"; font.pixelSize: 9; font.letterSpacing: 1 }
            Row {
                spacing: 4
                Text {
                    text: root.tEstimado.toFixed(2)
                    color: "#ffffff"
                    font.pixelSize: 28
                    font.bold: true
                }
                Text {
                    text: "MIN"
                    color: "#888aaa"
                    font.pixelSize: 11
                    anchors.bottom: parent.bottom
                    anchors.bottomMargin: 6
                }
            }
        }

        // Temperatura final
        Column {
            spacing: 2
            Text { text: "FINAL TEMPERATURE"; color: "#666888"; font.pixelSize: 9; font.letterSpacing: 1 }
            Row {
                spacing: 4
                Text {
                    text: root.tFinal.toFixed(2)
                    color: "#ffffff"
                    font.pixelSize: 22
                    font.bold: true
                }
                Text {
                    text: "°C"
                    color: "#888aaa"
                    font.pixelSize: 11
                    anchors.bottom: parent.bottom
                    anchors.bottomMargin: 4
                }
            }
        }

        // Separador
        Rectangle { width: parent.width; height: 1; color: "#2a2a4a" }

        // Scenario Summary
        Column {
            spacing: 4
            width: parent.width

            Text { text: "SCENARIO SUMMARY"; color: "#666888"; font.pixelSize: 9; font.letterSpacing: 1 }
            Rectangle {
                width: parent.width
                height: summaryText.implicitHeight + 16
                color: "#13131f"
                radius: 6
                border.color: "#2a2a4a"
                border.width: 1

                Text {
                    id: summaryText
                    anchors { fill: parent; margins: 8 }
                    text: root.summary
                    color: "#aaaacc"
                    font.pixelSize: 10
                    wrapMode: Text.WordWrap
                }
            }
        }
    }
}