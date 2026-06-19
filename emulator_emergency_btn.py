import sys
from PyQt5.QtWidgets import QMainWindow, QApplication, QPushButton, QVBoxLayout, QWidget, QLabel
import paho.mqtt.client as mqtt
from mqtt_init import *

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Emergency Button')
        self.setGeometry(150, 150, 250, 120)
        
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, "EStop_Client", clean_session=True)
        self.client.connect(broker_ip, broker_port)
        self.client.loop_start()
        
        layout = QVBoxLayout()
        self.lbl = QLabel("Status: Normal")
        self.btn = QPushButton("Emergency Stop")
        self.btn.setStyleSheet("background-color: red; color: white;")
        
        self.btn.pressed.connect(self.press)
        self.btn.released.connect(self.release)
        
        layout.addWidget(self.lbl)
        layout.addWidget(self.btn)
        
        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)

    def press(self):
        self.lbl.setText("Status: Pressed")
        self.client.publish(estop_topic, "PRESSED", qos=1)

    def release(self):
        self.lbl.setText("Status: Normal")
        self.client.publish(estop_topic, "RELEASED", qos=1)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())
