import paho.mqtt.client as mqtt
import sqlite3, time
from datetime import datetime
from mqtt_init import *

def init_db():
    conn = sqlite3.connect("logs.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS data (time TEXT, topic TEXT, message TEXT)")
    conn.commit()
    conn.close()

def save_to_db(topic, message):
    conn = sqlite3.connect("logs.db")
    c = conn.cursor()
    t = datetime.now().strftime("%H:%M:%S")
    c.execute("INSERT INTO data VALUES (?, ?, ?)", (t, topic, message))
    conn.commit()
    conn.close()

def on_message(client, userdata, msg):
    topic = msg.topic
    payload = msg.payload.decode()
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Received | {topic} : {payload}")
    save_to_db(topic, payload)
    
    if topic == uv_lamp_topic:
        try:
            temp = float(payload.split("Hum:")[0].replace("Temp:", "").strip())
            if temp > 35.0:
                print(">> ALARM: High Temp! Activating cooling.")
                client.publish(alarm_topic, f"High Temp Alarm: {temp}C")
                client.publish(cooling_topic, "ON")
            else:
                client.publish(cooling_topic, "OFF")
        except:
            pass
            
    elif topic == estop_topic:
        if payload == "PRESSED":
            print(">> ALARM: E-STOP Pressed! Activating cooling.")
            client.publish(alarm_topic, "Emergency Stop Activated")
            client.publish(cooling_topic, "ON")

if __name__ == '__main__':
    init_db()
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, "Data_Manager", clean_session=True)
    client.on_message = on_message
    client.connect(broker_ip, broker_port)
    client.subscribe(base_topic + "#")
    
    print("Data Manager started. Listening for messages...")
    client.loop_forever()
