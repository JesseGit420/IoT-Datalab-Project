
import paho.mqtt.client as mqtt
from gpiozero import LED

# LED op GPIO 17
led = LED(17)

# MQTT instellingen
MQTT_BROKER = "10.150.242.108"
MQTT_PORT = 1883
MQTT_TOPIC = "sensor/humidity"

# MQTT verbinding
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Verbonden met MQTT!")
        client.subscribe(MQTT_TOPIC)
    else:
        print("MQTT verbinding mislukt:", rc)

# MQTT bericht ontvangen
def on_message(client, userdata, msg):
    try:
        humidity = float(msg.payload.decode())

        print("Luchtvochtigheid:", humidity, "%")

        if humidity > 50:
            led.on()
            print("LED AAN")
        else:
            led.off()
            print("LED UIT")

    except ValueError:
        print("Ongeldige MQTT waarde ontvangen!")

# MQTT client
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

# Verbinden met MQTT broker
client.connect(MQTT_BROKER, MQTT_PORT, 60)

# MQTT berichten ontvangen
client.loop_forever()

