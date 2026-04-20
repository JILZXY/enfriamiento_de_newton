import QtQuick 2.15

Item {
    id: root
    width: 60
    height: 220

    property real currentTemp : 95.0
    property real minTemp     : 22.0
    property real maxTemp     : 95.0

    property real ratio: Math.max(0, Math.min(1,
        (currentTemp - minTemp) / (maxTemp - minTemp)))

    property color thermoColor: Qt.rgba(ratio, 0.15, 1.0 - ratio, 1.0)

    // Fondo del tubo
    Rectangle {
        id: tubeBg
        anchors.horizontalCenter: parent.horizontalCenter
        width: 24
        height: parent.height - 50
        y: 10
        radius: 12
        color: "#2a2a4a"
    }

    // Nivel dinámico con color
    Rectangle {
        anchors.horizontalCenter: parent.horizontalCenter
        width: 24
        height: Math.max(12, tubeBg.height * root.ratio)
        anchors.bottom: tubeBg.bottom
        anchors.bottomMargin: 4
        radius: 12
        color: root.thermoColor

        Behavior on height {
            NumberAnimation { duration: 500; easing.type: Easing.InOutQuad }
        }
        Behavior on color {
            ColorAnimation { duration: 500 }
        }
    }

    // Bulbo inferior
    Rectangle {
        width: 36; height: 36
        radius: 18
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.bottom: parent.bottom
        anchors.bottomMargin: 2
        color: root.thermoColor

        Behavior on color {
            ColorAnimation { duration: 500 }
        }
    }

    // Temperatura encima
    Text {
        anchors.top: parent.top
        anchors.horizontalCenter: parent.horizontalCenter
        text: root.currentTemp.toFixed(1) + "°C"
        color: root.thermoColor
        font.pixelSize: 11
        font.bold: true

        Behavior on color {
            ColorAnimation { duration: 500 }
        }
    }
}