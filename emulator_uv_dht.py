import sys, random
from PyQt5 import QtCore
from PyQt5.QtWidgets import QMainWindow, QApplication, QWidget, QFormLayout, QLineEdit, QPushButton
import paho.mqtt.client as mqtt
from mqtt_init import *

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('UV Sensor Emulator')
        self.setGeometry(100, 100, 300, 150)
        
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, "UV_Sensor_Client", clean_session=True)
        self.connected = False
        
        layout = QFormLayout()
        self.btn_connect = QPushButton("Connect")
        self.btn_connect.clicked.connect(self.connect_broker)
        
        self.temp_input = QLineEdit("25.0")
        self.hum_input = QLineEdit("50")
        
        layout.addRow("Status:", self.btn_connect)
        layout.addRow("Temp (C):", self.temp_input)
        layout.addRow("Humidity (%):", self.hum_input)
        
        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)
        
        self.timer = QtCore.QTimer(self)
        self.timer.timeout.connect(self.publish_data)
        self.timer.start(3000)

    def connect_broker(self):
        self.client.connect(broker_ip, broker_port)
        self.client.loop_start()
        self.connected = True
        self.btn_connect.setText("Connected")
        self.btn_connect.setStyleSheet("background-color: lightgreen")

    def publish_data(self):
        if not self.connected: return
        
        current_temp = float(self.temp_input.text())
        current_temp += random.choice([-0.5, 0.0, 0.5])
        
        self.temp_input.setText(f"{current_temp:.1f}")
        payload = f"Temp: {current_temp:.1f} Hum: {self.hum_input.text()}"
        self.client.publish(uv_lamp_topic, payload)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())
