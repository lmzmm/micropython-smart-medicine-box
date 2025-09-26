from esp32.server import Server
import network
from esp32.AHT10 import AHT10
from time import sleep
import _thread


def receive():
    while True:
        res = u.receive()
        if res == '5':
            u.send(sensor.get_data())
        sleep(0.1)


if __name__ == '__main__':
    u = Server()

    # 检查WiFi状态
    wlan = network.WLAN(network.STA_IF)
    if not wlan.isconnected():
        print("WiFi not connected!")
    else:
        print("WiFi is connected.")

    sensor = AHT10(scl_pin=3, sda_pin=2)
    print(sensor.get_data())

    _thread.start_new_thread(receive, ())