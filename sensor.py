import time
import board
import adafruit_dht

dht_sensor = adafruit_dht.DHT22(board.D4, use_pulseio=False)

while True:
    try:
        temp = dht_sensor.temperature
        hum = dht_sensor.humidity
        if temp is not None and hum is not None:
            print(f":{temp:.1f}°C,tmqeh:{hum:.1f}%")
    except RuntimeError as e:
        print(f"Error:{e}")
    time.sleep(1)