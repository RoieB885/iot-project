import sys
from PyQt5.QtWidgets import QMainWindow, QApplication, QLabel, QVBoxLayout, QWidget
import paho.mqtt.client as mqtt
from mqtt_init import *

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Cooling Relay')
        self.setGeometry(200, 200, 250, 100)
        
        layout = QVBoxLayout()
        self.lbl = QLabel("Cooling: OFF")
        self.lbl.setStyleSheet("font-size: 16px; background-color: lightgray; padding: 10px;")
        layout.addWidget(self.lbl)
        
        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)
        
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, "Relay_Client", clean_session=True)
        self.client.on_message = self.on_message
        self.client.connect(broker_ip, broker_port)
        self.client.subscribe(cooling_topic)
        self.client.loop_start()

    def on_message(self, client, userdata, msg):
        cmd = msg.payload.decode()
        if cmd == "ON":
            self.lbl.setText("Cooling: ON")
            self.lbl.setStyleSheet("font-size: 16px; background-color: lightblue; padding: 10px;")
        elif cmd == "OFF":
            self.lbl.setText("Cooling: OFF")
            self.lbl.setStyleSheet("font-size: 16px; background-color: lightgray; padding: 10px;")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())
