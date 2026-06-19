import sys
from PyQt5.QtWidgets import QMainWindow, QApplication, QWidget, QGridLayout, QLabel, QTextEdit, QVBoxLayout
import paho.mqtt.client as mqtt
from datetime import datetime
from mqtt_init import *

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Main Dashboard')
        self.setGeometry(100, 100, 500, 400)
        
        layout = QVBoxLayout()
        grid = QGridLayout()
        
        self.lbl_temp = QLabel("Temp: --")
        self.lbl_estop = QLabel("E-Stop: Normal")
        self.lbl_cooling = QLabel("Cooling: OFF")
        
        grid.addWidget(self.lbl_temp, 0, 0)
        grid.addWidget(self.lbl_cooling, 0, 1)
        grid.addWidget(self.lbl_estop, 1, 0)
        
        layout.addLayout(grid)
        
        layout.addWidget(QLabel("System Logs:"))
        self.log_box = QTextEdit()
        self.log_box.setReadOnly(True)
        layout.addWidget(self.log_box)
        
        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)
        
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, "Main_GUI", clean_session=True)
        self.client.on_message = self.on_message
        self.client.connect(broker_ip, broker_port)
        self.client.subscribe(base_topic + "#")
        self.client.loop_start()

    def on_message(self, client, userdata, msg):
        topic = msg.topic
        payload = msg.payload.decode()
        t = datetime.now().strftime("%H:%M:%S")
        
        if topic == uv_lamp_topic:
            self.lbl_temp.setText(payload)
        elif topic == estop_topic:
            self.lbl_estop.setText(f"E-Stop: {payload}")
            if payload == "PRESSED":
                self.lbl_estop.setStyleSheet("color: red; font-weight: bold;")
            else:
                self.lbl_estop.setStyleSheet("color: black;")
        elif topic == cooling_topic:
            self.lbl_cooling.setText(f"Cooling: {payload}")
        elif topic == alarm_topic:
            self.log_box.append(f"[{t}] ALARM: {payload}")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())
