import QtQuick 2.15
import QtQuick.Controls 2.15

Item {
    id: root
    width: 220
    height: 52

    property string label     : "Param"
    property real   value     : 0.0
    property real   minVal    : 0.0
    property real   maxVal    : 100.0
    property int    decimals  : 1
    property string unit      : "°C"

    signal paramChanged(real newVal)

    // Label + valor actual
    Row {
        anchors.top: parent.top
        anchors.left: parent.left
        anchors.right: parent.right
        anchors.leftMargin: 2

        Text {
            text: root.label
            color: "#aaaacc"
            font.pixelSize: 11
            width: parent.width * 0.65
        }
        Text {
            text: root.value.toFixed(root.decimals) + root.unit
            color: "#4fc3f7"
            font.pixelSize: 11
            font.bold: true
            horizontalAlignment: Text.AlignRight
            width: parent.width * 0.35
        }
    }

    // Slider
    Slider {
        id: slider
        anchors.bottom: parent.bottom
        anchors.left: parent.left
        anchors.right: parent.right
        from: root.minVal
        to:   root.maxVal
        value: root.value
        stepSize: root.decimals === 0 ? 1 : 0.001

        onMoved: {
            root.value = value
            root.paramChanged(value)
        }

        background: Rectangle {
            x: slider.leftPadding
            y: slider.topPadding + slider.availableHeight / 2 - height / 2
            width: slider.availableWidth
            height: 4
            radius: 2
            color: "#2a2a4a"

            Rectangle {
                width: slider.visualPosition * parent.width
                height: parent.height
                radius: 2
                color: "#4fc3f7"
            }
        }

        handle: Rectangle {
            x: slider.leftPadding + slider.visualPosition * (slider.availableWidth - width)
            y: slider.topPadding  + slider.availableHeight / 2 - height / 2
            width: 16; height: 16
            radius: 8
            color: "#4fc3f7"
        }
    }
}