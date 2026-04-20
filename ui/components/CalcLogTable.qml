import QtQuick 2.15

Item {
    id: root
    width: parent.width
    height: headerRow.height + (tableData.count * 44)

    property var tableData: []   // lista de objetos {timestamp, temp, dT_dt, status}

    Column {
        anchors.fill: parent
        spacing: 0

        // Encabezado
        Row {
            id: headerRow
            width: parent.width
            height: 36
            spacing: 0

            Repeater {
                model: ["TIMESTAMP", "TEMP (°C)", "ΔT / DT", "STATUS"]
                delegate: Rectangle {
                    width: root.width / 4
                    height: 36
                    color: "#13131f"
                    border.color: "#2a2a4a"; border.width: 1

                    Text {
                        anchors.centerIn: parent
                        text: modelData
                        color: "#666888"
                        font.pixelSize: 10
                        font.letterSpacing: 1
                    }
                }
            }
        }

        // Filas de datos
        Repeater {
            model: root.tableData
            delegate: Row {
                width: root.width
                height: 44
                spacing: 0

                // Timestamp
                Rectangle {
                    width: root.width / 4; height: 44
                    color: index % 2 === 0 ? "#0d0d1a" : "#111120"
                    border.color: "#1a1a2e"; border.width: 1
                    Text {
                        anchors.centerIn: parent
                        text: modelData.timestamp.toFixed(2)
                        color: "#aaaacc"; font.pixelSize: 12
                    }
                }

                // Temperatura (resaltada si es threshold)
                Rectangle {
                    width: root.width / 4; height: 44
                    color: index % 2 === 0 ? "#0d0d1a" : "#111120"
                    border.color: "#1a1a2e"; border.width: 1
                    Text {
                        anchors.centerIn: parent
                        text: modelData.temp.toFixed(3)
                        color: modelData.status === "THRESHOLD" ? "#ffd700" :
                               modelData.status === "INITIAL"   ? "#4fc3f7" : "#ffffff"
                        font.pixelSize: 12
                        font.bold: modelData.status !== "STABLE"
                    }
                }

                // ΔT/DT
                Rectangle {
                    width: root.width / 4; height: 44
                    color: index % 2 === 0 ? "#0d0d1a" : "#111120"
                    border.color: "#1a1a2e"; border.width: 1
                    Text {
                        anchors.centerIn: parent
                        text: modelData.dT_dt.toFixed(3)
                        color: "#aaaacc"; font.pixelSize: 12
                    }
                }

                // Status badge
                Rectangle {
                    width: root.width / 4; height: 44
                    color: index % 2 === 0 ? "#0d0d1a" : "#111120"
                    border.color: "#1a1a2e"; border.width: 1

                    Rectangle {
                        anchors.centerIn: parent
                        width: badgeText.implicitWidth + 14
                        height: 20
                        radius: 4
                        color: modelData.status === "THRESHOLD" ? "#3a2e00" :
                               modelData.status === "INITIAL"   ? "#0a2540" : "#1a1a2e"
                        border.color: modelData.status === "THRESHOLD" ? "#ffd700" :
                                      modelData.status === "INITIAL"   ? "#4fc3f7" : "#444466"
                        border.width: 1

                        Text {
                            id: badgeText
                            anchors.centerIn: parent
                            text: modelData.status
                            color: modelData.status === "THRESHOLD" ? "#ffd700" :
                                   modelData.status === "INITIAL"   ? "#4fc3f7" : "#888aaa"
                            font.pixelSize: 9
                            font.letterSpacing: 1
                        }
                    }
                }
            }
        }
    }
}